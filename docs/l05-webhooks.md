# L5 · Webhooks

!!! abstract "En 1 minut"
    Fins ara el flux mirava el rellotge. Amb un **webhook**, és un altre programa qui el truca. És més ràpid i més eficient, i és també la primera porta que obres: **qui en sap l'adreça, hi pot trucar**.

## Preguntar o que t'avisin

[![Preguntar cada estona no obre cap porta; un webhook avisa a l'instant però n'obre una](assets/images/preguntar-o-avisar.svg){ width="800" loading=lazy }](assets/images/preguntar-o-avisar.svg)

| | Preguntar cada X minuts (*polling*) | Webhook |
| --- | --- | --- |
| Quan t'assabentes | Al cap d'uns minuts | A l'instant |
| Feina inútil | Molta: gairebé sempre no hi ha res | Cap |
| Si el teu n8n està apagat | Ho trobes en tornar | **Es perd**, tret que l'altre hi torni |
| Porta oberta | No | **Sí** |

## Dues adreces

Un webhook d'n8n en té dues:

- `…/webhook-test/l05-peticio`: només mentre tens el flux obert i has clicat *Listen for test event*.
- `…/webhook/l05-peticio`: la de debò. Existeix quan el flux està publicat.

## L'encàrrec

Un formulari de peticions d'ajuda, a `/webhook/l05-peticio`, amb el mètode `POST`:

- Si porta un `correu` que sembla un correu i un `text`, l'escriu a la bústia (amb el camp `text`) i respon **201**.
- Si no, respon **400** i **no fa res més**.

| Pas | Node | Clau |
| --- | --- | --- |
| 1 | *Webhook* | *Respond*: `Using 'Respond to Webhook' Node` |
| 2 | *If* | Dues condicions unides amb *AND* |
| 3 | *HTTP Request* (sortida *true*) | A la bústia |
| 4 | *Respond to Webhook* | *Response Code* 201, a *Options* |
| 5 | *Respond to Webhook* (sortida *false*) | *Response Code* 400 |

El cos del missatge arriba a `$json.body`. Prova-ho des del terminal:

```bash
curl -i http://localhost:5678/webhook/l05-peticio \
  -H 'Content-Type: application/json' \
  -d '{"correu": "pol@empresa.lab", "text": "No puc imprimir"}'
```

```bash
python3 comprova.py l05
```

## No et creguis el que arriba

El formulari del web ja comprova que hi hagi un correu. Per què ho tornes a mirar? Perquè **qui truca al webhook no té per què ser el formulari**. L'ordre de dalt no ha passat per cap web.

Comprova sempre, i dins del flux:

1. Que hi hagi els camps que calen.
2. Que tinguin la **forma** esperada: un correu, un número, una paraula d'una llista.
3. Que no siguin massa llargs.

I respon poca cosa. «Calen correu i text» ajuda. L'error sencer del servidor ajuda sobretot a qui t'ataca: ho veuràs al [laboratori 3](labs/lab3-heretat.md).

## Els codis que has de saber

| Codi | Vol dir | Qui ha d'actuar |
| --- | --- | --- |
| 200, 201, 202 | Fet, creat, rebut i ja ho faré | Ningú |
| 400 | La petició és dolenta | Qui truca |
| 401, 403 | No sé qui ets, sé qui ets i no pots | Qui truca |
| 404 | Això no hi és | Qui truca, o tu si no has publicat |
| 409 | Ja ho havia rebut | Ningú |
| 429 | Massa de pressa | Qui truca, més tard |
| 500, 503 | M'he trencat | **Tu** |

## Errors típics

| Símptoma | Causa |
| --- | --- |
| 404 i *webhook not registered* | El flux no està publicat, o fas servir `/webhook/` en comptes de `/webhook-test/` |
| Sempre respon 200 | El *Webhook* està en *Immediately* i no espera el teu *Respond* |
| Tot dona 400 | Has escrit `$json.correu`: és `$json.body.correu` |

??? tip "Pista"
    Per al correu, la condició *matches regex* amb `^[^@\s]+@[^@\s]+$`. I a l'esquerra, `{{ $json.body.correu ?? '' }}`, perquè un camp que falta no trenqui la comparació.

??? success "Solució"
    `./importa.sh l05`

## Comprova que ho tens

??? question "El teu webhook té un nom molt llarg i difícil d'endevinar. Ja és segur?"
    No. L'adreça acaba als registres, als historials i als missatges. Un nom llarg ajuda, però no substitueix una clau. És la [L7](l07-credencials.md).

??? question "Qui truca rep un 503. Què hauria de fer?"
    Tornar-ho a provar més tard. Un 5xx és culpa del servidor i pot ser passatger. Amb un 400, repetir-ho no serveix de res.
