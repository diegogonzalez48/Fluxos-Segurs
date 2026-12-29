# Fluxos segurs

Automatitzar amb **n8n** sense regalar les claus. Curs d'**autoaprenentatge**: cadascú amb el seu n8n, al seu ritme. CFGS ASIX, perfil professional en ciberseguretat. Curs 2026-27.

!!! abstract "En 1 minut"
    Un flux uneix programes: «quan arribi una alerta, obre un tiquet i avisa l'equip». Es fa arrossegant caixes, i per això és fàcil oblidar que **cada caixa porta una clau**. Aquí en construiràs tretze, els atacaràs i els arreglaràs. Un guió et corregeix cada lliçó: no cal que ningú t'esperi.

## La sorpresa del curs

Al [laboratori 4](labs/lab4-porpra.md) llances vuit atacs contra un webhook obert, acabat de fer. Això és el que va passar a les proves:

| | Atacs que entren |
| --- | --- |
| El webhook tal com ve | **8 de 8** |
| El mateix, darrere d'un proxy | **5 de 8** |
| Amb signatura, data i proxy | **0 de 8** |

El proxy atura el soroll, però no sap qui truca. Això ho has de posar tu dins del flux.

## Ruta d'aprenentatge

| Bloc | Lliçó | Aprendràs a… | Temps |
| --- | --- | --- | --- |
| 1 · Començar | [L0 · Què és un flux](l00-que-es.md) | Dir quan val la pena, i quan és millor un guió | 45 min |
| | [L1 · Zapier, Make i n8n](l01-comparar.md) | Triar sabent on van a parar les dades | 45 min |
| | [L2 · El teu n8n](l02-installa.md) | Engegar-lo a casa teva, tancat a fora | 60 min |
| | [L3 · El primer flux](l03-primer.md) | Llegir una dada i enviar-la, cada minut | 60 min |
| 2 · Construir | [L4 · JSON](l04-json.md) | Triar, filtrar i ajuntar dades | 75 min |
| | [L5 · Webhooks](l05-webhooks.md) | Que un altre programa engegui el teu flux | 60 min |
| | [L6 · Quan falla](l06-errors.md) | Tornar-ho a provar i avisar | 60 min |
| 3 · Assegurar | [L7 · Credencials](l07-credencials.md) | Donar a cada pas la clau justa | 75 min |
| | [L8 · Missatges signats](l08-signatures.md) | Saber qui truca, i ensenyar només una porta | 90 min |
| | [L9 · Actualitzar i copiar](l09-copies.md) | Perdre-ho tot i recuperar-ho | 60 min |
| | [L10 · Dades personals](l10-dades.md) | Que n8n no es quedi el que no toca | 60 min |
| | [L11 · IA dins d'un flux](l11-ia.md) | Fer servir un model sense creure-te'l | 60 min |
| 4 · Laboratoris | [Lab 1 · D'alerta a tiquet](labs/lab1-alerta.md) | Un tiquet per avaria, i no tres | 2 h |
| | [Lab 2 · Alta amb aprovació](labs/lab2-alta.md) | Que una persona digui que sí | 2 h |
| | [Lab 3 · El flux heretat](labs/lab3-heretat.md) | Trobar vuit errors en un flux d'un altre | 2 h |
| | [Lab 4 · Porpra](labs/lab4-porpra.md) | Atacar, protegir i tornar a atacar | 2 h |

Unes **20 hores**. Ruta curta, de 8 i mitja: L0, L2, L3, L5, L7, L8 i el laboratori 4.

## Què necessites

| | |
| --- | --- |
| Un ordinador teu, o una màquina virtual | Ubuntu 26.04 amb [Docker CE](https://diegogonzalez48.github.io/Docker-CE-Segur/), Python 3 i 4 GB de memòria |
| Disc | Uns 5 GB lliures |
| Comptes a internet | **Cap.** Els altres programes són simulats i van a dins |
| Saber abans | Copiar ordres en un terminal. Res de programació |

A les proves, n8n ocupava uns 700 MB de memòria acabat d'engegar.

!!! tip "Comença per aquí"
    Llegeix [Com estudiar amb aquest curs](com-estudiar.md): són cinc minuts i t'estalviaran encallar-te.

## Versió de referència (desembre de 2026)

| Component | Versió |
| --- | --- |
| **n8n** (edició Community) | 3.7.5 |
| Python (serveis simulats) | 3.14 |
| Nginx (proxy) | 1.30 |

!!! warning "Per què aquesta versió i no una d'anterior"
    La 3.7.5 corregeix les fallades publicades el [23 de desembre de 2026](https://community.n8n.io/t/security-update-23-december-2026/339735). n8n publica correccions sovint: mira-ho a la [L9](l09-copies.md) abans de començar. Des de la 3, n8n només es distribueix com a contenidor.

!!! danger "Ús sota la teva responsabilitat"
    Els atacs d'aquest curs només van contra el teu propi laboratori. Fer-ho contra un sistema d'un altre sense permís és delicte.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). n8n, Zapier i Make són marques dels seus propietaris; aquest curs no hi té cap relació. n8n té [la seva pròpia llicència](l01-comparar.md#la-llicencia-dn8n).
