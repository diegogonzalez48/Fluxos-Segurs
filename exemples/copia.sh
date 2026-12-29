#!/usr/bin/env bash
# Copia la base de dades sencera d'n8n. La clau es guarda a part: aquí no hi és a posta.
set -euo pipefail
umask 077
cd "$(dirname "$0")"
desti="copies/$(date +%F-%H%M%S)"
mkdir -p "$desti"

# Els fluxos, en text: per llegir-los, comparar-los o guardar-los a Git. No serveixen per restaurar les claus
docker compose exec -T n8n sh -c 'umask 077; n8n export:workflow --all --output=/tmp/c.json >/dev/null 2>&1 && cat /tmp/c.json; r=$?; rm -f /tmp/c.json; exit $r' > "$desti/fluxos.json"
docker compose exec -T n8n n8n --version > "$desti/versio.txt"

# S'atura uns segons perquè ningú no escrigui a la base mentre es copia
trap 'docker compose start n8n >/dev/null 2>&1' EXIT
docker compose stop n8n >/dev/null 2>&1
docker compose cp n8n:/home/node/.n8n/database.sqlite "$desti/" >/dev/null 2>&1
docker compose cp n8n:/home/node/.n8n/database.sqlite-wal "$desti/" >/dev/null 2>&1 || true
# La carpeta .n8n també té un fitxer «config» amb la clau a dins: no es copia

[ -s "$desti/database.sqlite" ] || { echo "La còpia ha sortit buida"; exit 1; }
echo "Còpia a $desti. Guarda secrets/clau_n8n en un altre lloc: sense ella no es pot obrir."
