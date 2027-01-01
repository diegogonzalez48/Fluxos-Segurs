# Fluxos segurs

**🌐 Web: <https://diegogonzalez48.github.io/Fluxos-Segurs/>**

Automatitzar amb n8n sense regalar les claus. Curs d'autoaprenentatge amb correcció automàtica: cadascú amb el seu n8n. CFGS ASIX, perfil professional en ciberseguretat (material de suport per a 0373, 0374, 0378, C037, C038 i 0379).

| Part | Contingut |
| --- | --- |
| [Com estudiar](docs/com-estudiar.md) | El cicle de cada lliçó i què fer quan t'encalles |
| [L0–L3](docs/l00-que-es.md) | Què és un flux, Zapier, Make i n8n, instal·lar-lo i el primer flux |
| [L4–L6](docs/l04-json.md) | JSON, webhooks i errors |
| [L7–L11](docs/l07-credencials.md) | Credencials, signatures i proxy, còpies, dades personals i IA |
| [Laboratoris 1–4](docs/labs/lab1-alerta.md) | Alerta a tiquet, alta amb aprovació, flux heretat i exercici porpra |

## El laboratori

```bash
cd exemples
./prepara.sh                    # claus i testimonis, a secrets/ (git els ignora)
docker compose up -d            # n8n a localhost:5678, serveis simulats a localhost:8088
python3 comprova.py l02         # el comprovador diu què falta
```

Tot escolta només a `127.0.0.1` i no cal cap compte extern. `atac.py` i els fluxos `lab3-heretat` i `lab4-obert` són vulnerables a posta: només per al laboratori.

## Proves

`proves/prova.sh` fa el curs sencer com un alumne: carrega els fluxos vulnerables i comprova que suspenen, carrega les solucions i comprova que aproven, i restaura una còpia amb la clau bona i amb una de dolenta.

**Provat el 29/12/2026** a GitHub, amb Ubuntu 26.04 i n8n 3.7.5.

**No provat:** fer els fluxos a mà des de l'editor de la 3.7.5 (les solucions es carreguen per ordres), Windows i macOS, Zabbix de debò al laboratori 1, el límit de 24 hores del laboratori 2, un model d'IA real a la L11 i un certificat públic a la L8.

## Web i manteniment

Es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main`.

| Component | On es canvia | Quan |
| --- | --- | --- |
| n8n | `exemples/.env` | **Cada mes**: n8n publica avisos de seguretat cada dues setmanes, més o menys |
| Python i Nginx | `exemples/.env` | Cada curs |
| Preus i límits de Zapier i Make | `docs/l01-comparar.md` | Cada curs |
| Zensical 0.1.8 (beta, MIT) | `requirements.in` | Dependabot |

- `exemples.yml`: el curs sencer, quan canvien els exemples i l'1 de cada mes. `auditoria.yml`: `pip-audit`, ShellCheck i enllaços. Dependabot, cada dilluns; no vigila les versions de `.env`.

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). n8n té la seva pròpia llicència i no s'hi distribueix.
