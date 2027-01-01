"""Icône fixe et texte devant un effet ou un GIF : python tests/test_icones_fixes.py app"""
import base64, os, sys, json, tempfile, threading, time, urllib.request, urllib.error
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake, fakeha
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18798")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
IP,MAC="127.0.0.10","eeeeeeeeeeee"; A=fake.Lamp(mac=MAC,w=32,h=32); fake.serve(A,IP); fakeha.serve(18126); S.PAGE=b"x"
srv=S.Server(("127.0.0.1",18798),S.H); threading.Thread(target=srv.serve_forever,daemon=True).start()
exp=str(int(time.time())+999); CK=f"wledstudio={exp}.{S.sign(exp)}"
def rq(m,p,d=None):
    r=urllib.request.Request("http://127.0.0.1:18798"+p,None if d is None else json.dumps(d).encode(),{"Cookie":CK},method=m)
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return x.status,json.loads(x.read())
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read())
bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
segs=lambda: {s["id"]:s for s in A.state()["seg"]}; show=lambda: rq("POST","/api/ha/montrer/t"); info=lambda: S.shared_read("infos")[0]
def points(px,k=0): return b"".join(bytes([i*7%256,k,0]) if i%3 else bytes(3) for i in range(px*px))
def dessin(i,px,k=0): d=points(px,k); return A.pix.get(i)=={j:d[j*3:j*3+3].hex() for j in range(px*px)}
ico=lambda px=8,k=0,**x: {"fixe":True,"points":base64.b64encode(points(px,k)).decode(),"gif":base64.b64encode(b"GIF89a"+bytes(99)).decode(),"cote":"gauche","px":px,**x}
T={"id":"t","actif":True,"ip":IP,"mac":MAC,"seg":0,"texte":"Dehors {sensor.temperature} C","fond":True}
def put(**k): S.shared_write("infos",json.dumps([{**T,**k}]).encode())
rq("PUT","/api/ha",{"url":"http://127.0.0.1:18126","jeton":fakeha.JETON})
# un GIF tourne déjà sur tout le panneau
A.seg0.update(fx=53,n="ws_feu_1.gif"); put(icone=ico()); r=show(); s=segs()
ok("affiché devant le GIF",r[0]==200 and sorted(s)==[0,1,2],r); ok("GIF intact",s[0]["fx"]==53 and s[0]["n"]=="ws_feu_1.gif" and S.zone(s[0])==[0,32,0,32] and not A.files,s[0])
ok("texte en pochoir à droite de l'icône",s[1]["fx"]==122 and s[1]["bm"]==16 and S.zone(s[1])==[9,32,0,32] and s[1]["n"]=="Dehors 19.5 C",s[1]); ok("icône figée, en pochoir",s[2]["frz"] and s[2]["bm"]==16 and s[2]["fx"]==0 and S.zone(s[2])==[0,8,12,20],s[2]); ok("points exacts",dessin(2,8))
ok("noire si les points se perdent",all(c==[0,0,0] for c in s[2]["col"])); o=info(); ok("le texte connaît son segment et son fond",(o["seg"],o["base"],o["cree"])==(1,0,True),o)
ok("la page ne reçoit pas les points","points" not in rq("GET","/api/ha")[1]["icones"]["t"]); show(); ok("réafficher ne crée rien",sorted(segs())==[0,1,2] and dessin(2,8))
# valeurs et oublis de la lampe
n=len(A.cmds); S.ha_update(); ok("rien à refaire",len(A.cmds)==n); fakeha.ST["sensor.temperature"][0]="21"; S.ha_update(); ok("valeur changée, icône gardée",segs()[1]["n"]=="Dehors 21 C" and dessin(2,8))
A.apply({"on":False}); A.apply({"on":True}); A.pix.clear(); ok("éteinte puis allumée : plus figée",not segs()[2]["frz"]); S.ha_update(); ok("redessinée",dessin(2,8) and segs()[2]["frz"])
A.pix[2]={}; A.info["uptime"]=5000; S.ha_update(); ok("redessinée après un redémarrage",dessin(2,8)); A.pix[2]={}; _s=A.state; A.state=lambda: {**_s(),"ps":4}; S.ha_update(); ok("redessinée après un préréglage",dessin(2,8)); A.state=_s; S.ha_update()
# ordre, autres animations
r=rq("POST","/api/ha/ordre",{"ip":IP,"mac":MAC,"ids":{"0":2,"1":0,"2":1}}); ok("ordre changé, icône redessinée",r[0]==200 and segs()[2]["fx"]==53 and dessin(1,8),r); rq("POST","/api/ha/ordre",{"ip":IP,"mac":MAC,"ids":{"2":0,"0":1,"1":2}}); ok("ordre remis",dessin(2,8) and (info()["seg"],info()["base"])==(1,0),info())
rq("DELETE","/api/ha/icone/"+MAC); ok("un nouveau GIF ne chasse pas une icône fixe",2 in segs())
put(**{**info(),"icone":ico(24,1,cote="dessus")}); r=show(); ok("grande icône au-dessus",dessin(2,24,1) and S.zone(segs()[2])==[4,28,0,24],r); ok("messages courts",all(len(json.dumps(c))<6000 for c in A.cmds),max(len(json.dumps(c)) for c in A.cmds))
g={k:v for k,v in ico().items() if k!="fixe"}; put(**{**info(),"icone":g}); r=show(); ok("animée refusée à côté d'un GIF",r[0]==400 and "fixe" in r[1]["error"],r)
# suppression
r=rq("DELETE","/api/ha/texte/t"); ok("texte supprimé : seul le GIF reste",r[0]==200 and sorted(segs())==[0] and segs()[0]["fx"]==53 and S.zone(segs()[0])==[0,32,0,32],segs())
put(); show(); ok("sans icône",sorted(segs())==[0,1] and S.zone(segs()[1])==[0,32,0,32]); A.extra=[]; r=show(); ok("segment disparu : recréé devant le fond",r[0]==200 and sorted(segs())==[0,1] and segs()[0]["fx"]==53,r); rq("DELETE","/api/ha/texte/t")
# sans fond gardé : comme avant, et sur une lampe qui ne lit pas les GIF
put(fond=False,icone=ico()); show(); ok("remplace l'effet",segs()[0]["fx"]==122 and sorted(segs())==[0,1] and dessin(1,8)); rq("DELETE","/api/ha/texte/t"); ok("zone rendue, texte laissé",sorted(segs())==[0] and S.zone(segs()[0])==[0,32,0,32])
for nom,ic in (("taille fausse",{**ico(8),"px":16}),("points faux",ico(points="%%")),("sans points",{"fixe":True,"px":8})): put(fond=False,icone=ic); r=show(); ok("refus : "+nom,r[0]==400,r)
print("\n"+("ECHECS : "+", ".join(bad) if bad else "TOUT EST BON")); os._exit(bool(bad))
