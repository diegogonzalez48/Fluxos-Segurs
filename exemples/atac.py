#!/usr/bin/env python3
"""Vuit atacs contra el webhook del lab 4. Només contra el teu laboratori: l'adreça és fixa."""
import hashlib
import hmac
import json
import os
import ssl
import time
import urllib.error
import urllib.request
import uuid

BASE = os.environ.get("PROXY", "https://localhost:8443")
AQUI = os.path.dirname(os.path.abspath(__file__))
CAMI = "/webhook/lab4-porpra"


def clau():
    return open(f"{AQUI}/secrets/clau_hmac", encoding="utf-8").read().strip().encode()


def envia(cos, signatura=None, cami=CAMI, base=BASE):
    """Torna el codi HTTP."""
    p = urllib.request.Request(base + cami, data=cos, headers={"Content-Type": "application/json"})
    if signatura:
        p.add_header("X-Signatura", signatura)
    context = ssl.create_default_context(cafile=f"{AQUI}/secrets/proxy.crt") if base.startswith("https") else None
    try:
        with urllib.request.urlopen(p, timeout=20, context=context) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def missatge(text="hola", quan=None, ident=None):
    return json.dumps({"id": ident or str(uuid.uuid4()), "quan": int(quan or time.time()), "text": text}).encode()


def signa(cos, k=None):
    return hmac.new(k or clau(), cos, hashlib.sha256).hexdigest()


def atacs(cami=CAMI, base=BASE):
    """Torna [(nom, codi, ha_entrat)]. El primer no és cap atac: el missatge bo ha d'entrar."""
    r = []
    bo = missatge("missatge bo")
    r.append(("Missatge bo, ben signat", envia(bo, signa(bo), cami, base)))
    r.append(("1. El mateix, repetit", envia(bo, signa(bo), cami, base)))
    r.append(("2. Sense signatura", envia(missatge(), None, cami, base)))
    m = missatge()
    r.append(("3. Signat amb una altra clau", envia(m, signa(m, b"endevinada"), cami, base)))
    r.append(("4. Text canviat pel camí", envia(m.replace(b"hola", b"adeu"), signa(m), cami, base)))
    vell = missatge(quan=time.time() - 3600)
    r.append(("5. Signat fa una hora", envia(vell, signa(vell), cami, base)))
    gros = missatge("x" * 200_000)
    r.append(("6. Missatge de 200 kB", envia(gros, signa(gros), cami, base)))
    r.append(("7. Obrir l'editor des de fora", envia(b"{}", None, "/rest/login", base)))
    time.sleep(2)
    codis = [envia(missatge(), None, cami, base) for _ in range(40)]
    r.append(("8. Quaranta trucades de cop", 429 if 429 in codis else codis[-1]))
    # El 7 entra si contesta n8n (401, 400…) i no el proxy (404)
    return [(n, c, c != 404 if n[0] == "7" else (c != 429 if n[0] == "8" else c < 300)) for n, c in r]


if __name__ == "__main__":
    for nom, codi, entra in atacs():
        print(f"{'ENTRA ' if entra else 'ATURAT'}  {codi}  {nom}")
