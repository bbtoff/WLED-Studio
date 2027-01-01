"""Segments devant ou derrière : numéros échangés, textes et icônes suivis : python tests/test_ordre.py app"""
import base64, os, sys, json, tempfile, threading, time, urllib.request, urllib.error
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake, fakeha
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18797")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
IP,MAC="127.0.0.7","cccccccccccc"; A=fake.Lamp(mac=MAC,w=32,h=32); fake.serve(A,IP); fakeha.serve(18125); S.PAGE=b"x"
srv=S.Server(("127.0.0.1",18797),S.H); threading.Thread(target=srv.serve_forever,daemon=True).start()
exp=str(int(time.time())+999); CK=f"wledstudio={exp}.{S.sign(exp)}"
def rq(m,p,d=None):
    r=urllib.request.Request("http://127.0.0.1:18797"+p,None if d is None else json.dumps(d).encode(),{"Cookie":CK},method=m)
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return x.status,json.loads(x.read())
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read())
bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
segs=lambda: {s["id"]:s for s in A.state()["seg"]}
ordre=lambda ids,**k: rq("POST","/api/ha/ordre",{"ip":IP,"mac":MAC,"ids":ids,**k})
rq("PUT","/api/ha",{"url":"http://127.0.0.1:18125","jeton":fakeha.JETON})
T={"id":"t","actif":True,"ip":IP,"mac":MAC,"seg":0,"texte":"Dehors {sensor.temperature} C","icone":{"gif":base64.b64encode(b"GIF89a"+bytes(500)).decode(),"cote":"gauche","px":8}}
AUTRE={"id":"u","actif":False,"ip":"127.0.0.9","mac":"dddddddddddd","seg":0,"texte":"x"}
S.shared_write("infos",json.dumps([T,AUTRE]).encode()); ok("texte et icône affichés",rq("POST","/api/ha/montrer/t")[0]==200 and len(segs())==2)
fond={"id":2,"start":0,"stop":32,"startY":0,"stopY":32,"fx":1,"bm":0,"n":"Fond"}; S.lamp_json(IP,"/json/state",{"seg":[fond]}); a=segs()
r=ordre({"2":0,"0":1,"1":2}); b=segs(); infos={o["id"]:o for o in S.shared_read("infos")}; m=S.json_file(S.ICO_FILE)["t"]
ok("fond derrière",r[0]==200 and b[0]["n"]=="Fond" and b[0]["fx"]==1,(r,b[0])); ok("texte et icône devant, mêmes places",b[1]["n"]==a[0]["n"] and S.zone(b[1])==S.zone(a[0]) and b[2]["n"]==a[1]["n"] and S.zone(b[2])==S.zone(a[1]),b)
ok("segment principal suivi",A.main==1); ok("texte retrouvé",infos["t"]["seg"]==1 and infos["u"]["seg"]==0,infos); ok("icône retrouvée",(m["seg"],m["ico"])==(1,2),m)
fakeha.ST["sensor.temperature"][0]="23"; S.ha_update(); b=segs(); ok("valeur mise à jour au bon endroit",b[1]["n"]=="Dehors 23 C" and b[0]["n"]=="Fond" and len(b)==3,b)
ok("réafficher ne crée rien",rq("POST","/api/ha/montrer/t")[0]==200 and len(segs())==3)
A.cmds.clear()
for n,i in (("doublon",{"0":1,"1":1}),("incomplet",{"0":1}),("vide",{}),("segment absent",{"0":9,"9":0}),("type faux",[1])): r=ordre(i); ok("refus : "+n,r[0]==400,r)
ok("rien envoyé après un refus",not A.cmds and S.shared_read("infos")[0]["seg"]==1)
ok("icône retirée, place rendue",rq("DELETE","/api/ha/icone/t")[0]==200 and sorted(segs())==[0,1] and S.zone(segs()[1])==[0,32,0,32],segs())
print("\n"+("ECHECS : "+", ".join(bad) if bad else "TOUT EST BON")); os._exit(bool(bad))
