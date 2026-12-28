#!/usr/bin/env bash
# Posa un flux del curs al teu n8n i el publica. Ús: ./importa.sh l05   (o  ./importa.sh credencials)
set -euo pipefail
cd "$(dirname "$0")"
n8n() { docker compose exec -T n8n n8n "$@"; }

credencials() {
  python3 - <<'PY' | docker compose exec -T n8n sh -c 'umask 077; cat > /tmp/c.json; n8n import:credentials --input=/tmp/c.json; r=$?; rm -f /tmp/c.json; exit $r'
import json
s = lambda n: open(f"secrets/{n}", encoding="utf-8").read().strip()
bearer = lambda i, nom: {"id": f"cred-{i}", "name": nom, "type": "httpBearerAuth", "data": {"token": s(f"token_{i}")}}
print(json.dumps([
    bearer("tiquets", "Tiquets"), bearer("xat", "Xat"), bearer("usuaris", "Usuaris"),
    {"id": "cred-webhook", "name": "Qui truca al meu flux", "type": "httpHeaderAuth",
     "data": {"name": "X-Clau", "value": s("token_webhook")}},
    {"id": "cred-hmac", "name": "Clau de signatura", "type": "crypto", "data": {"hmacSecret": s("clau_hmac")}},
]))
PY
}

publica() { # n8n triga uns segons a deixar anar un webhook que s'acaba de retirar
  local r
  for _ in 1 2 3 4 5; do
    r=$(n8n publish:workflow --id="$1" 2>&1) || true
    if ! grep -qiE 'conflict|error' <<< "$r"; then echo "Publicat: $1"; return; fi
    sleep 3
  done
  echo "$r"
  echo "No s'ha pogut publicar $1. Si tens un flux teu amb el mateix camí, retira'l abans (Unpublish)."
  return 1
}

[ $# -gt 0 ] || { echo "Ús: $0 credencials | l03 | l04 | … | lab4"; ls fluxos; exit 1; }
if [ "$1" = credencials ]; then credencials; exit; fi
for f in "$@"; do
  [ -f "fluxos/$f.json" ] || { echo "No hi ha cap flux que es digui $f"; exit 1; }
  # El flux heretat del lab 3 porta el testimoni escrit a dins, com passa a la vida real
  sed "s/__TOKEN_ADMIN__/$(cat secrets/token_admin)/" "fluxos/$f.json" |
    docker compose exec -T n8n sh -c 'cat > /tmp/f.json; n8n import:workflow --input=/tmp/f.json; r=$?; rm -f /tmp/f.json; exit $r'
  # Dues versions del mateix webhook no poden estar publicades alhora
  case "$f" in
    lab3) altre=lab3-heretat ;; lab3-heretat) altre=lab3 ;;
    lab4) altre=lab4-obert ;; lab4-obert) altre=lab4 ;; *) altre= ;;
  esac
  [ -z "$altre" ] || n8n unpublish:workflow --id="$altre" >/dev/null 2>&1 || true
  publica "$f"
done
docker compose restart n8n            # els fluxos publicats per ordre s'activen en engegar
for _ in $(seq 60); do
  if curl -fs http://localhost:5678/healthz/readiness >/dev/null; then echo "A punt."; exit; fi
  sleep 1
done
echo "n8n no respon. Mira: docker compose logs n8n"; exit 1
