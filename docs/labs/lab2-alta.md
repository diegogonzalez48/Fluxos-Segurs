# Laboratori 2 · Alta amb aprovació

!!! abstract "En 1 minut"
    Arriba una petició per crear un compte. El flux la revisa, **s'atura** i pregunta a una persona. Si diu que sí, el crea. Si diu que no, o no diu res en 24 hores, no. Temps: 2 hores.

## La situació

Crear comptes és de les coses més pesades i de les més delicades. Un flux que ho fa sol és una màquina de donar accés: qui aconsegueixi trucar-hi es fa un compte. Per això hi posem una persona al mig.

A `POST lab2-alta`, amb la capçalera `X-Clau`:

```json
{ "compte": "marta", "grup": "alumnat" }
```

## Què ha de fer

1. `compte`: només minúscules sense accents, de 2 a 20. `grup`: `alumnat` o `professorat`. Si no, **400**.
2. Respondre **202** de seguida: rebut, però encara no fet.
3. Enviar al xat un missatge amb el text i un camp `respon_a` amb l'adreça per contestar.
4. Esperar, com a molt 24 hores.
5. Si la resposta és `aprova`, crear el compte amb `POST /usuaris` i el testimoni d'usuaris. Si no, dir al xat que no s'ha aprovat.

```bash
python3 comprova.py lab2
```

## El node que espera

**Wait**, amb *Resume* `On Webhook Call`, atura l'execució i la desa. L'adreça per continuar és a `$execution.resumeUrl`, i **ja existeix abans** d'arribar al *Wait*: per això la pots enviar en el pas anterior.

Aquesta adreça porta un testimoni propi, únic per a cada petició. El comprovador en canvia uns caràcters i mira que no serveixi.

Quan la petició sigui al xat, obre <http://localhost:8088>: hi trobaràs els botons **Aprova** i **Rebutja**.

## Tres decisions de seguretat

**`POST` i no `GET`.** Molts xats i filtres de correu **obren els enllaços sols** per fer-ne la vista prèvia. Si obrir l'enllaç vol dir aprovar, s'aprova sense que ningú el toqui. Al *Wait*, posa *HTTP Method* `POST`.

**El silenci és un no.** Activa *Limit Wait Time*. Si no contesta ningú, el flux continua **sense** resposta, i ha d'anar pel camí del «no».

**La llista del grup és teva.** Si acceptes el grup que t'arribi, algú demanarà `administradors`, i un dilluns amb pressa algú clicarà «Aprova».

??? tip "Pista 1: després del *Wait* he perdut el nom"
    Després d'esperar, `$json` és la **resposta** de qui aprova. Les dades del principi continuen al primer pas, i s'hi arriba pel nom: `$('Demanen una alta').item.json.body.compte`

??? tip "Pista 2: les condicions"
    Per al compte, *matches regex* `^[a-z]{2,20}$`. Per al grup: `{{ ['alumnat', 'professorat'].includes($json.body.grup) }}` *is true*.

??? tip "Pista 3: el camí del silenci"
    Si s'acaba el temps, no hi ha `body`. Amb `{{ $json.body?.decisio ?? '' }}` *is equal to* `aprova`, el buit és un no.

??? success "Solució"
    `./importa.sh lab2`

## Què no resol

Pensa-hi abans d'obrir la resposta: **qui** ha aprovat?

??? question "Resposta"
    No se sap. Qui té l'enllaç aprova, i al xat el veu tothom. Per a un cas real, l'aprovació hauria de passar per un lloc on la persona s'identifiqui, i quedar apuntat qui, quan i què. n8n hi pot ajudar, però no és una eina de control d'accés: mira [Identitat segura](https://diegogonzalez48.github.io/Identitat-Segura/).

!!! warning "L'espera de 24 hores"
    El comprovador prova el sí, el no i l'enllaç manipulat. **No s'espera 24 hores**: per provar el silenci, posa el límit a 1 minut i torna-l'hi després.
