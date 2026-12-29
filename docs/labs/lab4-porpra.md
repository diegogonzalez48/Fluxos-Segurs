# Laboratori 4 · Porpra

!!! abstract "En 1 minut"
    Primer ataques el teu webhook, després el protegeixes i després el tornes a atacar amb **exactament els mateixos atacs**. Vermell, blau, vermell: porpra. Temps: 2 hores.

!!! danger "Només contra el teu"
    `atac.py` va contra `localhost` i no accepta cap altra adreça per paràmetre. Fer-ho contra un servei d'un altre sense permís escrit és delicte.

## Ronda 1 · Vermell (20 min)

```bash
docker compose --profile proxy up -d
./importa.sh lab4-obert
```

Llegeix `atac.py`: és curt i es llegeix bé. Abans d'executar-lo, escriu **què creus** que passarà amb cada atac.

Primer, directe a n8n, com si haguessis obert el port:

```bash
PROXY=http://localhost:5678 python3 atac.py
```

```text
ENTRA   200  Missatge bo, ben signat
ENTRA   200  1. El mateix, repetit
ENTRA   200  2. Sense signatura
ENTRA   200  3. Signat amb una altra clau
ENTRA   200  4. Text canviat pel camí
ENTRA   200  5. Signat fa una hora
ENTRA   200  6. Missatge de 200 kB
ENTRA   400  7. Obrir l'editor des de fora
ENTRA   200  8. Quaranta trucades de cop
```

El 7 dona 400 i compta com a entrada: ha contestat **n8n**, i això vol dir que des de fora s'hi arriba.

Espera deu segons, i ara pel proxy:

```bash
python3 atac.py
```

```text
ATURAT  413  6. Missatge de 200 kB
ATURAT  404  7. Obrir l'editor des de fora
ATURAT  429  8. Quaranta trucades de cop
```

Els tres últims s'aturen. **Els cinc primers continuen entrant.**

## Ronda 2 · Blau (70 min)

Fes el teu flux protegit a `POST lab4-porpra`, amb el que vas aprendre a la [L8](../l08-signatures.md). Les regles són les mateixes: capçalera `X-Signatura`, cinc minuts i cap repetició.

Intenta fer-lo **sense mirar la L8**. Retira abans el *Webhook obert*: fan servir el mateix camí.

A mesura que avancis, torna a llançar els atacs. És bo veure'ls caure d'un en un:

| Quan has posat… | Cauen |
| --- | --- |
| La signatura | 2, 3 i 4 |
| La data | 5 |
| La memòria d'identificadors | 1 |

## Ronda 3 · Vermell una altra vegada (30 min)

```bash
python3 comprova.py lab4
sleep 10
python3 atac.py
```

L'única línia que ha de dir `ENTRA` és la primera. Si has aturat també el missatge bo, no has protegit el webhook: l'has trencat.

??? success "Solució"
    `./importa.sh credencials` i `./importa.sh lab4`

## Què veu qui vigila

Mira els registres del proxy mentre ataques:

```bash
docker compose logs -f proxy
```

Contesta a la llibreta:

1. Quina línia et faria sospitar primer?
2. Quin atac **no** es distingeix d'una trucada normal mirant només el proxy?
3. Quin avís posaries, i a partir de quants?

??? question "Una resposta possible"
    1. Els 429 seguits i els 404 a `/rest/login`: ningú de bona fe hi va.
    2. Un de sol dels que donen 401. I amb el webhook obert, **cap** dels cinc primers: tots eren un 200.
    3. Més de deu 401 en cinc minuts des de la mateixa adreça. Un de sol pot ser un rellotge mal posat.

## Amplia-ho

Escriu el teu novè atac i afegeix-lo a `atac.py`. Unes idees: un `quan` que no és un número, un `id` buit, una signatura en majúscules. Què hauria de passar en cada cas?
