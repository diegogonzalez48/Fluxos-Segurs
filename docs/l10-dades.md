# L10 · Dades personals

!!! abstract "En 1 minut"
    n8n ho guarda **tot**: cada execució, amb les dades de cada pas. És fantàstic per trobar errors i un problema quan hi passen noms i DNI. Avui veuràs que «no guardar» no vol dir exactament això.

## Fes la prova

Si tens publicat el flux de la L5, envia-hi una petició amb un nom inventat. Després ves a *Executions*: el nom hi és, a cada pas, per a tothom que tingui accés a l'editor. I hi serà fins que alguna cosa l'esborri.

Suma-hi: cent peticions al dia, durant un any, i ningú no recorda que això existeix. Acabes de crear una base de dades de persones **que no surt a cap inventari**.

## Les tres preguntes

El Reglament de protecció de dades, dit en tres preguntes:

1. **Ho necessito?** Si només compto altes per curs, no vull el nom. És la *minimització*.
2. **Fins quan?** Si ja he creat el compte, què hi fa encara la petició? És la *limitació del termini*.
3. **Qui ho veu?** Qui edita fluxos veu totes les execucions.

## L'encàrrec

Webhook `POST l10-alta`, amb la mateixa clau `X-Clau` de la L7. Arriba:

```json
{ "referencia": "A-17", "curs": "ASIX1", "nom": "…", "dni": "…", "telefon": "…" }
```

- A la bústia hi arriben **només** la referència i el curs.
- n8n **no es queda** el nom, ni el DNI, ni el telèfon.

### Al flux

Un *Edit Fields* que triï els dos camps, just després del webhook, com a la [L4](l04-json.md).

### A la configuració del flux

Menú dels tres punts ‣ *Settings*:

| Opció | Valor |
| --- | --- |
| *Save successful production executions* | `Do not save` |
| *Save failed production executions* | `Do not save` |
| *Save manual executions* | `Do not save` |

```bash
python3 comprova.py l10
```

## «No guardar» vol dir «esborrar després»

El comprovador fa una cosa que l'editor no fa: obre la **base de dades** i hi busca el nom.

Quan vam preparar aquesta lliçó amb la configuració de fàbrica, el nom **continuava allà**. L'execució no surt a la llista, però n8n només l'havia marcada per esborrar. L'esborrat de debò es fa per tandes, i per defecte deixa passar una hora de marge.

Per això el nostre `compose.yaml` porta:

```yaml
EXECUTIONS_DATA_HARD_DELETE_BUFFER: "0"         # sense marge
EXECUTIONS_DATA_PRUNE_HARD_DELETE_INTERVAL: "1" # neteja cada minut
```

Amb això, a les proves va desaparèixer en menys d'un minut.

??? info "Per anar més enllà: encara queda un rastre"
    Després de l'esborrat, la base ja no té el registre. Però vam buscar el DNI de prova als **bytes** del fitxer i encara hi era: SQLite deixa l'espai lliure sense netejar-lo fins que l'aprofita.

    Per això el disc s'ha de **xifrar**, i les còpies del fitxer sencer s'han de tractar com si portessin dades. La millor manera de no haver d'esborrar una dada és no rebre-la: si pots, demana a qui truca que no te l'enviï.

!!! warning "El preu"
    Sense execucions guardades, quan falli no podràs mirar què va passar. Una sortida: guarda-les en un flux de proves **amb dades inventades**, i no en el de debò. I l'avís d'error de la [L6](l06-errors.md) continua funcionant.

## Els altres llocs

| On queda | Què fer-hi |
| --- | --- |
| El xat o el correu on avises | Envia la referència i un enllaç, no la fitxa |
| La resposta del webhook | Respon «rebut», no el que has rebut |
| L'adreça (`?dni=…`) | Mai: surt a tots els registres. Dades, sempre al cos |
| Les dades fixades (*Pin data*) | S'exporten amb el flux. Només dades inventades |
| Les còpies de seguretat | També s'han d'esborrar algun dia |

## Comprova que ho tens

??? question "Un flux envia al xat «Alta de Marta Puig, DNI 12…». Què hi canvies?"
    «Alta A-17 pendent de revisar», amb un enllaç al programa on hi ha la fitxa. Allà cal contrasenya i queda registrat qui la mira.

??? question "Has posat *Do not save*. Pots dir que n8n no tracta dades personals?"
    No. Hi passen, encara que sigui per un moment, i això ja és un tractament. S'ha d'apuntar al registre d'activitats.
