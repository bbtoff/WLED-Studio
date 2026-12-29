import os, sys, json, time, tempfile, threading, urllib.request, urllib.error
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake, fakeha
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18790")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
A=fake.Lamp(mac="aaaaaaaaaaaa"); fake.serve(A,"127.0.0.5"); fakeha.serve(); S.PAGE=b"x"; HA="http://127.0.0.1:18123"
srv=S.Server(("127.0.0.1",18790),S.H); threading.Thread(target=srv.serve_forever,daemon=True).start()
exp=str(int(time.time())+999); CK=f"wledstudio={exp}.{S.sign(exp)}"
def rq(m,p,d=None,ck=CK):
    r=urllib.request.Request("http://127.0.0.1:18790"+p,d if d is None or isinstance(d,bytes) else json.dumps(d).encode(),{"Cookie":ck},method=m)
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return x.status,json.loads(x.read())
    except urllib.error.HTTPError as e:
        b=e.read()
        try: return e.code,json.loads(b)
        except ValueError: return e.code,b[:80]
bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
P=lambda u,j: rq("PUT","/api/ha",{"url":u,"jeton":j})
ok("sans session",rq("GET","/api/ha",ck="")[0] in (401,403),rq("GET","/api/ha",ck="")[0])
ok("vide",rq("GET","/api/ha")[1]["jeton"] is False); ok("liste sans connexion",rq("GET","/api/ha/entites")[0]==400)
r=P(HA,"faux"); ok("mauvais jeton",r[0]==400 and "refus" in r[1]["error"],r); ok("mauvais jeton non gardé",not os.path.exists(S.HA_FILE))
r=P("http://127.0.0.1:9","x"); ok("adresse muette",r[0]==400,r); ok("adresses refusées",all(P(u,"x")[0]==400 for u in ("file:///etc/passwd","ftp://a","rien","http://","http://a:b@127.0.0.1:18123","http://127.0.0.1:99999999")))
ok("jeton piégé",P(HA,"a\r\nX: 1")[0]==400); ok("connexion",P(HA+"/lovelace/0",fakeha.JETON)[0]==200)
r=rq("GET","/api/ha"); ok("jeton jamais renvoyé",fakeha.JETON not in json.dumps(r[1]) and r[1]["url"]==HA and r[1]["jeton"],r[1])
ok("jeton absent des réglages partagés",fakeha.JETON not in json.dumps(rq("GET","/api/data")[1]) if rq("GET","/api/data")[0]==200 else True)
ok("jeton gardé même adresse",P(HA,"")[0]==200); ok("jeton pas envoyé ailleurs",P("http://127.0.0.1:18124","")[0]==400)
e=rq("GET","/api/ha/entites")[1]; ok("liste",len(e)==5 and e[-1]["id"]=="sensor.casse",[x["id"] for x in e])
t=lambda s: S.ha_text(s,{})
for s,w in (("Dehors {sensor.temperature} C","Dehors 19.5 C"),("{sensor.temperature|0}°","19"),("{weather.maison.temperature}","12.3"),("Porte {binary_sensor.porte}","Porte oui"),("{sensor.casse} {sensor.inconnu}","-- --"),("Été œuf #HH:#MM","Ete oeuf #HH:#MM")): ok("texte "+ascii(s),t(s)==w,t(s))
A.seg0.update(fx=0,startY=0,stopY=5); S.shared_write("infos",json.dumps([{"id":"p","actif":True,"ip":"127.0.0.5","mac":"aaaaaaaaaaaa","seg":0,"texte":"Abc"}]).encode()); rq("POST","/api/ha/montrer/p"); ok("police 5 rangées",A.cmds[-1]["seg"]["c2"]==0,A.cmds[-1])
A.seg0.update(stopY=8,c2=128); rq("POST","/api/ha/montrer/p"); ok("police 8 rangées gardée","c2" not in A.cmds[-1]["seg"]); A.seg0.update(stopY=16,c2=255); rq("POST","/api/ha/montrer/p"); ok("grande police gardée","c2" not in A.cmds[-1]["seg"]); A.cmds.clear(); A.seg0.clear()
X={"id":"x","texte":"{heure}  Dehors {sensor.temperature} C"}; ok("heure",S.ha_text("{heure}",{})==time.strftime("%H:%M"))
ok("reconnaît ses textes",S.ha_ours("09:41  Dehors -3.2 C",X) and not S.ha_ours("Dehors 3 C",X) and not S.ha_ours("Bonjour",X) and not S.ha_ours("Bonjour",{"id":"x","texte":"{sensor.temperature}"}) and not S.ha_ours("AB:CD  Dehors 3 C",X))
n=len(fakeha.seen); S.ha_text("{sensor.humidite} {sensor.humidite}",{}); ok("une lecture par capteur",len(fakeha.seen)==n+1)
try: S.ha_get("/api/states/redir"); ok("redirection refusée",False)
except S.HaError as x: ok("redirection refusée",True,str(x))
o={"id":"i1","actif":True,"ip":"127.0.0.5","mac":"aaaaaaaaaaaa","seg":0,"texte":"Dehors {sensor.temperature} C","nom":"A"}; S.shared_write("infos",json.dumps([o]).encode())
S.ha_update(); ok("n'écrit rien avant « afficher »",not A.cmds)
r=rq("POST","/api/ha/montrer/i1"); ok("afficher",r[0]==200 and A.seg0.get("fx")==122 and A.seg0.get("n")=="Dehors 19.5 C",A.seg0)
c=len(A.cmds); S.ha_update(); ok("pas d'envoi inutile",len(A.cmds)==c)
fakeha.ST["sensor.temperature"][0]="21"; S.ha_update(); ok("mise à jour",A.seg0["n"]=="Dehors 21 C",A.cmds[-1])
A.seg0["n"]="Mon texte"; fakeha.ST["sensor.temperature"][0]="22"; S.ha_update(); ok("texte de l'utilisateur respecté",A.seg0["n"]=="Mon texte")
A.seg0.update(n="Dehors 21 C",fx=5); S.ha_update(); ok("autre effet respecté",A.seg0["n"]=="Dehors 21 C")
ok("cadrage",A.cmds[0]["seg"].get("ix")==128 and A.cmds[0]["seg"].get("c1")==0); A.seg0["sx"]=40; A.seg0["fx"]=122; rq("POST","/api/ha/montrer/i1"); ok("vitesse choisie gardée",A.seg0["sx"]==40); A.seg0["n"]="Dehors 5 C"; S.ha_update(); ok("ancienne ambiance rafraîchie",A.seg0["n"]=="Dehors 22 C")
S.shared_write("infos",json.dumps([{**o,"actif":False}]).encode()); fakeha.ST["sensor.temperature"][0]="23"; S.ha_update(); ok("texte désactivé",A.seg0["n"]=="Dehors 22 C")
# Redémarrage de Home Assistant et de la lampe
o2={"id":"i2","actif":True,"ip":"127.0.0.6","mac":"bbbbbbbbbbbb","seg":0,"texte":"{heure}","nom":"B"}; B=fake.Lamp(mac="bbbbbbbbbbbb"); fake.serve(B,"127.0.0.6")
S.shared_write("infos",json.dumps([o,o2]).encode()); fakeha.ST["sensor.temperature"][0]="24"; rq("POST","/api/ha/montrer/i1"); rq("POST","/api/ha/montrer/i2"); S.ha_update(); ok("avant redémarrage",A.seg0["n"]=="Dehors 24 C",A.seg0["n"])
vrai=S.ha_get; appels=[]
def panne(*a): appels.append(a); raise S.HaError("Home Assistant ne répond pas à cette adresse")
S.ha_get=panne; B.seg0["n"]="03:17"; S.ha_update(); ok("arrêté : l'heure continue",B.seg0["n"]==time.strftime("%H:%M"),B.seg0["n"]); ok("arrêté : dernière valeur gardée",A.seg0["n"]=="Dehors 24 C",A.seg0["n"]); ok("panne signalée, une seule attente","pond pas" in rq("GET","/api/ha")[1]["erreur"] and len(appels)==1,appels)
g=S.HA_GARDE; S.HA_GARDE=-1; S.ha_update(); ok("panne longue : --",A.seg0["n"]=="Dehors -- C",A.seg0["n"]); S.HA_GARDE=g
S.ha_get=vrai; S.ha_update(); ok("retour",A.seg0["n"]=="Dehors 24 C" and rq("GET","/api/ha")[1]["erreur"] is None,A.seg0["n"])
st=fakeha.ST.pop("sensor.temperature"); S.ha_update(); ok("capteur pas encore chargé",A.seg0["n"]=="Dehors 24 C"); fakeha.ST["sensor.temperature"]=st; st[0]="unavailable"; S.ha_update(); ok("capteur indisponible au démarrage",A.seg0["n"]=="Dehors 24 C"); st[0]="25"; S.ha_update(); ok("nouvelle valeur",A.seg0["n"]=="Dehors 25 C")
S.ha_state["valeurs"].clear(); S.ha_get=panne; A.seg0["n"]="Dehors 24 C"; S.ha_update(); ok("serveur relancé pendant la panne : texte laissé",A.seg0["n"]=="Dehors 24 C"); S.ha_get=vrai; S.ha_update(); ok("puis mis à jour",A.seg0["n"]=="Dehors 25 C")
S.private_write(S.HA_SEEN,{}); B.seg0["n"]="22:42"; S.ha_update(); ok("lampe redémarrée : vieille heure reconnue",B.seg0["n"]==time.strftime("%H:%M"),B.seg0["n"])
N={"id":"n","texte":"{heure} {sensor.temperature}"}; ok("formes",S.ha_ours("22:42 -3.5",N) and S.ha_ours("22:42 --",N) and not S.ha_ours("22:42 Bob",N) and S.ha_ours("19",{"id":"n","texte":"{sensor.temperature}"}) and not S.ha_ours("99:99",{"id":"n","texte":"Fixe"}))
ok("long texte coupé",S.ha_ours("Il fait dehors 19.5 C et dans le s",{"id":"n","texte":"Il fait dehors {sensor.temperature} C et dans le salon {sensor.humidite}"}) and not S.ha_ours("Un tout autre texte assez long pour ca",{"id":"n","texte":"Il fait dehors {sensor.temperature} C et dans le salon {sensor.humidite}"}))
S.shared_write("infos",json.dumps([o]).encode()); fakeha.JETON="change"; S.ha_update(); ok("jeton révoqué signalé",rq("GET","/api/ha")[1]["erreur"]=="jeton refusé")
ok("texte inconnu",rq("POST","/api/ha/montrer/zz")[0]==400); ok("oublier",rq("DELETE","/api/ha")[0]==200 and not os.path.exists(S.HA_FILE))
print("ECHECS:",ascii(bad),flush=True); os._exit(bool(bad))
