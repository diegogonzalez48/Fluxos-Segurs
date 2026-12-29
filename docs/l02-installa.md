# L2 · El teu n8n

!!! abstract "En 1 minut"
    Engegaràs n8n al teu ordinador amb dues condicions: que **des de fora no s'hi arribi** i que **la clau que ho xifra tot sigui teva**. Són tres ordres. El que importa és entendre què fan.

## 1 · Baixar i engegar

```bash
git clone https://github.com/diegogonzalez48/Fluxos-Segurs.git
cd Fluxos-Segurs/exemples
./prepara.sh
docker compose up -d
```

`prepara.sh` crea les claus del laboratori dins de `secrets/`. Són diferents a cada ordinador i Git les ignora.

La primera vegada tarda una estona, perquè baixa les imatges. Quan acabi:

| Adreça | Què hi ha |
| --- | --- |
| <http://localhost:5678> | El teu **n8n** |
| <http://localhost:8088> | Els **serveis simulats**: tiquets, xat, usuaris i una bústia de proves |

## 2 · El compte de propietari

Obre n8n i crea el compte. El correu no cal que existeixi: no s'envia res. La contrasenya, llarga i del teu gestor.

!!! danger "Fes-ho de seguida"
    Mentre no hi ha propietari, **el primer que hi entra ho és**. Al teu ordinador no passa res, perquè només hi arribes tu. En un servidor obert a internet, algú pot arribar-hi abans.

n8n t'oferirà registrar la còpia amb un correu, i són funcions extra gratuïtes. El curs no les necessita.

## 3 · Què has engegat

Obre `compose.yaml` i busca-hi aquestes línies:

| Línia | Què evita |
| --- | --- |
| `127.0.0.1:5678:5678` | Que un altre equip de la xarxa arribi al teu n8n. Sense el `127.0.0.1`, Docker l'obriria a tothom, fins i tot saltant-se el tallafocs |
| `N8N_ENCRYPTION_KEY_FILE` | Que la clau es vegi amb `docker inspect` |
| `NODES_EXCLUDE` | Que un flux pugui executar ordres o llegir fitxers del servidor |
| `N8N_SSRF_PROTECTION_ENABLED` | Que un flux pugui trucar a qualsevol equip de la xarxa interna |
| `N8N_BLOCK_ENV_ACCESS_IN_NODE` | Que un flux llegeixi les variables del servidor |
| `N8N_PUBLIC_API_DISABLED` | Una porta que no farem servir |
| `cap_drop` i `no-new-privileges` | Que, si algú surt d'n8n, tingui permisos al contenidor |

??? info "Per anar més enllà: la protecció SSRF"
    *Server-Side Request Forgery*: aconseguir que **el servidor** faci una petició que tu no podries fer. Si un flux truca a una adreça que li dona un desconegut, aquest pot demanar-li `http://192.168.1.1/` i llegir el teu encaminador.

    n8n porta la protecció **apagada** de fàbrica. Aquí és encesa, i només pot parlar amb una màquina interna: `serveis`. Si més endavant vols connectar-hi un altre equip teu, l'has d'afegir a `N8N_SSRF_ALLOWED_HOSTNAMES`.

## 4 · La clau que no pots perdre

n8n xifra totes les credencials amb `secrets/clau_n8n`. Guarda'n una còpia **ara** al gestor de contrasenyes:

```bash
cat secrets/clau_n8n; echo
```

Si la perds, les credencials no es poden recuperar. Ho provaràs a la [L9](l09-copies.md).

## 5 · Comprova-ho

```bash
python3 comprova.py l02
```

```text
L02 · Instal·lar-lo a casa teva
  ✔ n8n respon
  ✔ Els serveis simulats responen
  ✔ Hi ha un compte de propietari
  ✔ Només tu pots entrar a secrets/
  ✔ Des d'un altre equip no s'hi pot entrar

Fet! Pots continuar.
```

## Errors típics

| Símptoma | Causa | Solució |
| --- | --- | --- |
| `port is already allocated` | Un altre programa fa servir el 5678 o el 8088 | Atura'l, o mira'l amb `ss -ltnp` |
| `permission denied … docker.sock` | El teu usuari no pot parlar amb Docker | [Docker CE segur, L1](https://diegogonzalez48.github.io/Docker-CE-Segur/) |
| n8n diu que cal HTTPS per la *secure cookie* | Has entrat amb una IP i no amb `localhost` | Fes servir `localhost`. Si és en una altra màquina: `ssh -L 5678:localhost:5678 -L 8088:localhost:8088 usuari@maquina` |
| `Mismatching encryption keys` | Has canviat la clau i el volum té la vella | Torna a posar la clau d'abans |

!!! warning "No treguis la galeta segura"
    A internet et diran que posis `N8N_SECURE_COOKIE=false` i llestos. Així la sessió viatja sense xifrar. El túnel SSH ho resol igual de ràpid i sense obrir res.

## Comprova que ho tens

??? question "Què canviaria si al compose posés `5678:5678`?"
    Que qualsevol equip de la xarxa arribaria al teu n8n. I com que Docker escriu les seves pròpies regles, el tallafocs de la màquina podria no aturar-ho.

??? question "Per què la clau és en un fitxer i no en una variable?"
    Perquè les variables es veuen amb `docker inspect`, i sovint acaben als registres.
