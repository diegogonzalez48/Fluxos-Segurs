# L7 · Credencials

!!! abstract "En 1 minut"
    Una clau escrita dins d'un pas viatja amb el flux: a l'exportació, a la captura de pantalla, al repositori. Una **credencial** no. Avui trauràs les claus dels passos i donaràs a cadascun **la justa**.

## El problema, en una línia

El camí ràpid és afegir la capçalera a mà:

```text
Authorization: Bearer 3f9c…
```

Funciona. I a partir d'aquí la clau és **dins del flux**. Quan l'exportes per demanar ajuda en un fòrum, la dones a tothom.

Una credencial es desa a part, xifrada amb la clau de la L2. Al flux només hi queda el nom.

## La clau justa

El programa de tiquets té quatre testimonis, a `secrets/`:

| Fitxer | Què pot fer |
| --- | --- |
| `token_tiquets` | Obrir, llegir i tancar tiquets |
| `token_xat` | Escriure al xat |
| `token_usuaris` | Crear i llegir comptes |
| `token_admin` | **Tot, i esborrar-ho** |

Amb `token_admin` tot va a la primera, i per això tanta gent el fa servir. La pregunta no és «funciona?», sinó «**si me'l roben, què poden fer?**».

Prova-ho. Des de `exemples/`:

```bash
curl -X DELETE http://localhost:8088/tiquets -H "Authorization: Bearer $(cat secrets/token_tiquets)"
```

```json
{"error": "El testimoni «tiquets» no pot fer això"}
```

## L'encàrrec

Webhook `POST l07-tiquet`, que rep un `titol`, obre un tiquet i respon amb el número.

- Qui truca ha de portar la capçalera `X-Clau` amb el valor de `secrets/token_webhook`.
- El tiquet s'obre amb el testimoni **de tiquets**, des d'una credencial.
- Dins del flux, cap secret escrit.

### 1 · La credencial de sortida

*Credentials ‣ Create credential ‣* **Bearer Auth**. Digues-li «Tiquets» i enganxa-hi el resultat de `cat secrets/token_tiquets`.

Al pas *HTTP Request*: *Authentication* `Generic Credential Type`, *Generic Auth Type* `Bearer Auth`, i tria «Tiquets». L'adreça és `http://serveis:8080/tiquets`, i el cos, un JSON amb `titol`.

### 2 · La credencial d'entrada

Al *Webhook*: *Authentication* `Header Auth`, i una credencial nova amb *Name* `X-Clau` i *Value* el contingut de `secrets/token_webhook`.

### 3 · Prova-ho

```bash
curl -i http://localhost:5678/webhook/l07-tiquet -H 'Content-Type: application/json' -d '{"titol":"Hola"}'
curl -i http://localhost:5678/webhook/l07-tiquet -H 'Content-Type: application/json' -d '{"titol":"Hola"}' \
  -H "X-Clau: $(cat secrets/token_webhook)"
```

El primer ha de donar 403. El segon, el número del tiquet.

```bash
python3 comprova.py l07
```

## Revisar un flux

Abans de compartir un flux, o de pujar-lo a Git, baixa'l des del menú dels tres punts i passa-hi el revisor:

```bash
python3 revisa.py ~/Baixades/El-meu-flux.json
```

```text
El meu flux: 4 avisos
  - Arriba una petició: webhook sense autenticació ni signatura
  - Obre el tiquet: hi ha un secret escrit al pas: posa'l en una credencial
  - (configuració): guarda les dades de totes les execucions correctes
  - (configuració): si falla, no avisa ningú
```

El tercer el resoldràs a la [L10](l10-dades.md), i el quart ja saps arreglar-lo des de la [L6](l06-errors.md).

Busca les errades més habituals. **Que no trobi res no vol dir que estigui bé**: és una ajuda, no un segell.

!!! danger "Si has publicat una clau"
    Esborrar el fitxer no serveix: ja és a l'historial, i hi ha robots que els llegeixen en minuts. **Revoca-la i fes-ne una de nova**, i després ja netejaràs. Més a [Git segur](https://diegogonzalez48.github.io/Git-Segur/).

## Qui pot fer servir les teves credencials

A l'edició gratuïta, una credencial la fan servir el seu propietari i el propietari de la instància. No es pot compartir. Però compte: **qui pot editar un flux pot fer servir les credencials que el flux ja té**, i enviar el que vulgui on vulgui. Donar accés a l'editor és donar les claus.

## Errors típics

| Símptoma | Causa |
| --- | --- |
| 401 del programa de tiquets | S'ha colat un espai o un salt de línia en enganxar |
| 403 amb «no pot fer això» | És un testimoni bo, però no el d'aquesta feina |
| 403 al teu webhook amb la clau bona | El *Name* de la credencial ha de ser `X-Clau`, sense dos punts |

??? tip "Pista"
    Qui truca pot enviar un títol de deu pàgines o cap. `String($json.body.titol ?? 'Sense títol').slice(0, 80)` ho resol en una línia.

??? success "Solució"
    `./importa.sh credencials` i després `./importa.sh l07`

## Comprova que ho tens

??? question "Dos fluxos fan servir la mateixa clau de tiquets. Quin problema hi ha?"
    Que si has de revocar-la per un, trenques l'altre. I que als registres no saps quin dels dos ha fet cada cosa. Una clau per ús.

??? question "Per què `X-Clau` no és prou bona si algú pot mirar el trànsit?"
    Perquè viatja sencera a cada petició. Qui la vegi una vegada la pot fer servir per sempre. La [L8](l08-signatures.md) ho arregla.
