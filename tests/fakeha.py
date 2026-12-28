import json, threading, http.server
JETON="jeton.de.test"
ST={"sensor.temperature":["19.46","Température extérieure","°C"],"sensor.humidite":["55","Humidité","%"],"binary_sensor.porte":["on","Porte d'entrée",""],"sensor.casse":["unavailable","Capteur cassé",""],"weather.maison":["rainy","Météo",""]}
seen=[]
def obj(k): v=ST[k]; return {"entity_id":k,"state":v[0],"attributes":{"friendly_name":v[1],"temperature":12.3,**({"unit_of_measurement":v[2]} if v[2] else {})}}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        seen.append(s.path); red=s.path.startswith("/api/states/redir")
        ok=s.headers.get("Authorization")=="Bearer "+JETON; k=s.path.rpartition("/")[2]
        c,o=(302,{}) if red else (401,{}) if not ok else (200,{"message":"API running."}) if s.path=="/api/" else (200,[obj(x) for x in ST]) if s.path=="/api/states" else (200,obj(k)) if k in ST else (404,{})
        b=json.dumps(o).encode(); s.send_response(c); s.send_header("Content-Length",str(len(b))); red and s.send_header("Location","http://127.0.0.9/"); s.end_headers(); s.wfile.write(b)
def serve(port=18123): v=http.server.ThreadingHTTPServer(("127.0.0.1",port),H); threading.Thread(target=v.serve_forever,daemon=True).start()
