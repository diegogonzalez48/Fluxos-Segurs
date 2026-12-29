# Laboratori 1 · D'alerta a tiquet

!!! abstract "En 1 minut"
    El monitoratge veu una avaria i truca al teu flux. Tu obres **un** tiquet i avises l'equip **un** cop, encara que l'alerta arribi tres vegades. Quan s'arregla, el tanques. Temps: 2 hores.

## La situació

El programa de monitoratge torna a enviar l'alerta si no rep resposta de seguida. El flux d'abans obria un tiquet cada vegada, i l'equip va acabar silenciant el xat.

Això és el que arriba a `POST lab1-alerta`, amb la capçalera `X-Clau`:

```json
{ "id": 501, "estat": "PROBLEMA", "equip": "srv01", "text": "Fa 3 dies que no hi ha còpia" }
```

Quan s'arregla, arriba el mateix amb `"estat": "RESOLT"`.

## El programa de tiquets

| Petició | Què fa |
| --- | --- |
| `POST /tiquets` amb `{ "clau", "titol" }` | Si la clau és nova, el crea i respon **201**. Si ja la tenia, torna el que hi havia i respon **200** |
| `POST /tiquets/tanca` amb `{ "clau" }` | El tanca |
| `POST /xat` amb `{ "text" }` | Escriu al xat, amb **un altre testimoni** |

## Què ha de fer

1. Sense la clau, no s'hi entra.
2. La mateixa alerta tres vegades deixa **un** tiquet i **un** missatge.
3. `RESOLT` tanca el tiquet que toca.
4. Si el programa de tiquets falla un moment, ho torna a provar.

```bash
python3 comprova.py lab1
```

## Abans de tocar res

Dibuixa-ho en un paper: caixes i fletxes. On es divideix el camí? Com saps si el tiquet és nou?

??? tip "Pista 1: com sé si és nou?"
    La resposta ho diu, però al **codi**, no al cos. A l'*HTTP Request*, *Options ‣ Response ‣ Include Response Headers and Status*. Llavors tens `$json.statusCode`.

??? tip "Pista 2: quina clau li poso?"
    Una que sigui la mateixa per a la mateixa avaria i diferent per a una altra: l'`id` de l'alerta. L'hora no serveix, perquè canvia a cada intent.

??? tip "Pista 3: el flux no respon"
    Els tres camins han d'acabar al *Respond to Webhook*: el nou, el repetit i el resolt.

??? success "Solució"
    `./importa.sh lab1`

    Webhook → *If* `PROBLEMA`? → sí: obre el tiquet (3 reintents) → *If* 201? → sí: xat → respon. Els altres dos camins van directes a respondre, i el `RESOLT`, després de tancar.

## Per explicar-ho

A la llibreta, en cinc línies: per què els reintents són segurs **aquí** i no ho serien si el programa de tiquets no conegués les claus.

## Amplia-ho

- Amb [Monitoratge segur](https://diegogonzalez48.github.io/Monitoratge-Segur/) muntat, fes que sigui Zabbix qui truqui. (No provat en aquest curs.)
- Si arriba un `RESOLT` d'una alerta que no coneixes, el programa de tiquets respon 404 i el flux falla. És el que vols?
