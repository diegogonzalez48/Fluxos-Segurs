# Laboratori 3 · El flux heretat

!!! abstract "En 1 minut"
    Algú que ja no hi és va deixar un flux que «funciona». Té **vuit errors de seguretat**. Troba'ls, aprofita'n tres i arregla'ls tots sense que deixi de fer la seva feina. Temps: 2 hores.

## La situació

El flux respon a una pregunta: **existeix el compte tal?** El fa servir una pantalla de la recepció. Carrega'l:

```bash
./importa.sh lab3-heretat
```

```bash
curl -s http://localhost:5678/webhook/lab3-consulta -H 'Content-Type: application/json' -d '{"que":"usuaris"}'
```

Torna tots els comptes, i la pantalla ja s'ho filtra. «Funciona.»

## Fase 1 · Mirar (30 min)

Obre'l a l'editor i mira **cada pas i la configuració**. Omple la taula abans d'executar cap eina:

| # | On | Què hi ha malament | Què podria fer un atacant |
| --- | --- | --- | --- |
| 1 | | | |
| … | | | |

Quan no en trobis més, compara-ho amb el revisor. Descarrega'l des del menú i:

```bash
python3 revisa.py ~/Baixades/*HERETAT*.json
```

Dona sis avisos, que corresponen a **cinc** dels vuit errors. **Els altres tres no els veu**: els has de trobar tu.

## Fase 2 · Demostrar (30 min)

Un error que no pots ensenyar és una opinió. Des del terminal, sense clau i sense entrar a n8n, aconsegueix:

1. Llegir els missatges del **xat**, que no tenen res a veure amb els comptes.
2. Que el servidor t'expliqui com és **per dins**.
3. Trobar el testimoni d'administrador al fitxer exportat.

??? tip "Pista"
    El camp `que` diu on va la trucada. Què passa si hi poses un altre lloc? I un que no existeix?

??? success "Com es fa"
    `{"que":"xat"}` dona el xat. `{"que":"no-existeix"}` fa fallar el pas, i com que el flux amaga l'error i ho respon tot, torna l'error sencer. A les proves deia, entre altres coses:

    ```text
    "message": "404 - …", "name": "AxiosError",
    "stack": "… at settle (/opt/n8n/node_modules/@n8n/backend-network/node_modules/axios/dist/node/axios.cjs:2530:12) …"
    ```

    Camins, biblioteques i versions: tot el que cal per buscar una fallada coneguda. I amb un «ok: true» al davant. (Els camins canvien segons la instal·lació.)

## Fase 3 · Arreglar (60 min)

La pantalla de recepció s'adaptarà. El contracte nou de `lab3-consulta`:

| Petició, amb `X-Clau` | Resposta |
| --- | --- |
| `{"compte": "marta"}` | `{"existeix": true}` o `{"existeix": false}`, i prou |
| Un compte mal escrit | 400 |

I a la bústia hi continua arribant «Consulta feta», sense dades de ningú.

```bash
python3 comprova.py lab3
```

El comprovador mira el flux i, a més, l'ataca.

??? success "Els vuit errors"
    | # | Error | Arreglat |
    | --- | --- | --- |
    | 1 | Webhook sense autenticació | *Header Auth* |
    | 2 | El testimoni, escrit al pas | Una credencial, **i canviar el testimoni**: ja s'ha exportat |
    | 3 | És el d'administrador | El d'usuaris |
    | 4 | L'adreça ve de qui truca | Adreça fixa, i el compte es valida |
    | 5 | Respon tot el que troba, errors inclosos | Només sí o no |
    | 6 | Amaga els errors amb *Continue* | *Stop Workflow* i un *Error Workflow* |
    | 7 | L'avís porta la petició sencera, capçaleres incloses | «Consulta feta» |
    | 8 | Desa totes les execucions | *Do not save* |

    El 3, el 5 i el 7 són els que el revisor no veu: cal saber **què volia fer** el flux.

??? success "Solució"
    `./importa.sh l06-errors lab3`

## L'informe

Mitja pàgina per a algú de direcció: què podia passar, què has canviat, i **quina clau s'ha de renovar avui**.

| Criteri | Pes |
| --- | --- |
| Errors trobats a mà, abans del revisor | 30 % |
| Tres demostracions, amb l'ordre i la resposta | 25 % |
| El comprovador en verd | 25 % |
| Informe que s'entén sense saber què és un webhook | 20 % |
