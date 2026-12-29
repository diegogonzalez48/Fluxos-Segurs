# B · Resolució de problemes

## Per ordre

1. `docker compose ps`: algun contenidor es reinicia?
2. `docker compose logs --tail 30 n8n`: què diu l'última línia?
3. *Executions*, a l'editor: s'ha executat? A quin pas s'atura?
4. Clica el pas i mira **què hi entra**. L'error sol ser al pas d'abans.

## Del laboratori

| Símptoma | Causa | Solució |
| --- | --- | --- |
| `Cannot open … secrets` en engegar | No has fet `./prepara.sh` | Fes-lo i torna-hi |
| `port is already allocated` | El 5678, el 8088 o el 8443 són ocupats | `ss -ltnp` i atura l'altre programa |
| `Mismatching encryption keys` | La clau no és la del volum | Recupera `secrets/clau_n8n` del teu gestor |
| n8n s'atura sol | Es queda sense memòria: el límit és d'1,5 GB | Puja `mem_limit` |
| Has oblidat la contrasenya d'n8n | — | `docker compose exec n8n n8n user-management:reset` i torna a crear el compte. No s'ha provat aquí |
| El registre parla de Python i del *task runner* | La imatge no porta Python per al node *Code* | Ignora-ho: el curs no el fa servir |

## Dels fluxos

| Símptoma | Mira |
| --- | --- |
| 404 al webhook | Publicat? Camí igual? Mètode `POST`? |
| *There is a conflict with one of the webhooks* | Un altre flux publicat té el mateix camí. Retira'l |
| `ECONNREFUSED` | Has posat `localhost` dins del flux. És `serveis:8080` |
| Una petició blocada per SSRF | L'equip no és a `N8N_SSRF_ALLOWED_HOSTNAMES` |
| El pas s'executa més cops del compte | Hi entren diversos elements ([L4](../l04-json.md)) |
| Va quan proves, no quan publiques | Has canviat el flux i no l'has tornat a publicar |
| *Webhook* respon 500 i cap pas falla | Un camí no arriba a cap *Respond to Webhook* |

## Tornar a començar

```bash
docker compose --profile proxy down -v
rm -rf secrets copies progres.json
./prepara.sh && docker compose up -d
```

Esborra **també** els teus fluxos, les còpies i les claus. Si vols conservar res, copia-ho abans.
