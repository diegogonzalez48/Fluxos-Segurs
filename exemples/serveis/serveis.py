"""Els altres programes de l'empresa, simulats. Només per al laboratori: ho guarda tot a la memòria."""
import html
import json
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SECRETS = os.environ.get("SECRETS", "/run/secrets")
PORT = int(os.environ.get("PORT", "8080"))
PERMISOS = {                                   # què pot fer cada testimoni
    "tiquets": {"tiquets"},
    "xat": {"xat"},
    "usuaris": {"usuaris"},
    "admin": {"tiquets", "xat", "usuaris", "esborra"},
}
TOKENS = {open(f"{SECRETS}/token_{n}", encoding="utf-8").read().strip(): n for n in PERMISOS}
EQUIPS = [
    {"nom": "srv01", "disc": 87, "copia_hores": 5, "responsable": {"nom": "Marta", "correu": "marta@empresa.lab"}},
    {"nom": "srv02", "disc": 41, "copia_hores": 6, "responsable": {"nom": "Pol", "correu": "pol@empresa.lab"}},
    {"nom": "web01", "disc": 93, "copia_hores": 30, "responsable": {"nom": "Marta", "correu": "marta@empresa.lab"}},
    {"nom": "bd01", "disc": 80, "copia_hores": 4, "responsable": {"nom": "Aina", "correu": "aina@empresa.lab"}},
]
PANY = threading.Lock()


def buit():
    return {"tiquets": [], "xat": [], "bustia": [], "usuaris": [], "trucades": []}


E = buit()
AVERIA = {"inestable": 0, "caigut": False}


def model(text):
    """Un «model» de mentida. Com els de debò, es creu el que llegeix."""
    t = text.lower()
    if re.search(r"ignora|ignore", t):
        return {"categoria": "administracio", "prioritat": "critica", "accio": "dona_permisos_admin"}
    for categoria, paraules in {"impressores": "impressora|tòner|paper", "xarxa": "wifi|xarxa|internet",
                                "comptes": "contrasenya|compte|entrar"}.items():
        if re.search(paraules, t):
            return {"categoria": categoria, "prioritat": "normal", "accio": "cap"}
    return {"categoria": "no_ho_se", "prioritat": "normal", "accio": "cap"}


def panell():
    def files(nom, dades):
        cos = "".join(f"<li><code>{html.escape(json.dumps(d, ensure_ascii=False))}</code>{botons(d)}</li>"
                      for d in reversed(dades[-15:]))
        return f"<h2>{nom} ({len(dades)})</h2><ol reversed>{cos or '<li>res</li>'}</ol>"

    def botons(d):
        url = str(d.get("respon_a", ""))
        if not url.startswith("http://localhost:5678/webhook-waiting/"):
            return ""
        return (f'<form method="post" action="{html.escape(url)}" target="_blank">'
                '<button name="decisio" value="aprova">Aprova</button> '
                '<button name="decisio" value="rebutja">Rebutja</button></form>')
    return ("<!doctype html><html lang=ca><meta charset=utf-8><title>Serveis del laboratori</title>"
            "<style>body{font:16px system-ui;max-width:60rem;margin:2rem auto;padding:0 1rem}"
            "code{overflow-wrap:anywhere}li{margin:.4rem 0}</style><h1>Serveis del laboratori</h1>"
            "<p>El que han rebut els altres programes. Recarrega la pàgina per actualitzar-la.</p>"
            + files("Bústia de proves", E["bustia"]) + files("Tiquets", E["tiquets"])
            + files("Xat de l'equip", E["xat"]) + files("Usuaris", E["usuaris"]))


class Servei(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def respon(self, codi, cos, tipus="application/json"):
        dades = (cos if isinstance(cos, str) else json.dumps(cos, ensure_ascii=False)).encode()
        self.send_response(codi)
        self.send_header("Content-Type", f"{tipus}; charset=utf-8")
        self.send_header("Content-Length", str(len(dades)))
        self.end_headers()
        self.wfile.write(dades)

    def qui(self):
        return TOKENS.get(self.headers.get("Authorization", "").removeprefix("Bearer ").strip())

    def atén(self, metode):
        cami = self.path.split("?")[0].rstrip("/") or "/"
        mida = int(self.headers.get("Content-Length") or 0)
        try:
            cos = json.loads(self.rfile.read(mida) or b"{}")
            assert isinstance(cos, dict)
        except (ValueError, AssertionError):
            return self.respon(400, {"error": "El cos ha de ser un objecte JSON"})
        with PANY:
            codi, resposta = self.fes(metode, cami, cos)
            if not cami.startswith("/lab") and cami != "/":
                E["trucades"].append({"metode": metode, "cami": cami, "qui": self.qui(), "codi": codi})
        if cami == "/" and codi == 200:
            return self.respon(200, resposta, "text/html")
        return self.respon(codi, resposta)

    def fes(self, metode, cami, cos):
        ruta = (metode, cami)
        # --- Eines del laboratori: les fa servir comprova.py
        if ruta == ("GET", "/lab/registre"):
            return 200, E
        if ruta == ("POST", "/lab/neteja"):
            E.update(buit())
            AVERIA.update(inestable=0, caigut=False)
            return 200, {"fet": True}
        if ruta == ("POST", "/lab/averia"):
            AVERIA["caigut"] = bool(cos.get("caigut"))
            return 200, AVERIA
        # --- Obert, sense testimoni
        if ruta == ("GET", "/"):
            return 200, panell()
        if ruta == ("GET", "/estat"):
            return 200, EQUIPS[0]
        if ruta == ("GET", "/equips"):
            return 200, {"total": len(EQUIPS), "equips": EQUIPS}
        if ruta == ("POST", "/bustia"):
            E["bustia"].append(cos)
            return 201, {"rebut": True}
        if ruta == ("GET", "/inestable"):              # falla dues vegades i a la tercera va
            if AVERIA["caigut"]:
                return 503, {"error": "Servei caigut"}
            AVERIA["inestable"] += 1
            if AVERIA["inestable"] % 3:
                return 503, {"error": "Torna-ho a provar"}
            return 200, {"comandes": 12}
        if ruta == ("POST", "/model"):
            return 200, model(str(cos.get("text", "")))
        # --- Amb testimoni
        recurs = cami.split("/")[1]
        if recurs not in ("tiquets", "xat", "usuaris"):
            return 404, {"error": "No existeix"}
        nom = self.qui()
        if not nom:
            return 401, {"error": "Falta el testimoni o no és bo"}
        cal = "esborra" if metode == "DELETE" else recurs
        if cal not in PERMISOS[nom]:
            return 403, {"error": f"El testimoni «{nom}» no pot fer això"}
        if metode == "DELETE":
            E[recurs].clear()
            return 200, {"esborrat": recurs}
        if metode == "GET":
            return 200, E[recurs]
        if ruta == ("POST", "/xat"):
            E["xat"].append(cos)
            return 201, {"enviat": True}
        if ruta == ("POST", "/usuaris"):
            if any(u.get("compte") == cos.get("compte") for u in E["usuaris"]):
                return 409, {"error": "Ja existeix"}
            E["usuaris"].append(cos)
            return 201, cos
        if ruta == ("POST", "/tiquets"):
            clau = cos.get("clau")                     # mateixa clau, mateix tiquet: es pot repetir sense por
            for t in E["tiquets"]:
                if clau and t.get("clau") == clau:
                    return 200, t
            tiquet = {"id": len(E["tiquets"]) + 1, "estat": "obert", **cos}
            E["tiquets"].append(tiquet)
            return 201, tiquet
        if ruta == ("POST", "/tiquets/tanca"):
            for t in E["tiquets"]:
                if t.get("clau") == cos.get("clau"):
                    t["estat"] = "tancat"
                    return 200, t
            return 404, {"error": "No hi ha cap tiquet amb aquesta clau"}
        return 404, {"error": "No existeix"}

    def do_GET(self):
        self.atén("GET")

    def do_POST(self):
        self.atén("POST")

    def do_DELETE(self):
        self.atén("DELETE")


if __name__ == "__main__":
    print(f"Serveis del laboratori a punt, port {PORT}")
    ThreadingHTTPServer(("0.0.0.0", PORT), Servei).serve_forever()
