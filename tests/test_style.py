"""Apparence des textes Home Assistant (police, couleurs, vitesse…) : python tests/test_style.py app"""
import base64, os, sys, json, tempfile, threading, time, urllib.request, urllib.error
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake, fakeha
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18801")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
IP,MAC="127.0.0.12","abababababab"; A=fake.Lamp(mac=MAC,w=32,h=32); fake.serve(A,IP); fakeha.serve(18127); S.PAGE=b"x"
srv=S.Server(("127.0.0.1",18801),S.H); threading.Thread(target=srv.serve_forever,daemon=True).start()
exp=str(int(time.time())+999); CK=f"wledstudio={exp}.{S.sign(exp)}"
def rq(m,p,d=None):
    r=urllib.request.Request("http://127.0.0.1:18801"+p,None if d is None else json.dumps(d).encode(),{"Cookie":CK},method=m)
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return x.status,json.loads(x.read())
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read())
bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
segs=lambda: {s["id"]:s for s in A.state()["seg"]}; show=lambda: rq("POST","/api/ha/montrer/t"); info=lambda: S.shared_read("infos")[0]
T={"id":"t","actif":True,"ip":IP,"mac":MAC,"seg":0,"texte":"Dehors {sensor.temperature} C"}
def put(**k): S.shared_write("infos",json.dumps([{**T,**k}]).encode())
rq("PUT","/api/ha",{"url":"http://127.0.0.1:18127","jeton":fakeha.JETON})
R,V,B=[255,0,0],[0,255,0],[0,0,255]
# remplace un effet
A.seg0.update(fx=1,pal=1,o1=True,o2=True,o3=True,col=[V,B,V]); put(); show(); s=segs()[0]
ok("sans choix : couleurs de la lampe gardées",s["col"]==[V,B,V] and s["pal"]==1 and not (s["o1"] or s["o2"] or s["o3"]),s)
put(style={"c2":255,"coul":R,"pal":0,"sx":200,"ix":160,"c3":8,"c1":40,"o3":True},attente=True); r=show(); s=segs()[0]
ok("tout est envoyé",r[0]==200 and [s[k] for k in ("c2","pal","sx","ix","c3","c1","o3")]==[255,0,200,160,8,40,True] and s["col"]==[R,B,V],s); ok("plus en attente","attente" not in info() and info()["style"]["c2"]==255,info())
A.seg0.update(sx=10,col=[V,B,V]); show(); s=segs()[0]; ok("réglé depuis sur la lampe : gardé",s["sx"]==10 and s["col"][0]==V,s)
fakeha.ST["sensor.temperature"][0]="21"; S.ha_update(); ok("la mise à jour n'envoie que le texte",A.cmds[-1]=={"seg":{"id":0,"n":"Dehors 21 C"}},A.cmds[-1])
A.seg0.update(fx=1); show(); ok("remis après un autre effet",segs()[0]["sx"]==200 and segs()[0]["col"][0]==R)
A.seg0.update(stopY=8); put(style={"c2":255},attente=True); show(); ok("police trop haute réduite",segs()[0]["c2"]==64,segs()[0]["c2"]); A.seg0.update(stopY=32)
put(style={"coul":R,"coul2":B,"fond":V,"o1":True},attente=True); show(); ok("dégradé et fond",segs()[0]["col"]==[R,V,B] and segs()[0]["o1"] is True,segs()[0]["col"])
# devant un effet, avec une icône
ico={"fixe":True,"points":base64.b64encode(bytes([9]*192)).decode(),"cote":"gauche","px":8}
A.seg0.clear(); A.seg0.update(fx=53,n="ws_feu_1.gif"); put(fond=True,icone=ico,style={"coul":R,"fond":V,"c2":192},attente=True); r=show(); s=segs()
ok("devant une animation : couleur prise, fond noir",r[0]==200 and sorted(s)==[0,1,2] and s[1]["col"]==[R,[0,0,0],[0,0,0]] and s[1]["bm"]==16 and s[1]["c2"]==192 and s[0]["fx"]==53,s)
ok("icône dessinée",len(A.pix.get(2,{}))==64 and S.zone(s[1])==[9,32,0,32]); ok("segment noté",(info()["seg"],info()["cree"],"attente" in info())==(1,True,False),info())
A.extra=[]; r=show(); ok("segment recréé : apparence remise",r[0]==200 and segs()[1]["col"][0]==R and segs()[1]["c2"]==192,segs().get(1))
for n,x in (("couleur courte",{"coul":[1,2]}),("couleur fausse",{"coul":"rouge"}),("vitesse fausse",{"sx":"vite"})): put(style=x,attente=True); r=show(); ok("refus : "+n,r[0]==400,r)
A.seg0.clear(); A.extra=[]; put(style={"sx":9999,"c3":-4,"coul":[300,-1,5]},attente=True); show(); s=segs()[0]; ok("valeurs bornées",(s["sx"],s["c3"],s["col"][0])==(255,0,[255,0,5]),s)
print("\n"+("ECHECS : "+", ".join(bad) if bad else "TOUT EST BON")); os._exit(bool(bad))
