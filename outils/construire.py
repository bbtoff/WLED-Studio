"""Construit l'installateur Unraid en un seul fichier : python outils/construire.py [sortie.sh]"""
import base64, io, pathlib, re, sys, tarfile

racine = pathlib.Path(__file__).resolve().parent.parent
sortie = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else racine / "wled-studio-install.sh")
tampon = io.BytesIO()
with tarfile.open(fileobj=tampon, mode="w:gz", compresslevel=9) as t:
    # Les modèles portent l'extension .modele dans le dépôt : le magasin d'Unraid prendrait tout .xml pour une application
    for nom in ("index.html", "server.py", "template.xml", "template.en.xml"):
        data = (racine / "app" / nom.replace(".xml", ".modele")).read_bytes().replace(b"\r\n", b"\n")
        info = tarfile.TarInfo(nom)
        info.size, info.mode = len(data), 0o644
        t.addfile(info, io.BytesIO(data))
version = re.search(rb'<meta name="version" content="([^"]+)"', (racine / "app" / "index.html").read_bytes()).group(1)  # seul endroit où elle est écrite
entete = (racine / "outils" / "entete.sh").read_bytes().replace(b"\r\n", b"\n").replace(b"@VERSION@", version)
sortie.write_bytes(entete + base64.encodebytes(tampon.getvalue()))
print("version", version.decode(), ":", sortie, sortie.stat().st_size, "octets / bytes")
