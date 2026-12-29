#!/usr/bin/env bash
# Restaura l'última còpia en un n8n nou, d'un sol ús i sense xarxa. El teu no es toca.
# Ús: ./restaura.sh              amb la teva clau
#     ./restaura.sh --sense-clau  què passa si l'has perduda
set -euo pipefail
cd "$(dirname "$0")"
copia=$(find copies -mindepth 1 -maxdepth 1 -type d | sort | tail -1)
[ -n "$copia" ] || { echo "No hi ha cap còpia: fes ./copia.sh"; exit 1; }
versio=$(tr -d '[:space:]' < "$copia/versio.txt")        # la mateixa versió que la va fer
clau=$(cat secrets/clau_n8n)
[ "${1:-}" != --sense-clau ] || clau=$(openssl rand -hex 32)
nom="prova-restaura-$$"
trap 'docker rm -f "$nom" >/dev/null 2>&1 || true' EXIT

N8N_ENCRYPTION_KEY="$clau" docker run -d --name "$nom" --network none -e N8N_ENCRYPTION_KEY --entrypoint sleep \
  "docker.n8n.io/n8nio/n8n:$versio" 600 >/dev/null
for f in "$copia"/database.sqlite*; do
  docker exec -i "$nom" sh -c "umask 077; mkdir -p ~/.n8n; cat > ~/.n8n/$(basename "$f")" < "$f"
done
# Es desxifren dins del contenidor d'un sol ús i només es compten: no surten per pantalla.
if n=$(docker exec "$nom" sh -c 'n8n export:credentials --all --decrypted --output=/tmp/d.json >/dev/null 2>&1 &&
    node -e "const c=JSON.parse(require(\"fs\").readFileSync(\"/tmp/d.json\"));if(c.some(x=>typeof x.data!==\"object\"))process.exit(1);console.log(c.length)"'); then
  echo "Restaurada $copia: $n credencials que es poden obrir."
  touch copies/restaurada
else
  echo "La base de dades hi és, però les credencials NO es poden obrir: la clau no és la bona."
  exit 1
fi
