#!/usr/bin/env bash
# Fa el curs sencer sol, com un alumne: munta el laboratori, posa les solucions i les comprova.
set -euo pipefail
export PYTHONUNBUFFERED=1
cd "$(dirname "$0")/../exemples"
registre() { # si alguna cosa falla, ensenya què deien n8n i el proxy
  local r=$?
  [ "$r" -eq 0 ] || { echo "--- Registre d'n8n"; docker compose logs --tail 60 n8n proxy; }
  exit "$r"
}
trap registre EXIT
pas() { printf '\n=== %s\n' "$*"; }

pas "Munta el laboratori"
./prepara.sh
docker compose --profile proxy up -d --quiet-pull
for _ in $(seq 120); do curl -fs http://localhost:5678/healthz/readiness >/dev/null && break; sleep 1; done
curl -fsS -o /dev/null http://localhost:5678/rest/owner/setup -H 'Content-Type: application/json' \
  -d "{\"email\":\"prova@empresa.lab\",\"firstName\":\"Prova\",\"lastName\":\"Prova\",\"password\":\"Aa1$(openssl rand -hex 12)\"}"
docker compose exec -T n8n n8n --version
docker stats --no-stream

pas "Els fluxos vulnerables han de suspendre"
./importa.sh credencials
./importa.sh lab3-heretat lab4-obert
python3 atac.py > /tmp/abans.txt; cat /tmp/abans.txt
grep -q '^ENTRA .*2\. Sense signatura' /tmp/abans.txt
for l in lab3 lab4; do
  if python3 comprova.py "$l"; then echo "$l hauria d'haver suspès"; exit 1; fi
done

pas "Les solucions han d'aprovar"
./importa.sh l03 l04 l05 l06-errors l06 l07 l08 l10 l11 lab1 lab2 lab3 lab4
for l in l02 l03 l04 l05 l06 l07 l08 l10 l11 lab1 lab2 lab3 lab4; do python3 comprova.py "$l"; done
sleep 10; python3 atac.py

pas "Còpies"
./copia.sh
if ./restaura.sh --sense-clau; then echo "Sense la clau no s'hauria de poder obrir"; exit 1; fi
./restaura.sh
python3 comprova.py l09
python3 comprova.py progres
