#!/bin/bash
# Installe ou met à jour WLED Studio sur Unraid. À lancer dans le terminal Unraid : bash wled-studio-install.sh
# Crée : appdata/wled-studio, un modèle Docker et le conteneur WLED-Studio. Ne modifie rien d'autre.
set -eu
APP=/mnt/user/appdata/wled-studio; TPLDIR=/boot/config/plugins/dockerMan/templates-user; TPL=$TPLDIR/my-WLED-Studio.xml; NAME=WLED-Studio
[ -d /mnt/user/appdata ] || { echo "Dossier /mnt/user/appdata introuvable : la grappe est-elle démarrée ?"; exit 1; }
docker info >/dev/null 2>&1 || { echo "Docker ne répond pas. Activez-le dans les réglages Unraid."; exit 1; }
var() { docker inspect -f '{{range .Config.Env}}{{println .}}{{end}}' "$NAME" | sed -n "s/^$1=//p"; }
PASS=""; PORT=""; NET=""; SHOW="inchangé"
if docker inspect "$NAME" >/dev/null 2>&1; then
  docker inspect -f '{{range .Mounts}}{{.Source}} {{end}}' "$NAME" | grep -q "$APP" || { echo "Un autre conteneur s'appelle déjà $NAME. Rien n'a été modifié."; exit 1; }
  PASS=$(var PASSWORD); NET=$(var SUBNETS); PORT=$(docker inspect -f '{{(index (index .HostConfig.PortBindings "8080/tcp") 0).HostPort}}' "$NAME")
  echo "Mise à jour : mot de passe, port et réseaux conservés."
fi
IP=$(ip -4 route get 1.1.1.1 | sed -n 's/.* src \([0-9.]*\).*/\1/p' | head -1)
[ -n "$NET" ] || NET=${IP%.*}
# 128 bits aléatoires, sans caractère ambigu pour XML ou le shell
[ -n "$PASS" ] || { PASS=$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n'); SHOW=$PASS; }
if [ -z "$PORT" ]; then
  USED=" $(docker ps -aq | xargs -r docker inspect -f '{{range $k,$v := .HostConfig.PortBindings}}{{range $v}}{{.HostPort}} {{end}}{{end}}' | tr '\n' ' ') "
  for p in 8787 8788 8789 8797 18787 28787; do
    case "$USED" in *" $p "*) continue;; esac
    (exec 3<>/dev/tcp/127.0.0.1/$p) 2>/dev/null && continue
    PORT=$p; break
  done
  [ -n "$PORT" ] || { echo "Aucun port libre trouvé."; exit 1; }
fi
echo "Téléchargement de l'image officielle Python…"; docker pull -q python:3.13-alpine >/dev/null
mkdir -p "$APP/data" "$TPLDIR"
sed '1,/^__ARCHIVE__$/d' "$0" | base64 -d | tar xzf - -C "$APP" --no-same-owner
chmod 755 "$APP"; chown 99:100 "$APP/data"; chmod 755 "$APP/data"; chmod 644 "$APP"/index.html "$APP"/server.py "$APP"/template.xml
esc() { printf '%s' "$1" | sed 's/&/\&amp;/g;s/</\&lt;/g;s/>/\&gt;/g;s/[\\|&]/\\&/g'; }
sed "s|@PORT@|$PORT|;s|@PASS@|$(esc "$PASS")|;s|@NET@|$(esc "$NET")|" "$APP/template.xml" > "$TPL"; chmod 600 "$TPL"
docker rm -f "$NAME" >/dev/null 2>&1 || true
PASSWORD="$PASS" docker run -d --name "$NAME" --net=bridge -p "$PORT:8080" -v "$APP:/app:ro" -v "$APP/data:/data" -e PASSWORD -e SUBNETS="$NET" \
  --read-only --cap-drop=ALL --security-opt=no-new-privileges --user 99:100 --memory=256m --restart=unless-stopped \
  -l net.unraid.docker.managed=dockerman -l "net.unraid.docker.webui=http://[IP]:[PORT:8080]/" -l net.unraid.docker.icon=https://raw.githubusercontent.com/wled/WLED/main/images/wled_logo_akemi.png \
  python:3.13-alpine python -B -u /app/server.py >/dev/null
OK=""; for i in 1 2 3 4 5 6 7 8 9 10; do sleep 1; curl -fs -m 2 "http://127.0.0.1:$PORT/healthz" >/dev/null 2>&1 && { OK=1; break; }; done
[ -n "$OK" ] || { echo "Le conteneur ne répond pas. Son journal :"; docker logs --tail 20 "$NAME"; exit 1; }
echo; echo "WLED Studio fonctionne."; echo "  Adresse locale : http://$IP:$PORT"; echo "  Mot de passe   : $SHOW"; echo
exit 0
__ARCHIVE__
