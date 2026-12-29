# A · Full de referència

## Ordres

Totes des de `exemples/`.

| Vull | Ordre |
| --- | --- |
| Engegar i aturar | `docker compose up -d` · `docker compose stop` |
| També el proxy | `docker compose --profile proxy up -d` |
| Comprovar una lliçó | `python3 comprova.py l05` |
| Veure on vaig | `python3 comprova.py progres` |
| Carregar una solució | `./importa.sh l05` |
| Revisar un flux exportat | `python3 revisa.py flux.json` |
| Còpia i restauració de prova | `./copia.sh` · `./restaura.sh` |
| Què diu n8n | `docker compose logs --tail 30 n8n` |

## Adreces

| Què | Des del navegador | Des d'un flux |
| --- | --- | --- |
| n8n | `http://localhost:5678` | — |
| Serveis simulats | `http://localhost:8088` | `http://serveis:8080` |
| Proxy | `https://localhost:8443` | — |

## Expressions

| Vull | Escric |
| --- | --- |
| Un camp del pas anterior | `{{ $json.nom }}` |
| El cos del webhook | `{{ $json.body.correu }}` |
| Una capçalera, sempre en minúscules | `{{ $json.headers['x-clau'] }}` |
| Un valor si falta | `{{ $json.body.text ?? '' }}` |
| Dades d'un pas anterior qualsevol | `{{ $('Nom del pas').item.json.camp }}` |
| Un JSON ben fet | `{{ JSON.stringify({ text: $json.text }) }}` |
| Retallar | `{{ String($json.text).slice(0, 200) }}` |
| Ara | `{{ $now.toISO() }}` |

## Nodes del curs

| Node | Per a què | Lliçó |
| --- | --- | --- |
| *Schedule Trigger* | Cada cert temps | L3 |
| *Webhook* i *Respond to Webhook* | Que et truquin, i respondre | L5 |
| *HTTP Request* | Trucar a un altre programa | L3 |
| *Split Out* i *Aggregate* | Obrir i ajuntar llistes | L4 |
| *Filter* i *If* | Deixar passar, o dividir el camí | L4, L5 |
| *Edit Fields (Set)* | Triar camps | L4, L10 |
| *Error Trigger* | Quan un altre flux falla | L6 |
| *Crypto* | Signatures | L8 |
| *Remove Duplicates* | No fer-ho dues vegades | L8 |
| *Wait* | Esperar una persona | Lab 2 |

## Abans de publicar un flux

- [ ] Cada webhook demana una clau o una signatura.
- [ ] Les dades que arriben es validen amb una llista del que s'accepta.
- [ ] Cap secret als passos: `revisa.py` ho confirma.
- [ ] Cada credencial té el permís mínim.
- [ ] Cap adreça es construeix amb dades de fora.
- [ ] Si falla, algú se n'assabenta.
- [ ] Executar-lo dues vegades no fa mal.
- [ ] Les execucions no guarden dades personals.
- [ ] La resposta diu el mínim.
- [ ] Una altra persona sap que existeix i què fa.
