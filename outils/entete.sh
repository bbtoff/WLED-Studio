#!/bin/bash
# Installe ou met à jour WLED Studio sur Unraid. À lancer dans le terminal Unraid : bash wled-studio-install.sh [fr|en]
# Installs or updates WLED Studio on Unraid. Run it in the Unraid terminal: bash wled-studio-install.sh [fr|en]
# Crée : appdata/wled-studio, un modèle Docker et le conteneur WLED-Studio. Ne modifie rien d'autre.
# Creates: appdata/wled-studio, a Docker template and the WLED-Studio container. Changes nothing else.
set -eu
APP=/mnt/user/appdata/wled-studio; TPLDIR=/boot/config/plugins/dockerMan/templates-user; TPL=$TPLDIR/my-WLED-Studio.xml; NAME=WLED-Studio
# Langue : celle demandée (fr ou en), sinon celle d'Unraid ; l'anglais si Unraid n'est pas en français
L=${1:-$(sed -n 's/^locale="\{0,1\}\([a-z]*\).*/\1/p' /boot/config/plugins/dynamix/dynamix.cfg 2>/dev/null || true)}
case "$L" in fr*) L=fr;; *) L=en;; esac
t() { if [ "$L" = fr ]; then echo "$1"; else echo "$2"; fi; }
[ -d /mnt/user/appdata ] || { t "Dossier /mnt/user/appdata introuvable : la grappe est-elle démarrée ?" "Folder /mnt/user/appdata not found: is the array started?"; exit 1; }
docker info >/dev/null 2>&1 || { t "Docker ne répond pas. Activez-le dans les réglages Unraid." "Docker is not responding. Enable it in the Unraid settings."; exit 1; }
var() { docker inspect -f '{{range .Config.Env}}{{println .}}{{end}}' "$NAME" | sed -n "s/^$1=//p"; }
PASS=""; PORT=""; NET=""; SHOW=$(t "inchangé" "unchanged")
if docker inspect "$NAME" >/dev/null 2>&1; then
  docker inspect -f '{{range .Mounts}}{{.Source}} {{end}}' "$NAME" | grep -q "$APP" || { t "Un autre conteneur s'appelle déjà $NAME. Rien n'a été modifié." "Another container is already named $NAME. Nothing was changed."; exit 1; }
  PASS=$(var PASSWORD); NET=$(var SUBNETS); PORT=$(docker inspect -f '{{(index (index .HostConfig.PortBindings "8080/tcp") 0).HostPort}}' "$NAME")
  t "Mise à jour : mot de passe, port et réseaux conservés." "Update: password, port and networks are kept."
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
  [ -n "$PORT" ] || { t "Aucun port libre trouvé." "No free port found."; exit 1; }
fi
t "Téléchargement de l'image officielle Python…" "Downloading the official Python image…"; docker pull -q python:3.13-alpine >/dev/null
mkdir -p "$APP/data" "$TPLDIR"
sed '1,/^__ARCHIVE__$/d' "$0" | base64 -d | tar xzf - -C "$APP" --no-same-owner
chmod 755 "$APP"; chown 99:100 "$APP/data"; chmod 755 "$APP/data"; chmod 644 "$APP"/index.html "$APP"/server.py "$APP"/template*.xml
esc() { printf '%s' "$1" | sed 's/&/\&amp;/g;s/</\&lt;/g;s/>/\&gt;/g;s/[\\|&]/\\&/g'; }
sed "s|@PORT@|$PORT|;s|@PASS@|$(esc "$PASS")|;s|@NET@|$(esc "$NET")|" "$APP/$(t template.xml template.en.xml)" > "$TPL"; chmod 600 "$TPL"
docker rm -f "$NAME" >/dev/null 2>&1 || true
PASSWORD="$PASS" docker run -d --name "$NAME" --net=bridge -p "$PORT:8080" -v "$APP:/app:ro" -v "$APP/data:/data" -e PASSWORD -e SUBNETS="$NET" \
  --read-only --cap-drop=ALL --security-opt=no-new-privileges --user 99:100 --memory=256m --restart=unless-stopped \
  -l net.unraid.docker.managed=dockerman -l "net.unraid.docker.webui=http://[IP]:[PORT:8080]/" -l net.unraid.docker.icon=https://raw.githubusercontent.com/wled/WLED/main/images/wled_logo_akemi.png \
  python:3.13-alpine python -B -u /app/server.py >/dev/null
OK=""; for i in 1 2 3 4 5 6 7 8 9 10; do sleep 1; curl -fs -m 2 "http://127.0.0.1:$PORT/healthz" >/dev/null 2>&1 && { OK=1; break; }; done
[ -n "$OK" ] || { t "Le conteneur ne répond pas. Son journal :" "The container is not responding. Its log:"; docker logs --tail 20 "$NAME"; exit 1; }
echo; t "WLED Studio version @VERSION@ fonctionne." "WLED Studio version @VERSION@ is running."; t "  Adresse locale : http://$IP:$PORT" "  Local address : http://$IP:$PORT"; t "  Mot de passe   : $SHOW" "  Password      : $SHOW"; echo
exit 0
__ARCHIVE__
