# L1 · Zapier, Make i n8n

!!! abstract "En 1 minut"
    Fan el mateix de maneres semblants. La diferència important no és el dibuix: és **on viuen les teves claus i les teves dades**, i què passa el dia que deixes de pagar. Avui no cal crear cap compte.

## Una taula per triar

Dades consultades el 29 de desembre de 2026. Els preus i els límits canvien: torna-hi abans de decidir.

| | **Zapier** | **Make** | **n8n Community** |
| --- | --- | --- | --- |
| On s'executa | Als seus servidors | Als seus servidors | **On tu vulguis** |
| Qui guarda les claus | Ells | Ells | Tu |
| Pla gratuït | 100 tasques al mes | 1.000 crèdits al mes i 2 fluxos actius | Sense límit d'execucions |
| Llargada d'un flux, gratis | Un disparador i una acció | Diversos passos | Diversos passos |
| Webhooks, gratis | No | No comprovat | Sí |
| Qui l'actualitza | Ells | Ells | **Tu** |
| Qui respon si cau | Ells | Ells | **Tu** |

Les dues últimes files són el preu de les altres. «És gratis» vol dir que la feina la fas tu.

!!! note "La tercera via: n8n Cloud"
    n8n també es pot contractar al núvol. Llavors s'assembla als altres dos: ells l'actualitzen i ells guarden les claus.

## La pregunta de seguretat

Quan connectes el correu de l'empresa a un servei d'automatització, li dones una clau que **continua valent quan tu te'n vas a dormir**. Abans de fer-ho, pregunta:

1. **On** són els servidors? A la Unió Europea?
2. Hi ha un **contracte d'encarregat del tractament**? Sense això, no hi poden passar dades personals.
3. Quin **permís** li dono? Llegir el correu no és el mateix que enviar-ne.
4. Com es **revoca**? Prova-ho el primer dia, no el dia de l'incident.
5. Què es queda **guardat**? Tots tres guarden el que ha passat per cada execució.

## La llicència d'n8n

n8n no és programari lliure en el sentit habitual. La seva llicència, la [Sustainable Use License](https://docs.n8n.io/n8n-community-license/community-license), deixa veure el codi i fer-lo servir, amb límits.

| Pots | No pots |
| --- | --- |
| Aprendre'n i investigar-hi amb la teva instància | Oferir-lo a altres com si fos un servei teu |
| Automatitzar la feina de la teva organització | Vendre'n l'accés |
| Cobrar per ensenyar-ne o per muntar-lo | Treure'n els avisos de llicència |

Per això aquest curs demana **un n8n per persona**: aprendre pel teu compte és un dels usos que [les preguntes freqüents](https://docs.n8n.io/n8n-community-license/community-license/license-faq) permeten expressament. No diuen res d'una classe que en comparteix un tot el curs; si algun dia ho vols fer, escriu abans a `license@n8n.io`.

L'edició gratuïta tampoc no porta compartir fluxos o credencials, entrada única (SSO) ni control de versions amb Git. Per a una persona no fa falta; per a una empresa, sovint sí.

## Ara tu

Per a cada cas, tria una eina i escriu **una** raó:

1. Una floristeria de dues persones vol que cada comanda del web surti al calendari. Ningú no hi entén.
2. Un hospital vol avisar quan una anàlisi té un valor estrany.
3. Tu vols un avís quan el teu servidor de casa no respon.

??? success "Una resposta possible"
    1. **Zapier o Make.** Ningú no hi mantindrà un servidor, i un n8n sense actualitzar seria pitjor. Compte amb les dades dels clients: cal el contracte.
    2. **Cap servei al núvol sense més.** Són dades de salut. Instal·lat per ells, amb un equip que el mantingui, o el mateix programa de l'hospital.
    3. **n8n**, o encara millor, una eina de [monitoratge](https://diegogonzalez48.github.io/Monitoratge-Segur/). I no al mateix servidor que vigila.

## Comprova que ho tens

??? question "Què guanyes i què perds instal·lant-lo tu?"
    Guanyes el control de les claus, de les dades i del cost. Perds que algú altre l'actualitzi, en faci còpies i el tingui engegat.

??? question "«És de codi obert, així que puc muntar-ne un i llogar-lo als meus clients.» És cert?"
    No. La llicència d'n8n deixa veure el codi, però no oferir-lo com a servei a tercers.

??? question "Per què importa saber revocar una clau?"
    Perquè si el servei té una fuita, revocar és l'única cosa que atura el dany. I s'ha de fer de pressa.
