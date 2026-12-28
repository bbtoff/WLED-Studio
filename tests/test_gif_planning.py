import os, sys, json, time, zlib, tempfile, threading, datetime, urllib.request, urllib.error, urllib.parse
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18791")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
A=fake.Lamp(mac="aaaaaaaaaaaa"); B=fake.Lamp(mac="bbbbbbbbbbbb",w=16,h=16); fake.serve(A,"127.0.0.3"); fake.serve(B,"127.0.0.4"); S.PAGE=b"x"
srv=S.Server(("127.0.0.1",18791),S.H); threading.Thread(target=srv.serve_forever,daemon=True).start()
exp=str(int(time.time())+999); CK=f"wledstudio={exp}.{S.sign(exp)}"
def rq(m,p,d=None):
    r=urllib.request.Request("http://127.0.0.1:18791"+p,d,{"Cookie":CK},method=m)
    try:
        with urllib.request.urlopen(r,timeout=60) as x: b=x.read(); return x.status,(json.loads(b) if b[:1] in b"[{" else b)
    except urllib.error.HTTPError as e: return e.code,e.read()[:120]
bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
def web():
    r=rq("GET","/api/gifs?q=fire&w=32&h=16&format=lampe"); ok("recherche",r[0]==200 and r[1]["total"]>20,(r[1]["compte"],r[1]["panne"]) if r[0]==200 else r)
    g=r[1]["gifs"]; ok("format 2:1",len(g)>20 and all(2/1.2<=x["w"]/x["h"]<2.4 for x in g))
    e=rq("GET","/api/gifs?q=fire&w=32&h=32&format=exact")[1]; ok("taille exacte",e["total"]>0 and all((x["w"],x["h"])==(32,32) for x in e["gifs"]),e["total"])
    c=rq("GET","/api/gifs?q=fire&source=Wikimedia%20Commons&cote=2000")[1]; ok("Commons",c["total"]>0 and all(x["lic"] for x in c["gifs"]),c["total"])
    n=[rq("GET","/api/gif?u="+urllib.parse.quote(x["u"],safe="")) for x in g[:4]+c["gifs"][:1]]; ok("images",sum(a==200 and b[:4]==b"GIF8" for a,b in n)>=4,[(a,len(b)) for a,b in n])
    t=time.time(); rq("GET","/api/gifs?q=FIRE%20&w=32&h=16"); ok("mémoire",time.time()-t<.5)
W=threading.Thread(target=web); W.start()
for u in ("http://blob.gifcities.org/gifcities/1","https://192.168.1.1/","https://blob.gifcities.org.mal.example/gifcities/","https://a@blob.gifcities.org/gifcities/1","https://blob.gifcities.org:8080/gifcities/1","file:///etc/passwd","https://blob.gifcities.org/login"):
    ok("refus "+u,rq("GET","/api/gif?u="+urllib.parse.quote(u,safe=""))[0]==400)
za=zlib.compress(bytes(range(256))*6*4+b""); zb=zlib.compress(b"\x09"*768*3)
ok("garder A",rq("POST","/api/boucles/abc1/127.0.0.3?taille=1536&ms=50&nom=Feu",za)[0]==200); r=rq("POST","/api/boucles/abc1/127.0.0.4?taille=768&ms=50&nom=Feu",zb); ok("garder B",r[0]==200 and len(r[1][0]["lampes"])==2 and r[1][0]["w"]==32,{k:v for k,v in r[1][0].items() if k!="vignette"})
ok("rien joué",not S.fluxes); ok("identifiant piégé",rq("DELETE","/api/boucles/..")[0]==400 and rq("DELETE","/api/boucles/%2e%2e")[0]==400 and os.path.isdir(D+"/boucles/abc1"))
A.on=False; h={"id":"1","actif":True,"action":"gif:abc1","quand":"heure","heure":"18:00","jours":list(range(7)),"duree":120,"apres":"off","fondu":2}
S.run_event(h); ok("GIF programmé joue",A.on and A.frames and B.frames and S.journal[0]["manque"]==[],S.journal[0])
S.run_event({**h,"_fin":True,"apres":"stop"}); ok("fin : reprendre",A.on and not S.fluxes and {"live":False} in A.cmds,S.journal[0])
S.run_event(h); S.run_event({**h,"_fin":True}); ok("fin : éteindre",not A.on and not B.on and not S.fluxes,S.journal[0])
S.shared_write("ambiances",json.dumps([{"id":"am","nom":"Film","fondu":1,"lampes":[{"ip":"127.0.0.4","mac":"bbbbbbbbbbbb","nom":"B","on":True,"bri":9,"seg":[{"id":0,"fx":1}]}]}]).encode())
S.run_event({"action":"am"}); on=B.on; A.on=True; S.run_event({"action":"am","_fin":True}); ok("ambiance puis fin",on and not B.on and A.on,S.journal[0])
S.run_event({"action":"gif:zzz"}); ok("GIF supprimé signalé",S.journal[0]["manque"]==["GIF supprimé"])
T=lambda d,hh,mm: datetime.datetime(2026,12,d,hh,mm).timestamp()
f=lambda evs,a,b:[(x["action"],bool(x.get("_fin"))) for x in S.due(evs,{},a,b)]
n={**h,"heure":"23:00","jours":[0]}  # lundi 28
ok("début",f([n],T(28,22,59),T(28,23,0))==[("gif:abc1",False)]); ok("fin après minuit",f([n],T(29,0,59),T(29,1,0))==[("gif:abc1",True)]); ok("pas de fin en trop",f([n],T(30,0,59),T(30,1,0))==[] and f([{**n,"duree":0}],T(29,0,0),T(29,2,0))==[] and f([{**n,"action":"off"}],T(29,0,59),T(29,1,0))==[])
ok("fin avant début",f([{**h,"heure":"20:00","action":"am"},h],T(28,19,59),T(28,20,0))==[("gif:abc1",True),("am",False)])
ok("inactif",f([{**h,"actif":False}],T(28,17,0),T(28,21,0))==[])
ok("supprimer",rq("DELETE","/api/boucles/abc1")==(200,[])); W.join(); print("ECHECS:",ascii(bad),flush=True); os._exit(bool(bad))
