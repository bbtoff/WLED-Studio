import os, sys, json, time, tempfile, datetime
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18792")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
A=fake.Lamp(mac="cccccccccccc"); fake.serve(A,"127.0.0.7"); bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
R=lambda x0,y0,x1,y1: {"start":x0,"stop":x1,"startY":y0,"stopY":y1,"grp":1,"spc":0}
G={"id":"g1","nom":"Yeux","seg":"Yeux","mac":"cccccccccccc","ip":"127.0.0.7","lampe":"A","dim":[32,16],"plages":[[0,2],[40,41]],"morceaux":[R(0,0,2,1),R(8,1,9,2)]}
G2={**G,"id":"g2","nom":"Bord","seg":"Bord","morceaux":[R(0,15,32,16)]}
put=lambda *g: S.shared_write("groupes",json.dumps(g).encode()); put(G,G2)
V={"fx":0,"pal":0,"bri":200,"col":[[255,0,0],[0,0,0],[0,0,0]]}
h={"id":"h","action":"led:g1","led":{"vue":V,"seul":False},"apres":"rendre","duree":60,"fondu":1}; fin=lambda x: {**x,"_fin":True}; run=lambda x: S.run_event(x,2,.05)
noms=lambda: [s["n"] for s in A.extra]
A.extra=[{"id":1,"start":0,"stop":32,"startY":10,"stopY":16,"fx":122,"n":"Texte"}]
run(h); ok("affiché au-dessus du segment existant",noms()==["Texte","▪Yeux","▪Yeux"] and [s["id"] for s in A.extra]==[1,2,3],A.extra); ok("aspect",A.extra[1]["col"][0]==[255,0,0] and A.extra[1]["bri"]==200 and A.extra[2]["start"]==8 and not S.journal[0]["manque"],S.journal[0])
run(h); ok("deux fois : pas de doublon",len(A.extra)==3); run({**h,"action":"led:g2"}); ok("deuxième groupe",noms()==["Texte","▪Yeux","▪Yeux","▪Bord"])
run(fin(h)); ok("fin : seul ce groupe part",noms()==["Texte","▪Bord"] and A.on); run(fin({**h,"action":"led:g2"})); ok("segments d’origine intacts",noms()==["Texte"] and A.seg0=={} and A.on)
A.on=False; run(h); ok("lampe éteinte : seul le groupe s’allume",A.on and noms()==["Texte","▫Yeux","▪Yeux","▪Yeux"] and A.extra[1]["col"][0]==[0,0,0] and A.extra[1]["stop"]==32); run(h); run(fin(h)); ok("puis se rééteint",not A.on and noms()==["Texte"])
A.on=True; run({**h,"led":{"vue":V,"seul":True}}); ok("éteindre les autres",noms()[1]=="▫Yeux"); run({**fin(h),"apres":"off"}); ok("fin : tout éteindre",not A.on and noms()==["Texte"])
A.on=True; n=len(A.cmds); run(fin(h)); ok("déjà retiré : rien n’est envoyé",A.on and len(A.cmds)==n)
run({**h,"led":{"vue":{**V,"id":0,"stop":0,"n":"x"}}}); ok("clés étrangères ignorées",noms()==["Texte","▪Yeux","▪Yeux"] and A.extra[1]["stop"]==2); run(fin(h))
A.info["leds"]["maxseg"]=3; run(h); ok("trop de morceaux : signalé, rien changé",S.journal[0]["manque"]==["plus assez de segments libres"] and noms()==["Texte"]); A.info["leds"]["maxseg"]=32
put({**G,"dim":[16,16]}); run(h); ok("taille changée : signalé",S.journal[0]["manque"]==["la taille de la lampe a changé"] and noms()==["Texte"]); put(); run(h); ok("groupe supprimé : signalé",S.journal[0]["manque"]==["groupe supprimé"])
put({**G,"ip":"127.0.0.99"}); S.scan_all=lambda: {"cccccccccccc":"127.0.0.7"}; S.probe=lambda ip,t=5: {"mac":"cccccccccccc"} if ip=="127.0.0.7" else None; run(h); ok("adresse changée : retrouvée",len(noms())==3); run(fin(h))
S.scan_all=lambda: {}; run(h); ok("lampe absente : signalée",S.journal[0]["manque"]==["A"],S.journal[0]); put({**G,"ip":"8.8.8.8"}); run(h); ok("adresse publique refusée",S.journal[0]["manque"]==["adresse"],S.journal[0])
T=lambda hh,mm: datetime.datetime(2026,12,28,hh,mm).timestamp(); e={**h,"actif":True,"quand":"heure","heure":"18:00","jours":[0]}
ok("début et fin du créneau",[bool(x.get("_fin")) for x in S.due([e],{},T(17,59),T(19,0))]==[False,True])
print("ECHECS:",ascii(bad),flush=True); os._exit(bool(bad))
