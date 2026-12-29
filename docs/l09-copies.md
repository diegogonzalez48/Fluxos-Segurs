# L9 · Actualitzar i copiar

!!! abstract "En 1 minut"
    Un n8n vell és una porta oberta amb totes les claus a dins. S'ha d'actualitzar sovint, i per fer-ho sense por cal una còpia que **hagis restaurat**. I hi ha un parany: la còpia sense la clau no val res.

## Per què corre pressa

Unes quantes fallades d'un any:

| Fallada | Què permetia | Corregida a |
| --- | --- | --- |
| [CVE-2026-21858](https://www.securityweek.com/critical-vulnerability-exposes-n8n-instances-to-takeover-attacks/amp/) (10 sobre 10) | Llegir fitxers del servidor i arribar a controlar-lo, **sense compte** | 1.121.0 |
| [CVE-2026-25049](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-011/) | Executar ordres al servidor a qui pot editar fluxos | 1.123.17 i 2.5.2 |
| [CVE-2026-44791](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-057/) | **Saltar-se la correcció** d'una fallada anterior | 1.123.43, 2.20.7 i 2.22.1 |
| [Avisos del 23/12/2026](https://community.n8n.io/t/security-update-23-december-2026/339735) | Set més, cinc de greus | 1.123.112, 2.50.19 i 3.7.5 |

Dues lliçons. La primera: **hi ha fallades que no necessiten contrasenya**, i per això la L2 i la L8 tanquen l'editor. La segona: haver actualitzat al febrer no serveix al desembre.

n8n publica un avís de seguretat al seu fòrum, a la categoria *Security Advisories*, cada dues setmanes, més o menys. Posa-t'ho al calendari.

## Què s'ha de copiar

| Què | On és | Xifrat? |
| --- | --- | --- |
| Els fluxos i les execucions | A la base de dades d'n8n | **No** |
| Les credencials | A la mateixa base | Sí |
| **La clau** | `secrets/clau_n8n`. n8n també en desa una còpia al fitxer `config` del seu volum | És la clau |
| `compose.yaml` i `.env` | A la carpeta | No, i no hi ha secrets |

!!! danger "La còpia que surt a moltes guies ja no serveix"
    El consell habitual és exportar les credencials amb `n8n export:credentials` i guardar la clau. La primera versió d'aquesta lliçó ho feia així. En restaurar-la en un n8n nou, **amb la clau bona, no se'n va poder obrir cap**.

    Des de la versió 3 hi ha dues claus. La teva, `clau_n8n`, només obre una segona clau, que és la que xifra les credencials. I aquesta segona viu **dins de la base de dades**. Per això s'ha de copiar la base sencera. Ho vam descobrir perquè ho vam restaurar.

## 1 · Fes la còpia

```bash
./copia.sh
```

```text
Còpia a copies/2026-12-29-101500. Guarda secrets/clau_n8n en un altre lloc: sense ella no es pot obrir.
```

n8n s'atura uns segons mentre es copia la base, perquè ningú no hi escrigui a mitges. A la carpeta hi ha:

| Fitxer | Per a què |
| --- | --- |
| `database.sqlite` | Restaurar-ho tot |
| `fluxos.json` | Llegir els fluxos, comparar-los o guardar-los a Git, després de passar-hi `revisa.py` |
| `versio.txt` | Restaurar amb la mateixa versió |

La clau no hi és, **a posta**. Junts, són la caixa forta amb la clau posada.

!!! warning "La còpia també porta el que ha passat pels fluxos"
    Les credencials van xifrades, però les execucions no. Al laboratori hi vam trobar escrita la clau `X-Clau` de qui trucava als webhooks, perquè n8n desa les capçaleres. Tracta la còpia com un secret, i mira la [L10](l10-dades.md).

## 2 · Perd la clau

Abans que et passi de debò:

```bash
./restaura.sh --sense-clau
```

El guió engega un n8n nou, d'un sol ús i sense xarxa, i hi posa la còpia amb una clau diferent. El teu no es toca.

```text
La base de dades hi és, però les credencials NO es poden obrir: la clau no és la bona.
```

Això és el que et trobaries: tots els fluxos i **ni una sola clau**. Tocaria anar programa per programa a fer-ne de noves.

## 3 · Restaura-la bé

```bash
./restaura.sh
python3 comprova.py l09
```

Una còpia que no has restaurat mai no és una còpia: és una esperança. Més a [Còpies segures](https://diegogonzalez48.github.io/Copies-Segures/).

## 4 · Actualitza

Sempre en aquest ordre:

1. Llegeix els [canvis de la versió](https://docs.n8n.io/changelog). Si canvia el primer número, llegeix-los **sencers**.
2. `./copia.sh`
3. Canvia `N8N=` a `.env`.
4. `docker compose pull n8n && docker compose up -d`
5. `python3 comprova.py l05 && python3 comprova.py l07`, amb els fluxos publicats.

!!! warning "No hi ha marxa enrere fàcil"
    En engegar-se, la versió nova **modifica la base de dades**. Tornar a la imatge d'abans amb la mateixa base pot no funcionar. La marxa enrere de debò és la còpia del pas 2.

??? info "Per anar més enllà: per què no hi posem `latest`"
    Amb `latest`, un `docker compose pull` et pot canviar de versió major sense avisar-te, un divendres a la tarda. Amb el número escrit saps què tens i què canvies. A canvi, t'has d'encarregar de mirar-ho.

## Errors típics

| Símptoma | Causa |
| --- | --- |
| *Credentials could not be decrypted* | La clau no és la de la còpia |
| La còpia surt buida | n8n encara no estava a punt |
| Has restaurat en un altre equip i els avisos arriben dobles | La base porta els fluxos **publicats**. Atura el vell abans d'engegar el nou |

## Comprova que ho tens

??? question "Et roben la carpeta de còpies. És greu?"
    Sí. Les credencials no les poden obrir, si la clau era a un altre lloc. Però tenen els fluxos, que expliquen com funciona l'empresa, i totes les execucions guardades, amb les dades que hi hagi.

??? question "Quant de temps pots estar sense actualitzar?"
    Depèn de què s'arregla i de qui hi arriba. Si la fallada no demana compte i el teu n8n es veu des de fora, hores. Si només hi arribes tu, dies. «Mai» no és una resposta.
