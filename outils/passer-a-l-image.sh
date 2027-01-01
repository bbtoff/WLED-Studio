#!/bin/bash
# Passe une installation Unraid faite par wled-studio-install.sh à l'image publique, celle du magasin « Apps ».
# Moves an Unraid install made by wled-studio-install.sh to the public image, the one used by the Apps store.
# Mot de passe, port, réseaux et réglages sont conservés. En cas d'échec, l'ancien conteneur est remis en route.
set -eu
NAME=WLED-Studio; OLD=WLED-Studio-ancien
IMG=${IMAGE:-ghcr.io/bbtoff/wled-studio:latest}
APP=${APPDATA:-/mnt/user/appdata/wled-studio}; TPL=${TPLDIR:-/boot/config/plugins/dockerMan/templates-user}/my-WLED-Studio.xml
MODELE=${MODELE:-https://raw.githubusercontent.com/bbtoff/unraid-templates/main/templates/wled-studio.xml}
stop() { echo "$1" >&2; exit 1; }
docker inspect "$NAME" >/dev/null 2>&1 || stop "Conteneur $NAME introuvable. / Container not found."
! docker inspect "$OLD" >/dev/null 2>&1 || stop "Un conteneur $OLD existe déjà : supprimez-le d'abord. / Remove it first."
[ "$(docker inspect -f '{{.Config.Image}}' "$NAME")" != "$IMG" ] || stop "Déjà sur l'image publique, rien à faire. / Already on the public image."
docker inspect -f '{{range .Mounts}}{{.Source}}={{.Destination}} {{end}}' "$NAME" | grep -qF "$APP/data=/data" || stop "Réglages introuvables dans $APP/data. Rien n'a été modifié. / Settings not found, nothing changed."
var() { docker inspect -f '{{range .Config.Env}}{{println .}}{{end}}' "$NAME" | sed -n "s/^$1=//p"; }
export PASSWORD SUBNETS FUSEAU TZ
PASSWORD=$(var PASSWORD); SUBNETS=$(var SUBNETS); FUSEAU=$(var FUSEAU)
PORT=$(docker inspect -f '{{(index (index .HostConfig.PortBindings "8080/tcp") 0).HostPort}}' "$NAME")
TZ=$(sed -n 's/^timeZone="\(.*\)"$/\1/p' /var/local/emhttp/var.ini 2>/dev/null || true)

# Tout ce qui peut échouer sans risque passe avant l'arrêt de l'ancien conteneur
docker pull -q "$IMG" >/dev/null || stop "Image indisponible. Rien n'a été modifié. / Image unavailable, nothing changed."
NEUF=$(mktemp); trap 'rm -f "$NEUF"' EXIT; chmod 600 "$NEUF"
curl -fsSL "$MODELE" -o "$NEUF" || stop "Modèle indisponible. Rien n'a été modifié. / Template unavailable, nothing changed."
esc() { printf '%s' "$1" | sed 's/&/\&amp;/g;s/</\&lt;/g;s/>/\&gt;/g;s/[\\|&]/\\&/g'; }
remplir() { sed -i "s|\(<Config [^>]*Target=\"$1\"[^>]*\)/>|\1>$(esc "$2")</Config>|" "$NEUF"; }
remplir 8080 "$PORT"; remplir PASSWORD "$PASSWORD"; remplir SUBNETS "$SUBNETS"; remplir /data "$APP/data"
[ -z "$FUSEAU" ] || sed -i "s|</Container>|  <Config Name=\"Time zone\" Target=\"FUSEAU\" Default=\"\" Mode=\"\" Description=\"POSIX time zone\" Type=\"Variable\" Display=\"advanced\" Required=\"false\" Mask=\"false\">$(esc "$FUSEAU")</Config>\n</Container>|" "$NEUF"

retour() {
  trap - ERR
  docker logs --tail 20 "$NAME" 2>&1 || true
  docker rm -f "$NAME" >/dev/null 2>&1 || true
  docker rename "$OLD" "$NAME"; docker start "$NAME" >/dev/null
  stop "Échec : l'ancien conteneur est remis en route. / Failed: the previous container is running again."
}
docker stop "$NAME" >/dev/null
SAUVE="$APP/data-sauvegarde-$(date +%Y%m%d-%H%M%S)"
cp -a "$APP/data" "$SAUVE" || { docker start "$NAME" >/dev/null; stop "Copie des réglages impossible. Rien n'a été modifié. / Backup failed, nothing changed."; }
docker rename "$NAME" "$OLD"
trap retour ERR
docker run -d --name "$NAME" --net=bridge -p "$PORT:8080" -v "$APP/data:/data" -e PASSWORD -e SUBNETS -e FUSEAU -e TZ \
  --read-only --cap-drop=ALL --security-opt=no-new-privileges --memory=256m --restart=unless-stopped \
  -l net.unraid.docker.managed=dockerman -l "net.unraid.docker.webui=http://[IP]:[PORT:8080]/" \
  -l net.unraid.docker.icon=https://raw.githubusercontent.com/bbtoff/unraid-templates/main/wled-studio.png "$IMG" >/dev/null
OK=""; for i in $(seq 15); do sleep 1; if curl -fs -m 2 "http://127.0.0.1:$PORT/healthz" >/dev/null 2>&1; then OK=1; break; fi; done
[ -n "$OK" ] || retour
[ ! -f "$TPL" ] || cp "$TPL" "$APP/ancien-modele.xml" && chmod 600 "$APP/ancien-modele.xml" 2>/dev/null || true
cp "$NEUF" "$TPL"; chmod 600 "$TPL" 2>/dev/null || true
trap - ERR
docker rm "$OLD" >/dev/null
echo "WLED Studio utilise maintenant l'image publique, port $PORT. / WLED Studio now uses the public image, port $PORT."
echo "Copie des réglages / Settings backup: $SAUVE"
