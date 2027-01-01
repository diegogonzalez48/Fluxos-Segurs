# L0 · Què és un flux, i quan no en cal cap

!!! abstract "En 1 minut"
    Un flux és **un disparador i uns quants passos**. El disparador diu quan; els passos, què. Serveix per unir programes que no es parlen. No serveix per a tot, i avui aprendràs a dir que no.

## Un exemple de cada dia

A l'institut, quan algú s'apunta a un curs, la Marta rep un correu, copia el nom en un full de càlcul, crea el compte i avisa el tutor. Cada vegada. Els dilluns en fa trenta.

El mateix, dit com un flux:

```text
QUAN arriba una inscripció          ← disparador
  1. apunta-la al full              ← pas
  2. crea el compte                 ← pas
  3. avisa el tutor                 ← pas
```

La Marta no desapareix: ara mira els casos estranys, que és el que un flux no sap fer.

## Les quatre peces

[![Un disparador, tres passos i una credencial per a cada programa](assets/images/que-es-un-flux.svg){ width="800" loading=lazy }](assets/images/que-es-un-flux.svg)

| Peça | Què és | Exemple |
| --- | --- | --- |
| **Disparador** (*trigger*) | El que l'engega | Cada dia a les 8, o quan algú hi truca |
| **Pas** (*node*) | Una acció | Llegir, filtrar, enviar |
| **Dades** | El que passa d'un pas al següent | El nom i el correu de qui s'apunta |
| **Credencial** | La clau per entrar a un altre programa | El testimoni del programa de tiquets |

La quarta és la que fa d'això un tema de seguretat. Per crear comptes, el flux ha de tenir permís per crear comptes. **Qui controla el flux té aquest permís.**

## Quan sí i quan no

| Situació | Millor |
| --- | --- |
| Unir tres programes amb API i poca lògica | **Un flux** |
| Una feina dins d'un sol servidor, com rotar registres | Un guió amb un temporitzador: [Bash segur](https://diegogonzalez48.github.io/Bash-Segur/) |
| Configurar vint servidors iguals | [Ansible](https://diegogonzalez48.github.io/Ansible-Segur/) |
| Molta lògica, moltes excepcions | Un programa de debò, amb proves |
| Una cosa que passa un cop l'any | A mà, amb una llista |
| Un procés que ningú sap explicar | **Res**, encara. Primer, escriure'l |

!!! warning "Automatitzar un desastre"
    Un procés mal fet, automatitzat, és el mateix procés mal fet, però més de pressa i sense ningú mirant.

## Els comptes, abans de començar

Si una feina són 4 minuts i es fa 10 vegades per setmana, en 40 setmanes són unes **27 hores**. Si el flux costa 6 hores de fer i 5 de mantenir, val la pena. Si es fa un cop al mes, no arriba ni a una hora l'any, i no.

No oblidis el manteniment: els programes canvien, les claus caduquen i algú ho ha de saber arreglar.

## Ara tu

Tria una feina repetitiva que facis o que hagis vist fer, i omple això a la llibreta:

| Pregunta | Resposta |
| --- | --- |
| Què l'engega? | |
| Quins passos té? | |
| Quines claus necessita? | |
| Què passa si s'executa dues vegades? | |
| Què passa si falla a mitges? | |
| Quant temps estalvia l'any? | |

Les dues preguntes del mig són les que ningú es fa. Hi tornarem a la [L6](l06-errors.md) i al [laboratori 1](labs/lab1-alerta.md).

## Comprova que ho tens

??? question "Un company vol un flux que cada nit esborri els fitxers temporals d'un servidor. Què li dius?"
    Que n'hi ha prou amb un guió i un temporitzador al mateix servidor. Un flux hauria d'entrar-hi des de fora, amb una clau que pot esborrar fitxers: més peces i més risc per no guanyar res.

??? question "Per què un flux és un objectiu interessant per a un atacant?"
    Perquè guarda en un sol lloc les claus de molts programes. Entrar-hi és entrar a tots.

??? question "Què vol dir que un procés no estigui a punt per automatitzar?"
    Que ningú no pot dir els passos i les excepcions sense dubtar. Si dues persones l'expliquen diferent, falta escriure'l.
