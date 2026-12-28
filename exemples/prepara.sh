#!/usr/bin/env bash
# Crea les claus, els testimonis i el certificat del laboratori. Es pot repetir: no trepitja res.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p secrets copies
# Ningú més no pot entrar a les carpetes. A dins, els fitxers es poden llegir perquè cada contenidor
# els obre amb el seu propi usuari.
chmod 700 secrets copies

nova() { [ -s "secrets/$1" ] || openssl rand -hex "$2" | tr -d '\n' > "secrets/$1"; }
nova clau_n8n 32          # xifra les credencials d'n8n: sense ella, la còpia no serveix
nova token_tiquets 16     # obrir i tancar tiquets
nova token_xat 16         # escriure al xat
nova token_usuaris 16     # crear usuaris
nova token_admin 16       # ho pot fer tot: no l'hauries de fer servir mai
nova token_webhook 16     # el que presenta qui truca al teu flux
nova clau_hmac 32         # signa els missatges de la L8

if [ ! -s secrets/proxy.crt ]; then
  openssl req -x509 -newkey rsa:2048 -nodes -days 397 -subj "/CN=localhost" \
    -addext "keyUsage=critical,digitalSignature,keyCertSign" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" \
    -keyout secrets/proxy.pem -out secrets/proxy.crt 2>/dev/null
fi
chmod 644 secrets/*
echo "Fet. Els secrets són a $(pwd)/secrets"
