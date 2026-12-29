# Com estudiar amb aquest curs

!!! abstract "En 1 minut"
    Llegeix, construeix-ho **tu**, passa el comprovador i només després mira la solució. Si el comprovador diu que sí, continua. Si diu que no, et diu què falta.

## El cicle de cada lliçó

1. **Llegeix** la part d'explicació. Són pocs minuts.
2. **Construeix** el flux a mà, seguint l'encàrrec.
3. **Publica'l** amb el botó *Publish*. Un flux sense publicar només funciona mentre el mires.
4. **Comprova'l**:

    ```bash
    python3 comprova.py l05
    ```

    ```text
    L05 · Webhooks
      ✔ Una petició completa torna un 201
      ✔ I arriba a la bústia
      ✘ {"text": "Sense correu"} torna 201, i hauria de ser 400

    Encara no. Arregla-ho i torna-ho a provar.
    ```

5. **Respon** les preguntes del final sense mirar. Les respostes són als desplegables.

El comprovador no mira **com** ho has fet: truca al teu flux i mira què passa. Si el teu camí és diferent del meu i funciona, és bo.

## Quan t'encallis

| Quant fa | Què fer |
| --- | --- |
| 5 minuts | Clica cada pas del flux i mira què hi entra i què en surt. La majoria d'errors es veuen aquí |
| 15 minuts | Obre la **pista** de la lliçó |
| 30 minuts | Obre la **solució**, tanca-la i torna-ho a fer sense mirar |

Per carregar la solució al teu n8n:

```bash
./importa.sh credencials     # només la primera vegada
./importa.sh l05
```

Abans, retira el teu flux (*Unpublish*): dos fluxos publicats no poden tenir el mateix webhook.

## On vaig?

```bash
python3 comprova.py progres
```

```text
✔ l02   Instal·lar-lo a casa teva        29/12/2026
✔ l03   El primer flux                   30/12/2026
· l04   Les dades: JSON
```

Es guarda al teu ordinador i no s'envia enlloc.

## Un ritme possible

| Setmana | Què | Hores |
| --- | --- | --- |
| 1 | L0 a L3 | 3 i mitja |
| 2 | L4 a L6 | 3 i quart |
| 3 | L7 i L8 | 2 i tres quarts |
| 4 | L9 a L11 | 3 |
| 5 i 6 | Els quatre laboratoris | 8 |

## Una llibreta

Escriu dues línies per lliçó: **què m'ha fallat** i **com ho he trobat**. Al cap d'un mes serà la part més útil del curs, i si fas el [projecte](annexos/moduls.md), ja tens mitja memòria.

!!! question "I si faig servir una IA per avançar?"
    Per entendre un error, endavant. Però no hi enganxis mai el contingut de `secrets/` ni un flux exportat sense passar-li abans [`revisa.py`](l07-credencials.md#revisar-un-flux). I si et fa el flux sencer, el comprovador dirà que sí i tu no hauràs après res.
