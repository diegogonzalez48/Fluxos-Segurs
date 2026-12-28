#!/usr/bin/env python3
"""Busca errors de seguretat en fluxos exportats d'n8n. Ús: python3 revisa.py fitxer.json [més fitxers]"""
import json
import re
import sys

SECRET = re.compile(r"(bearer\s+[\w.-]{12,}|(api[_-]?key|token|password|secret)\W{1,4}[\w.-]{12,}|[0-9a-f]{32,})", re.I)
CAMP_SECRET = {"authorization", "x-api-key", "x-clau", "api-key", "token"}


def textos(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from textos(v)
    elif isinstance(x, list):
        for v in x:
            yield from textos(v)
    elif isinstance(x, str):
        yield x


def revisa(flux):
    """Torna una llista d'avisos (pas, què passa)."""
    avisos = []
    tipus = {n["type"].split(".")[-1] for n in flux["nodes"]}
    for n in flux["nodes"]:
        t, p, nom = n["type"].split(".")[-1], n.get("parameters", {}), n["name"]
        if n.get("disabled"):
            continue
        capcaleres = [c for c in (p.get("headerParameters") or {}).get("parameters", [])]
        if any(SECRET.search(s) for s in textos(p)) or any(
                str(c.get("name", "")).lower() in CAMP_SECRET and c.get("value") for c in capcaleres):
            avisos.append((nom, "hi ha un secret escrit al pas: posa'l en una credencial"))
        if t == "webhook" and p.get("authentication", "none") == "none" and "crypto" not in tipus:
            avisos.append((nom, "webhook sense autenticació ni signatura"))
        if t == "httpRequest":
            url = str(p.get("url", ""))
            if url.startswith("=") and "{{" in url:
                avisos.append((nom, "l'adreça es construeix amb dades de fora"))
            if (p.get("options") or {}).get("allowUnauthorizedCerts"):
                avisos.append((nom, "no comprova el certificat"))
        if n.get("continueOnFail") or n.get("onError") == "continueRegularOutput":
            avisos.append((nom, "amaga els errors i continua com si res"))
        if t in ("executeCommand", "ssh"):
            avisos.append((nom, "pot executar ordres al servidor"))
    a = flux.get("settings") or {}
    if "webhook" in tipus and a.get("saveDataSuccessExecution") != "none":
        avisos.append(("(configuració)", "guarda les dades de totes les execucions correctes"))
    if not a.get("errorWorkflow") and "errorTrigger" not in tipus:
        avisos.append(("(configuració)", "si falla, no avisa ningú"))
    return avisos


def main():
    total = 0
    for fitxer in sys.argv[1:] or sys.exit(__doc__):
        dades = json.load(open(fitxer, encoding="utf-8"))
        for flux in dades if isinstance(dades, list) else [dades]:
            avisos = revisa(flux)
            total += len(avisos)
            print(f"\n{flux['name']}: {len(avisos) or 'cap'} {'avisos' if len(avisos) > 1 else 'avís'}")
            for pas, que in avisos:
                print(f"  - {pas}: {que}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
