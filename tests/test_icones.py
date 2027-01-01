"""Icône animée à côté d'un texte Home Assistant : python tests/test_icones.py app"""
import base64, os, sys, json, tempfile, threading, time, urllib.request, urllib.error
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake, fakeha
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18796")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
IP="127.0.0.11"; A=fake.Lamp(mac="bbbbbbbbbbbb",w=32,h=32); fake.serve(A,IP); fakeha.serve(18124); S.PAGE=b"x"
srv=S.Server(("127.0.0.1",18796),S.H); threading.Thread(target=srv.serve_forever,daemon=True).start()
exp=str(int(time.time())+999); CK=f"wledstudio={exp}.{S.sign(exp)}"
def rq(m,p,d=None):
    r=urllib.request.Request("http://127.0.0.1:18796"+p,None if d is None else json.dumps(d).encode(),{"Cookie":CK},method=m)
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return x.status,json.loads(x.read())
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read())
bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
gif=lambda b: base64.b64encode(b"GIF89a"+bytes([b])*500).decode()
segs=lambda: {s["id"]:s for s in A.state()["seg"]}; geo=lambda s: S.zone(s)
T={"id":"t","actif":True,"ip":IP,"mac":"bbbbbbbbbbbb","seg":0,"texte":"Dehors {sensor.temperature} C"}
def put(**k): S.shared_write("infos",json.dumps([{**T,**k}]).encode())
show=lambda: rq("POST","/api/ha/montrer/t")
ok("connexion",rq("PUT","/api/ha",{"url":"http://127.0.0.1:18124","jeton":fakeha.JETON})[0]==200)
# calcul des zones
pl=S.ico_plan
ok("gauche",pl([0,32,0,32],"gauche",8)==([0,8,12,20],[9,32,0,32])); ok("droite",pl([0,32,8,16],"droite",8)==([24,32,8,16],[0,23,8,16])); ok("dessus",pl([0,32,0,32],"dessus",16)==([8,24,3,19],[0,32,20,28]),pl([0,32,0,32],"dessus",16)); ok("dessus 24",pl([0,32,0,32],"dessus",24)==([4,28,0,24],[0,32,24,32]))
for z,c,p in (([0,16,0,16],"gauche",8),([0,32,0,8],"gauche",16),([0,32,0,8],"dessus",8)):
    try: pl(z,c,p); ok(f"trop petit {z} {c} {p}",False)
    except S.HaError: ok(f"trop petit {z} {c} {p}",True)
# afficher, changer, mettre à jour
put(icone={"gif":gif(1),"cote":"gauche","px":8}); r=show(); s=segs(); i=s.get(1,{})
ok("affiché",r[0]==200,r); ok("texte rétréci",geo(s[0])==[9,32,0,32] and s[0]["fx"]==122 and s[0]["n"]=="Dehors 19.5 C",s[0]); ok("icône jouée",geo(i)==[0,8,12,20] and i["fx"]==53 and S.ICO_NOM.fullmatch(i["n"]) and not i["sel"],i)
ok("GIF intact dans la lampe",A.files.get(i["n"])==base64.b64decode(gif(1)))
n=len(A.files); A.files={k:v for k,v in A.files.items()}; show(); ok("réaffiché : mêmes zones, pas de second fichier",geo(segs()[0])==[9,32,0,32] and len(segs())==2 and len(A.files)==n)
fakeha.ST["sensor.temperature"][0]="21"; A.cmds.clear(); S.ha_update(); ok("nouvelle valeur : seul le texte change",segs()[0]["n"]=="Dehors 21 C" and len(A.cmds)==1 and "start" not in A.cmds[0]["seg"] and segs()[1]["fx"]==53,A.cmds)
put(icone={"gif":gif(2),"cote":"dessus","px":16}); show(); ok("autre icône, autre place",geo(segs()[1])==[8,24,3,19] and geo(segs()[0])==[0,32,20,28] and len(segs())==2 and len(A.files)==2,segs())
ok("la page connaît la zone entière",rq("GET","/api/ha")[1]["icones"]["t"]["zone"]==[0,32,0,32])
put(); show(); ok("sans icône : place rendue",list(segs())==[0] and geo(segs()[0])==[0,32,0,32])
# l'utilisateur lance autre chose
I={"gif":gif(1),"cote":"gauche","px":16}; put(icone=I); show(); ok("à gauche en 16",geo(segs()[0])==[17,32,0,32]); S.ha_update(); ok("texte en place : icône gardée",len(segs())==2)
A.seg0["fx"]=1; S.ha_update(); ok("effet lancé : icône partie, zone rendue",list(segs())==[0] and geo(segs()[0])==[0,32,0,32] and segs()[0]["fx"]==1)
show(); ok("retour",len(segs())==2); ok("libérer la lampe",rq("DELETE","/api/ha/icone/bbbbbbbbbbbb")[0]==200 and list(segs())==[0] and geo(segs()[0])==[0,32,0,32]); ok("libérer deux fois",rq("DELETE","/api/ha/icone/bbbbbbbbbbbb")[0]==200)
# segments déplacés à la main : on n'impose pas l'ancienne taille
show(); A.seg0.update(start=0,stop=20); rq("DELETE","/api/ha/icone/t"); ok("zone changée à la main respectée",geo(segs()[0])==[0,20,0,32]); A.extra=[]; A.seg0.update(start=0,stop=32)
# refus
A.extra=[{"id":1,"stop":4,"fx":53,"n":"chat.gif"}]; A.cmds.clear(); r=show(); ok("autre GIF en cours",r[0]==400 and "GIF" in r[1]["error"] and not A.cmds,r); A.extra=[]
for nom,ic in (("pas un GIF",{"gif":base64.b64encode(b"<svg>").decode(),"px":8}),("base64 faux",{"gif":"%%","px":8}),("trop lourd",{"gif":base64.b64encode(b"GIF89a"+bytes(70000)).decode(),"px":8}),("place inconnue",{"gif":gif(1),"cote":"x","px":8}),("taille folle",{"gif":gif(1),"px":9999}),("type faux",{"gif":3,"px":8})):
    put(icone=ic); r=show(); ok("refus : "+nom,r[0]==400,r)
ok("rien envoyé après un refus",not A.cmds and list(segs())==[0])
print("\n"+("ECHECS : "+", ".join(bad) if bad else "TOUT EST BON")); os._exit(bool(bad))
