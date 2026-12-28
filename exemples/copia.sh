#!/usr/bin/env bash
# Copia els fluxos i les credencials (xifrades). La clau es guarda a part: aquí no hi és a posta.
set -euo pipefail
umask 077
cd "$(dirname "$0")"
desti="copies/$(date +%F-%H%M%S)"
mkdir -p "$desti"
treu() { docker compose exec -T n8n sh -c "umask 077; n8n export:$1 --all --output=/tmp/c.json >/dev/null && cat /tmp/c.json; r=\$?; rm -f /tmp/c.json; exit \$r"; }
treu workflow > "$desti/fluxos.json"
treu credentials > "$desti/credencials.json"
docker compose exec -T n8n n8n --version > "$desti/versio.txt"
[ -s "$desti/fluxos.json" ] && [ -s "$desti/credencials.json" ] || { echo "La còpia ha sortit buida"; exit 1; }
echo "Còpia a $desti. Guarda secrets/clau_n8n en un altre lloc: sense ella no es pot obrir."
