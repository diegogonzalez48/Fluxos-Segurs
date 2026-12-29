# L6 · Quan falla

!!! abstract "En 1 minut"
    Els altres programes fallaran. La pregunta és si te n'assabentes tu o te'n parla un client. Avui: **tornar-ho a provar** quan pot servir, i **avisar** quan no.

## Dos tipus d'error

| | Passatger | Definitiu |
| --- | --- | --- |
| Exemple | 503, 429, la xarxa fa un singlot | 400, 401, el camp no existeix |
| Repetir-ho | **Serveix** | Fa el mateix error més vegades |
| Què fas | Reintents amb una pausa | Avises una persona |

## L'encàrrec

Hi ha un servei, `GET http://serveis:8080/inestable`, que falla dues vegades i va a la tercera.

**Flux A.** Webhook `POST l06-comandes` → demana les comandes → escriu a la bústia quantes n'hi ha.

**Flux B.** S'engega quan un altre flux falla, i escriu a la bústia un text que contingui la paraula **«fallat»**, amb el nom del flux.

### Reintents

Obre el pas que demana les comandes, pestanya *Settings*:

- *Retry On Fail*: activat
- *Max. Tries*: 3
- *Wait Between Tries (ms)*: 1000

### L'avís

1. Crea el flux B. Comença per **Error Trigger**, que no s'engega sol: l'engega n8n.
2. El segon pas escriu a la bústia:

    ```text
    {{ JSON.stringify({ text: `Ha fallat «${$json.workflow.name}» al pas «${$json.execution.lastNodeExecuted}»` }) }}
    ```

3. Publica'l. Després, al **flux A**, menú dels tres punts ‣ *Settings* ‣ *Error Workflow*, i tria el B.

```bash
python3 comprova.py l06
```

El comprovador fa caure el servei de debò i espera que l'avís arribi. Un sol flux B serveix per a tots els altres.

!!! warning "Només avisa de debò"
    L'*Error Workflow* no salta quan proves el flux a mà. Cal que estigui publicat i que falli en una execució de debò.

## El botó que no has de prémer

A la mateixa pestanya hi ha *On Error*, que ve en *Stop Workflow*. Si hi poses *Continue*, el flux segueix **com si res**: la llista d'execucions surt tota verda i les dades no hi són.

*Continue* té sentit si el pas següent mira si hi ha hagut un error i fa alguna cosa. Si no, és amagar la brossa sota l'estora.

## Repetir sense duplicar

Imagina que obres un tiquet, el servidor el crea, i la resposta es perd pel camí. Per a tu ha fallat. Hi tornes, i ara n'hi ha **dos**.

La solució és posar una **clau** a cada petició: «això és l'alerta 501». El servei veu que ja la té i no en fa una altra. Se'n diu **idempotència**: fer-ho tres vegades deixa el mateix que fer-ho una. Ho construiràs al [laboratori 1](labs/lab1-alerta.md).

## Errors típics

| Símptoma | Causa |
| --- | --- |
| No arriba l'avís | El flux B no està publicat, o no l'has triat als *Settings* del flux A |
| Arriba, però sense nom | Fas servir `$json.name`: és `$json.workflow.name` |
| Reintenta un 401 | Els reintents no miren el codi. No els posis on no serveixen |

??? success "Solució"
    `./importa.sh l06-errors l06`

## Comprova que ho tens

??? question "Per què cal una pausa entre reintents?"
    Perquè si el servei està saturat, repetir-ho a l'instant l'enfonsa més. I si cent programes fan el mateix alhora, no s'aixeca mai.

??? question "Qui avisa si falla el flux que avisa?"
    Ningú. Per això l'avís ha de ser el més simple possible, i convé que una eina de fora vigili que n8n respon.
