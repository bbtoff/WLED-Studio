import os, sys, json, time, tempfile, datetime
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)), sys.argv[1]]
import fake
D=tempfile.mkdtemp(); os.environ.update(PASSWORD="motdepassetest", DATA=D, SUBNETS="", PORT="18793")
import server as S
_p=S.private_ip; S.private_ip=lambda s: s if str(s).startswith("127.0.0.") else _p(s)
A,B=fake.Lamp(mac="dddddddddddd"),fake.Lamp(mac="eeeeeeeeeeee"); fake.serve(A,"127.0.0.8"); fake.serve(B,"127.0.0.9"); bad=[]
def ok(n,c,x=""): print("OK   " if c else "ECHEC",n,ascii(x),flush=True); c or bad.append(n)
a={"mac":"dddddddddddd","ip":"127.0.0.8","nom":"A"}; b={"mac":"eeeeeeeeeeee","ip":"127.0.0.9","nom":"B"}
S.shared_write("equipes",json.dumps([{"id":"g","nom":"Salon","lampes":[a,b]},{"id":"g2","nom":"Etage","lampes":[a]}]).encode())
V={"fx":2,"pal":1,"sx":99,"col":[[1,2,3],[0,0,0],[0,0,0]],"n":"pirate","stop":0}
h={"id":"h","action":"eq:g","eq":{"faire":"effet","vue":V,"bri":77},"apres":"rendre","duree":60,"fondu":1}; fin=lambda x: {**x,"_fin":True}; run=lambda x: S.run_event(x,2,.05)
txt={"id":1,"start":0,"stop":32,"startY":10,"stopY":16,"fx":122,"n":"12:00"}; A.extra=[dict(txt)]; A.seg0.update(fx=5,sx=10,col=[[9,9,9]]*3); B.on=False; A.bri=200
run(h); ok("effet sur tout le groupe",A.seg0["fx"]==2==B.seg0["fx"] and A.seg0["sx"]==99 and A.on and B.on and A.bri==B.bri==77 and S.journal[0]=={**S.journal[0],"nom":"Salon","manque":[]},A.seg0)
ok("texte et découpage gardés",A.extra==[txt] and "pirate" not in json.dumps(A.cmds) and '"stop"' not in json.dumps(A.cmds))
run(fin(h)); ok("retour à l'état d'avant",A.seg0["fx"]==5 and A.seg0["sx"]==10 and A.bri==200 and A.on and not B.on and A.extra[0]["fx"]==122 and S.json_file(S.EQ_FILE)=={},(A.seg0,A.bri,B.on))
run(h); A.on=False; run(fin(h)); ok("éteinte à la main : reste éteinte",not A.on)
A.on=True; run(h); A.seg0["fx"]=1; run(fin(h)); ok("changée à la main : laissée",A.seg0["fx"]==1 and A.on)
run({**h,"apres":"off"}); run({**fin(h),"apres":"off"}); ok("fin : éteindre",not A.on and not B.on)
run({**h,"eq":{"faire":"on"}}); ok("allumer",A.on and B.on); run({**h,"action":"eq:g2","eq":{"faire":"off"}}); ok("éteindre un autre groupe",not A.on and B.on)
run({**h,"action":"choix","lampes":[b],"eq":{"faire":"off"}}); ok("lampe au choix",not B.on and S.journal[0]["nom"]=="B"); n=len(A.cmds)
run({**h,"action":"choix","lampes":[b,{"mac":"demo1","ip":"démo-1","nom":"V"}],"eq":{"faire":"on"}}); ok("lampe virtuelle ignorée, les autres intactes",B.on and len(A.cmds)==n and S.journal[0]["manque"]==[],S.journal[0])
_s=A.state; A.state=lambda: {**_s(),"pl":5}; A.on=True; run({**h,"action":"eq:g2"}); ok("playlist arrêtée",A.cmds[-1].get("playlist")=={}); run(fin({**h,"action":"eq:g2"})); ok("playlist relancée",A.cmds[-1].get("ps")==5,A.cmds[-1]); A.state=_s
run({**h,"eq":{"faire":"effet","vue":{**V,"fx":500}}}); ok("effet inconnu signalé",len(S.journal[0]["manque"])==2,S.journal[0]["manque"])
S.shared_write("equipes",json.dumps([{"id":"g","nom":"Salon","lampes":[{**a,"ip":"127.0.0.99"},b]}]).encode()); S.scan_all=lambda: {"dddddddddddd":"127.0.0.8"}; _q=S.probe; S.probe=lambda ip,t=5: None if ip=="127.0.0.99" else _q(ip,t); A.on=B.on=False
run({**h,"eq":{"faire":"on"}}); ok("adresse changée : retrouvée",A.on and B.on and S.journal[0]["manque"]==[],S.journal[0]); S.scan_all=lambda: {}; B.on=False; run({**h,"eq":{"faire":"on"}}); ok("absente signalée, les autres marchent",B.on and S.journal[0]["manque"]==["A"],S.journal[0])
run({**h,"action":"eq:zz"}); ok("groupe supprimé signalé",S.journal[0]["manque"]==["groupe supprimé"]); T=lambda hh: datetime.datetime(2026,12,28,hh,0).timestamp(); e={**h,"actif":True,"quand":"heure","heure":"18:00","jours":[0]}; ok("début et fin",[bool(x.get("_fin")) for x in S.due([e],{},T(17),T(19))]==[False,True])
print("ECHECS:",ascii(bad),flush=True); os._exit(bool(bad))
