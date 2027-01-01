"""Fausse lampe WLED 32x16 (HTTP + WebSocket) sur ip:80."""
import base64, hashlib, json, socketserver, threading, time, struct
class Lamp:
    def __init__(s, ver="16.1.0", vid=2612240, mac="aabbccddeeff", w=32, h=16):
        s.on, s.frames, s.cmds, s.ws, s.cur = True, [], [], [], bytearray(w*h*3)
        s.seg0 = {}; s.files = {}; s.segs=None; s.presets={"0":{},"5":{"n":"Playlist 5","playlist":{"ps":[1],"dur":[300]}}}; s.w, s.h, s.info = w, h, {"ver":ver,"vid":vid,"mac":mac,"name":"Fausse","arch":"esp32","fxcount":123,"palcount":2,"live":False,"fs":{"u":10,"t":983,"pmt":1},"leds":{"count":w*h,"matrix":{"w":w,"h":h},"lc":1,"bootps":5,"maxseg":32,"pwr":10,"maxpwr":850},"wifi":{"signal":80},"uptime":100,"freeheap":100000}
    def state(s): return {"on":s.on,"bri":getattr(s,"bri",128),"mainseg":getattr(s,"main",0),"lor":0,"nl":{"on":False,"dur":60,"mode":1,"tbri":0},"udpn":{},"ps":-1,"pl":-1,"seg":[{"id":0,"start":0,"stop":s.w,"startY":0,"stopY":s.h,"grp":1,"spc":0,"of":0,"on":True,"frz":False,"bri":255,"bm":0,"col":[[255,160,0],[0,0,0],[0,0,0]],"fx":0,"sx":128,"ix":128,"pal":0,"sel":True,**s.seg0}]+[{**{"start":0,"stop":s.w,"startY":0,"stopY":s.h,"grp":1,"spc":0,"of":0,"on":True,"frz":False,"bri":255,"bm":0,"fx":0,"sx":128,"ix":128,"pal":0,"sel":False,"col":[[0,0,255],[0,0,0],[0,0,0]]},**x} for x in getattr(s,"extra",[])]}
    def si(s): return {"state":s.state(),"info":s.info}
    def apply(s, d):
        if set(d) - {"v","time"}: s.cmds.append(d)
        if d.get("on") is False: [q.update(frz=False) for q in (s.seg0,*getattr(s,"extra",[]))]
        if "on" in d: s.on = d["on"]
        s.points(d)
        if "bri" in d: s.bri = d["bri"]
        g = d.get("seg"); g = next((q for q in g if not q.get("id")), None) if isinstance(g, list) else g; s.main = d.get("mainseg", getattr(s,"main",0))
        if isinstance(g, dict) and not g.get("id"): s.seg0.update({k: g[k] for k in ("fx","n","frz","on","sx","ix","c1","c2","c3","o1","o2","o3","col","pal","bm","bri","sel","start","stop","startY","stopY") if k in g})
        if d.get("psave"):
            s.presets[str(d["psave"])]={"n":d["n"],"on":s.on,"seg":s.state()["seg"]+[{"stop":0}]*3}; s.info["fs"]["pmt"]+=1
            if "bootps" in d: s.info["leds"]["bootps"]=d["bootps"]
        elif True:
            L=d.get("seg") or []
            for q in L if isinstance(L, list) else [L]:
                if q.get("id",0)>0:
                    E={x["id"]:x for x in getattr(s,"extra",[])}; old=E.pop(q["id"],{})
                    if q.get("stop")!=0 and (old or q.get("stop")): E[q["id"]]={**old,**q}
                    s.extra=[E[k] for k in sorted(E)]
        s.push()
    def points(s, d):
        """Points posés un par un. Comme la vraie lampe, un segment neuf ou changé est effacé à l'image suivante."""
        L=d.get("seg") or []; s.pix=getattr(s,"pix",{}); s.neuf=getattr(s,"neuf",{})
        for q in L if isinstance(L, list) else [L]:
            old=next((x for x in s.state()["seg"] if x["id"]==q.get("id")),{}); i=q.pop("i",None)
            if any(k in q and q[k]!=old.get(k) for k in ("start","stop","startY","stopY","fx")): s.neuf[q.get("id")]=time.time(); s.pix[q.get("id")]={}
            if i is None: continue
            if not old.get("frz"): s.pix[q["id"]]={}
            q["frz"]=True; P={}; r=[]
            for x in i:
                if isinstance(x,int): r.append(x)
                else: P.update({k: x for k in range(r[0], r[1] if len(r)>1 else r[0]+1)}); r=[]
            if time.time()-s.neuf.get(q["id"],0)>.1: s.pix[q["id"]].update(P)
    def push(s):
        for c in list(s.ws):
            try: c.text(json.dumps(s.si()))
            except OSError: pass
def serve(lamp, ip, port=80):
    class H(socketserver.StreamRequestHandler):
        def text(self, t):
            b=t.encode(); n=len(b); self.wfile.write(bytes([129])+(bytes([n]) if n<126 else b"\x7e"+struct.pack(">H",n))+b)
        def handle(self):
            l=self.rfile.readline().decode().split()
            if len(l)<2: return
            hd={}
            while (x:=self.rfile.readline().strip()): k,_,v=x.decode().partition(":"); hd[k.lower()]=v.strip()
            p=l[1].split("?")[0]
            if hd.get("upgrade","").lower()=="websocket": return self.sock(hd)
            body=self.rfile.read(int(hd.get("content-length",0)))
            if l[0]=="POST" and p=="/json/state": lamp.apply(json.loads(body)); o={"success":True}
            elif l[0]=="POST" and p=="/upload":
                h,_,d=body.partition(b"\r\n\r\n"); lamp.files[h.split(b'filename="/')[1].split(b'"')[0].decode()]=d[:d.rindex(b"\r\n--")]; o={}
            elif p=="/edit": o=[{"name":k,"type":"file","size":len(v)} for k,v in lamp.files.items()]
            else: o={"/json/info":lamp.info,"/json/si":lamp.si(),"/json/state":lamp.state(),"/json/effects":["Solid","Blink","Breathe"]+["RSVD"]*50+["Image"]+["RSVD"]*68+["Scrolling Text"],"/json/palettes":["Default","Rainbow"],"/json/fxdata":[""]*123,"/json/nodes":{"nodes":[]},"/presets.json":lamp.presets,"/json/cfg":{}}.get(p)
            b=json.dumps(o).encode(); self.wfile.write(f"HTTP/1.1 {'200 OK' if o is not None else '404 Not Found'}\r\nContent-Type: application/json\r\nContent-Length: {len(b)}\r\nConnection: close\r\n\r\n".encode()+b)
        def sock(self, hd):
            a=base64.b64encode(hashlib.sha1((hd["sec-websocket-key"]+"258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()).decode()
            self.wfile.write(f"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: {a}\r\n\r\n".encode()); lamp.ws.append(self)
            try:
                self.text(json.dumps(lamp.si()))
                while True:
                    h=self.rfile.read(2)
                    if len(h)<2: return
                    assert h[1]&128,"trame non masquée"
                    n=h[1]&127
                    if n==126: n=struct.unpack(">H",self.rfile.read(2))[0]
                    k=self.rfile.read(4); d=bytes(b^k[i&3] for i,b in enumerate(self.rfile.read(n))); op=h[0]&15
                    if op==8: return
                    if op==1:
                        j=json.loads(d); i=j.get("seg",{}).get("i") if isinstance(j.get("seg"),dict) else None
                        if i:
                            for q,c in enumerate(i[1:]): lamp.cur[(i[0]+q)*3:(i[0]+q)*3+3]=bytes.fromhex(c)
                            if i[0]+len(i)-1>=lamp.w*lamp.h: lamp.frames.append((time.time(),bytes(lamp.cur)))
                        else: lamp.apply(j)
                    if op==2 and d[0]==2:
                        o=int.from_bytes(d[5:9],"big"); m=int.from_bytes(d[9:11],"big"); assert m==len(d)-11; lamp.cur[o:o+m]=d[11:]
                        if d[1]&1: lamp.frames.append((time.time(),bytes(lamp.cur)))
            except OSError: pass
            finally: lamp.ws.remove(self)
    class S(socketserver.ThreadingTCPServer): allow_reuse_address=True; daemon_threads=True
    v=S((ip,port),H); threading.Thread(target=v.serve_forever,daemon=True).start(); return v
