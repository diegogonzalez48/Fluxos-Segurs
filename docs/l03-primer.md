# L3 · El primer flux

!!! abstract "En 1 minut"
    Cada minut, el teu flux preguntarà com té el disc `srv01` i ho escriurà a una bústia. Tres caixes. Aprendràs a **mirar què passa entre caixa i caixa**, que és el que faràs la resta del curs.

## Dues adreces per al mateix lloc

Abans de res, l'error número u:

| Qui hi va | Adreça |
| --- | --- |
| **Tu**, amb el navegador | `http://localhost:8088` |
| **n8n**, des d'un flux | `http://serveis:8080` |

n8n viu en un contenidor. Per a ell, `localhost` és ell mateix. Dins dels fluxos, sempre `serveis:8080`.

## L'encàrrec

Cada minut:

1. Demana `http://serveis:8080/estat`.
2. Escriu a `http://serveis:8080/bustia` un missatge que digui quin equip és i quant disc té ocupat.

## Pas a pas

**El disparador.** *Create workflow*, i tria **Schedule Trigger**. A *Trigger Interval*, `Minutes`, i `1`.

**La pregunta.** Clica el **+** i busca **HTTP Request**.

- *Method*: `GET`
- *URL*: `http://serveis:8080/estat`

Clica *Execute step*. A la dreta surt la resposta:

```json
{ "nom": "srv01", "disc": 87, "copia_hores": 5, "responsable": { "nom": "Marta", "correu": "marta@empresa.lab" } }
```

**L'enviament.** Un altre **HTTP Request**:

- *Method*: `POST`
- *URL*: `http://serveis:8080/bustia`
- Activa *Send Body*, *Body Content Type* `JSON`, *Specify Body* `Using JSON`
- A *JSON*, clica *Expression* i escriu:

```text
{{ JSON.stringify({ text: `El disc de ${$json.nom} és al ${$json.disc} %` }) }}
```

El que hi ha entre `{{ }}` és una **expressió**: s'omple amb les dades del pas anterior, que són a `$json`. Mira'n el resultat a sota mateix, abans d'executar res.

**Prova i publica.** Clica *Execute workflow* i mira <http://localhost:8088>: hi ha d'haver el missatge. Després, *Publish*. Des d'ara s'executa sol, també amb el navegador tancat.

!!! tip "Posa nom a les caixes"
    «HTTP Request» i «HTTP Request1» no diuen res. «Mira el disc» i «Escriu a la bústia», sí. D'aquí a sis mesos ho agrairàs, i quan falli, l'avís dirà el nom de la caixa.

## Comprova-ho

```bash
python3 comprova.py l03
```

Espera fins a 90 segons: vol veure que s'executa **sol**.

## On mirar quan no va

A dalt, la pestanya *Executions* té la llista de cada vegada que s'ha executat. Clica'n una i veuràs les dades de cada pas, com en una pel·lícula aturada.

Això és molt útil i també un problema: **tot el que passa pel flux es queda guardat aquí**. A la [L10](l10-dades.md) hi posarem remei.

## Errors típics

| Símptoma | Causa |
| --- | --- |
| `ECONNREFUSED 127.0.0.1:8088` | Has posat `localhost` dins del flux |
| *The request was blocked* o un error de SSRF | L'adreça no és `serveis`. La protecció de la L2 fa la seva feina |
| Arriba el text `{{ … }}` tal com és | El camp està en *Fixed* i no en *Expression* |
| Va quan cliques, però no sol | Falta *Publish* |

??? tip "Pista"
    Si el JSON surt en vermell, comprova que l'expressió comença per `{{ JSON.stringify(`. Escriure el JSON a mà amb expressions a dins es trenca el dia que un text porta cometes.

??? success "Solució"
    `./importa.sh l03`. Són tres passos: *Schedule Trigger* → *HTTP Request* (GET) → *HTTP Request* (POST).

**Quan acabis, retira aquest flux** (*Unpublish*). Un flux d'exemple que s'executa cada minut fa soroll per sempre.

## Comprova que ho tens

??? question "Per què fem servir `JSON.stringify` i no escrivim el JSON a mà?"
    Perquè escapa cometes i salts de línia. Si el nom d'un equip porta cometes, el JSON fet a mà es trenca o, pitjor, deixa que qui escriu el nom hi afegeixi camps.

??? question "Quina diferència hi ha entre *Execute workflow* i *Publish*?"
    El primer l'executa un cop, ara, per provar. El segon el deixa en marxa.
