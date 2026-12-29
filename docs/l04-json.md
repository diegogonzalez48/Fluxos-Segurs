# L4 · Les dades: JSON

!!! abstract "En 1 minut"
    Les dades viatgen en **JSON**. n8n les tracta com una llista d'elements i **fa cada pas una vegada per element**. Si això ho entens, la meitat dels errors desapareixen.

## Llegir JSON

```json
{
  "total": 4,
  "equips": [
    { "nom": "srv01", "disc": 87, "responsable": { "correu": "marta@empresa.lab" } },
    { "nom": "srv02", "disc": 41, "responsable": { "correu": "pol@empresa.lab" } }
  ]
}
```

| Vull | Escric |
| --- | --- |
| El total | `$json.total` |
| El nom del primer equip | `$json.equips[0].nom` |
| El correu del seu responsable | `$json.equips[0].responsable.correu` |
| Un camp que potser no hi és | `$json.equips[0].telefon ?? 'sense telèfon'` |

Les claus `{ }` són un objecte: camps amb nom. Els claudàtors `[ ]`, una llista, i **es compta des de zero**.

## Una resposta no és una llista

Quan n8n demana `/equips`, rep **un** element que té una llista a dins. Si hi poses un filtre, filtra un sol element. Primer s'ha d'obrir:

```text
1 element                 4 elements              2 elements           1 element
{equips:[4]}  → Split Out →  un per equip  → Filter →  els plens  → Aggregate →  tots junts
```

Sense l'últim pas, l'enviament es faria **dues vegades**, una per equip. A vegades és el que vols. Amb dos-cents equips, no.

## L'encàrrec

Cada minut, un **sol** missatge a la bústia amb els equips que tenen el disc a **més del 80 %**. De cadascun, només el nom i el correu del responsable.

| Pas | Node | Què hi poses |
| --- | --- | --- |
| 1 | *Schedule Trigger* | Cada minut |
| 2 | *HTTP Request* | `GET http://serveis:8080/equips` |
| 3 | *Split Out* | El camp que té la llista |
| 4 | *Filter* | `{{ $json.disc }}`, *is greater than*, `80` |
| 5 | *Edit Fields (Set)* | Dos camps nous: `equip` i `avisar` |
| 6 | *Aggregate* | *All Item Data (Into a Single List)* |
| 7 | *HTTP Request* | `POST` a la bústia |

Executa'l pas a pas i mira el número que surt a la línia entre caixes: ha de dir 1, 4, 2, 2, 1.

```bash
python3 comprova.py l04
```

## Triar camps és seguretat

El pas 5 sembla decoratiu i no ho és. *Edit Fields* deixa passar **només** els camps que tries. Tot el que no hi surt no arriba al pas següent, ni al xat, ni al correu d'algú.

La regla per a tot el curs: **tria el que passa, no el que treus**. Si demà l'API hi afegeix el telèfon, una llista de «coses que trec» el deixaria passar.

## Errors típics

| Símptoma | Causa |
| --- | --- |
| El missatge arriba quatre vegades | Falta *Aggregate* |
| El filtre ho deixa passar tot o res | Falta *Split Out*, o compares text amb números: `"9" > "80"` és cert |
| `Cannot read properties of undefined` | Un nivell del camí no existeix. Fes servir `?.`: `$json.responsable?.correu` |
| Surt `bd01` | Té exactament el 80 %. «Més de 80» no l'inclou |

??? tip "Pista"
    A *Split Out*, el camp s'escriu sol, sense claus: `equips`. I al darrer pas, la llista és al camp que hagis triat a *Aggregate*.

??? success "Solució"
    `./importa.sh l04`. L'últim pas envia:

    ```text
    {{ JSON.stringify({ text: 'Discs plens', plens: $json.plens }) }}
    ```

Recorda retirar-lo en acabar.

## Comprova que ho tens

??? question "Un pas rep 5 elements. Quantes peticions fa un *HTTP Request*?"
    Cinc, una per element. Si només en vols una, ajunta'ls abans.

??? question "Què val `$json.equips[1].nom` a l'exemple de dalt?"
    `srv02`. El primer és el zero.

??? question "Per què és millor triar els camps que passen que treure els que sobren?"
    Perquè si demà n'apareix un de nou, no es cola sense que ningú ho hagi decidit.
