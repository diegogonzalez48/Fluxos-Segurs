# L8 · Missatges signats i una sola porta

!!! abstract "En 1 minut"
    Amb una clau a la capçalera saps que qui truca **la té**. Amb una **signatura** saps a més que el missatge **no s'ha tocat**, que és **recent** i que **no te l'han repetit**. I la clau no viatja mai. Després, un proxy ensenyarà a fora només el webhook.

## Signar, amb un exemple

Tu i jo coneixem un secret. Et passo una nota i, a sota, un número que surt de barrejar **la nota i el secret**. Tu fas la mateixa barreja. Si et surt el mateix número, la nota és meva i ningú l'ha canviada. Qui la intercepta veu la nota i el número, però no pot fer-ne una altra.

Aquesta barreja es diu **HMAC**. És el que fan servir GitHub o Stripe per trucar als teus webhooks.

| Atac | Què l'atura |
| --- | --- |
| Algú sense la clau hi truca | La signatura no coincideix |
| Canvien el missatge pel camí | La signatura ja no coincideix |
| Guarden un missatge bo i l'envien demà | El missatge porta la **data**, i també va signada |
| El repeteixen al cap d'un segon | El missatge porta un **identificador**, i te'n recordes |

Moltes guies es queden a la primera fila.

## L'encàrrec

Webhook `POST l08-missatge`. Arriba això, amb la capçalera `X-Signatura`:

```json
{ "id": "6f1c…", "quan": 1798502400, "text": "missatge bo" }
```

`quan` són segons des de 1970. La signatura és l'HMAC-SHA256 del cos, en hexadecimal, amb la clau de `secrets/clau_hmac`.

| Situació | Resposta |
| --- | --- |
| Signatura bona, menys de 5 minuts, `id` nou | 200, i cap a la bústia |
| `id` repetit | 409 |
| Qualsevol altra cosa | 401, sense explicar per què |

## Pas a pas

**1. Webhook.** A *Options*, activa **Raw Body**. La signatura es fa sobre els bytes exactes que han arribat. Si signes el JSON que n8n ha llegit i tornat a escriure, un espai de diferència ho trenca.

**2. Crypto.** *Action* `Hmac`, *Binary File* activat, *Binary Property Name* `data`, *Type* `SHA256`, *Property Name* `calculada`, *Encoding* `HEX`. La credencial és nova, de tipus *Crypto*: enganxa-hi `secrets/clau_hmac` a *Hmac Secret*.

**3. If.** Dues condicions amb *AND*, totes dues *is true*:

```text
{{ $json.calculada === $json.headers['x-signatura'] }}
{{ Math.abs(Date.now() / 1000 - Number($json.body.quan)) <= 300 }}
```

**4. Remove Duplicates.** *Operation* `Remove Items Processed in Previous Executions`, i *Value to Dedupe On* `{{ $json.body.id }}`. A *Settings*, activa **Always Output Data**: si és repetit, no passa res i el flux es quedaria sense respondre.

**5. Un altre If**, per saber si n'ha quedat alguna cosa: `{{ $json.body?.id ?? '' }}` *is not empty*. Si sí, bústia i 200. Si no, 409.

!!! warning "Primer la signatura, després la memòria"
    Si guardes l'`id` abans de mirar la signatura, qualsevol pot «gastar» identificadors i fer que els missatges bons semblin repetits.

## El proxy

Fins ara tot era a `localhost`. Per rebre missatges de fora hauries d'obrir una porta, i **mai** ha de ser la de l'editor.

```bash
docker compose --profile proxy up -d
```

`proxy/nginx.conf` fa quatre coses:

| Línia | Per a què |
| --- | --- |
| `location /webhook/` | Passen els webhooks publicats |
| `location / { return 404; }` | L'editor, l'API i els webhooks de prova, no |
| `limit_req` | Cinc trucades per segon, amb una mica de marge |
| `client_max_body_size 64k` | Un missatge gegant no arriba ni a n8n |

Comprova-ho amb `curl -k https://localhost:8443/`: ha de dir 404.

```bash
python3 comprova.py l08
```

??? info "Per anar més enllà: el que falta per a producció"
    - El certificat del laboratori se l'ha signat ell mateix. A internet, un de [Let's Encrypt](https://letsencrypt.org/).
    - Comparar amb `===` pot trigar una mica diferent segons quants caràcters coincideixen. Per la xarxa és molt difícil d'aprofitar, però una biblioteca de signatures compara sempre en el mateix temps. El node *Crypto* no ho ofereix.
    - n8n recorda un nombre limitat d'identificadors (*History Size*). Amb la finestra de 5 minuts n'hi ha de sobres.
    - `WEBHOOK_URL` ha de ser l'adreça pública, o els enllaços que genera n8n apuntaran a `localhost`.

## Errors típics

| Símptoma | Causa |
| --- | --- |
| Cap signatura coincideix | Falta *Raw Body*, o el *Crypto* no està en *Binary File* |
| Un missatge repetit dona 500 o no respon | Falta *Always Output Data* |
| El proxy dona 502 | n8n encara s'està engegant |

??? success "Solució"
    `./importa.sh l08`

## Comprova que ho tens

??? question "Tens la signatura i no la data. Quin atac entra?"
    El de repetició: qui hagi vist un missatge bo el pot tornar a enviar demà, i la signatura continua sent correcta.

??? question "Per què responem 401 sense dir si ha fallat la signatura o la data?"
    Perquè la diferència només li serveix a qui prova. A tu ja t'ho diu l'execució.

??? question "El proxy fa innecessària la signatura?"
    No. El proxy atura el soroll i amaga l'editor, però un missatge petit, lent i fals li sembla tan bo com qualsevol altre. Ho veuràs amb números al [laboratori 4](labs/lab4-porpra.md).
