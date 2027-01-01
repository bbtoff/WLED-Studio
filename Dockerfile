# Image publique : ghcr.io/bbtoff/wled-studio (fabriquée par .github/workflows/image.yml)
# L'étape « fuseaux » tourne sur la machine qui construit : aucune émulation pour arm64.
FROM --platform=$BUILDPLATFORM python:3.13-alpine AS fuseaux
RUN apk add --no-cache tzdata && mkdir /data

FROM python:3.13-alpine
LABEL org.opencontainers.image.title="WLED Studio" \
      org.opencontainers.image.source="https://github.com/bbtoff/WLED-Studio" \
      org.opencontainers.image.licenses="EUPL-1.2"
COPY --from=fuseaux /usr/share/zoneinfo /usr/share/zoneinfo
COPY --from=fuseaux --chown=99:100 /data /data
# Pas dans /app : l'ancienne installation par script y monte ses propres fichiers
WORKDIR /opt/wled-studio
COPY --chmod=644 app/index.html app/server.py LICENSE ./
ENV DATA=/data PORT=8080
# 99:100 = nobody:users sur Unraid
USER 99:100
EXPOSE 8080
VOLUME /data
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s CMD wget -qO /dev/null "http://127.0.0.1:$PORT/healthz" || exit 1
CMD ["python", "-B", "-u", "/opt/wled-studio/server.py"]
