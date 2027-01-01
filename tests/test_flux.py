import os, sys, json, time, zlib, tempfile, socket, threading, urllib.request, urllib.error
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18788")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s); IP="127.0.0.2"
L=fake.Lamp(); v=fake.serve(L,IP); S.PAGE=b"x"
srv=S.Server(("127.0.0.1",18788),S.H); threading.Thread(target=srv.serve_forever,daemon=True).start()
exp=str(int(time.time())+999); CK=f"wledstudio={exp}.{S.sign(exp)}"
def rq(m,p,d=None,ck=True,**h):
    r=urllib.request.Request("http://127.0.0.1:18788"+p,d,{**({"Cookie":CK} if ck else {}),**h},method=m)
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return x.status,json.loads(x.read())
    except urllib.error.HTTPError as e: return e.code,e.read()[:80]
def ok(n,c,x=""): print("OK " if c else "ECHEC",n,x); ok.bad|=not c
ok.bad=False
N=1536; fr=[bytes([i,255-i,7])*512 for i in range(50)]; z=zlib.compress(b"".join(fr)); Q=f"/api/flux/{IP}?taille={N}&ms=40&nom=essai"
ok("sans session refusé",rq("GET","/api/flux",ck=False)[0]==401)
ok("autre origine refusée",rq("POST",Q,z,Origin="http://mal.example")[0]==403)
ok("taille fausse",rq("POST",Q.replace("1536","99"),z)[0]==400)
ok("données coupées",rq("POST",Q,z[:-9])[0]==400)
ok("bombe",rq("POST",Q,zlib.compress(bytes(40<<20)))[0]==413)
ok("adresse publique",rq("POST",Q.replace(IP,"8.8.8.8"),z)[0]==400)
L.on=False; r=rq("POST",Q,z); ok("lancé",r[0]==200,r); time.sleep(3)
ok("lampe allumée au lancement",L.on)
f=L.frames[:]; fps=(len(f)-1)/(f[-1][0]-f[0][0]); ok("25 i/s",23<fps<26,round(fps,1)); ok("images exactes",all(x in fr for _,x in f)); 
ix=[fr.index(x) for _,x in f]; ok("ordre, sans saut",all((b-a)%50==1 for a,b in zip(ix,ix[1:])))
ok("état",rq("GET","/api/flux")[1][IP]["etat"]=="diffuse")
L.apply({"on":False}); time.sleep(.5); n=len(L.frames); time.sleep(1.5); ok("éteinte : pause",len(L.frames)==n and rq("GET","/api/flux")[1][IP]["etat"]=="eteinte" and not L.on)
L.apply({"on":True}); time.sleep(1); ok("rallumée : reprise",len(L.frames)>n+15)
for w in list(L.ws): w.connection.shutdown(2)
time.sleep(.3); n=len(L.frames); time.sleep(5); ok("coupure : reconnexion",len(L.frames)>n+15)
# redémarrage
for x in list(S.fluxes.values()): x.quiet=True; x.halt.set(); x.thread.join()
S.fluxes.clear(); L.cmds.clear(); n=len(L.frames); S.flux_restore(); time.sleep(1.5); ok("redémarrage : reprise sans allumer",len(L.frames)>n+15 and not any("on" in c for c in L.cmds))
# image fixe
rq("POST",Q.replace("ms=40","ms=1000"),zlib.compress(fr[3])); time.sleep(.3); L.frames.clear(); time.sleep(5); g=[b[0]-a[0] for a,b in zip(L.frames,L.frames[1:])]; ok("image fixe entretenue",g and max(g)<2.2,[round(x,2) for x in g])
L.cmds.clear(); r=rq("DELETE",f"/api/flux/{IP}"); ok("arrêt",r[1]=={"arrete":True} and {"live":False} in L.cmds and not os.listdir(D+"/flux"),L.cmds)
n=len(L.frames); time.sleep(1.2); ok("plus rien ensuite",len(L.frames)==n and rq("GET","/api/flux")[1]=={})
# envoi allégé : seuls les points qui changent, un message jamais coupé entre deux paquets réseau
im=bytes(N); mo=bytearray(im); mo[300:303]=b"abc"; mo=bytes(mo); ok("zones",S.zones(mo,im)==[[288,312]] and S.zones(im,im)==[] and S.zones(im,im,(0,))==[[0,24]])
gr=bytes(range(256))*48; lots=list(S.ddp_lots(gr,[[0,len(gr)]],1410)); ok("un lot tient dans un paquet",max(map(len,lots))<=1430 and len(lots)==9,[len(x) for x in lots])
mi=[bytes(1536)]; [mi.append(mi[-1][:k*30]+b"\xff\x10\x20"+mi[-1][k*30+3:]) for k in range(1,40)]; L.frames.clear(); rq("POST",Q,zlib.compress(b"".join(mi))); time.sleep(3); f=L.frames[:]
ok("images allégées exactes",len(f)>50 and all(x in mi for _,x in f),len(f)); F=S.Flux({"ip":IP,"mac":"","taille":N,"ms":40},b"".join(mi)); p=sum(len(x) for x in F.lots(mi[5],mi[4],L.info,0,0)); ok("bien moins d'octets",p<N/8,p)
_g=S.led_delai; S.led_delai=lambda ip: 123; L.frames.clear(); rq("POST",Q,zlib.compress(b"".join(mi))); time.sleep(4); f=L.frames[1:]; r=(len(f)-1)/(f[-1][0]-f[0][0]); ok("cadence des LED respectée",6<r<8,round(r,1)); S.led_delai=_g; rq("DELETE",f"/api/flux/{IP}")
# aperçu partagé : pendant un flux, les images viennent du serveur, la lampe n'a rien à renvoyer
rq("POST",Q,z); time.sleep(1.5); L.cmds.clear(); hub=S.Direct.join(IP); time.sleep(1.5); ok("aperçu sans la lampe",hub.seq>10 and hub.frame[:4]==bytes([76,2,32,16]) and hub.frame[4:] in fr and not any("lv" in c for c in L.cmds),hub.seq)
rq("DELETE",f"/api/flux/{IP}"); time.sleep(2.5); ok("après le flux, la lampe reprend l'aperçu",{"lv":True} in L.cmds); hub.leave(); time.sleep(1.5)
ok("numéro de version lu dans la page",S.page_version(open(sys.argv[1]+"/index.html",encoding="utf-8").read()).isdigit())
# ancienne lampe
L.info.update(ver="0.15.3",vid=2508020); L.frames.clear(); rq("POST",Q,z); time.sleep(3); f=L.frames; ok("JSON ancien",len(f)>15 and all(x in fr for _,x in f),len(f))
S.play({"on":True,"seg":[{"id":0}]},IP,None); ok("ambiance arrête le flux",not S.fluxes)
os._exit(ok.bad)
