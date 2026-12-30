# Werkgeversgegevens bij Mtech+

Hoe kan Mtech+ elk jaar de gegevens van werkgevers actualiseren en daarbij de juiste werkplaats terugvinden? We ontwikkelden een werkwijze waarmee medewerkers de bronnen kunnen vergelijken, ontbrekende informatie kunnen aanvullen en twijfelgevallen kunnen opvolgen.

## De opdracht afbakenen

We vertrokken van de CRM-export en zeven regionale NOM-lijsten. In het CRM lag de focus op vijftien groen gemarkeerde velden, waaronder de bedrijfsnaam, het adres, de activiteit, de werknemersaantallen en de fondsen. Voor de NOM-lijsten onderzochten we vooral of de vestigingsnummers en adressen bij de juiste werkgever hoorden.

We brachten eerst in kaart welke informatie elke bron kon leveren.

| Bron | Waarvoor gebruikten we die? |
| --- | --- |
| CRM van Mtech+ | De bestaande werkgeversgegevens en de status van elk dossier bekijken. |
| Regionale NOM-lijsten | De vermeldingen voor arbeiders en bedienden per regio vergelijken. |
| Kruispuntbank van Ondernemingen (KBO) | Ondernemingsnummers, vestigingen en officiële adressen controleren. |
| bpost en Statbel | Postcodes aan gemeenten koppelen en de officiële gemeentecode (NIS-code) opzoeken. |

## Wat ons opviel in de eerste analyse

We telden 9.454 CRM-rijen en 7.101 NOM-rijen. Aanvankelijk zochten we vooral naar lege velden en afwijkende schrijfwijzen. Zo ontbrak in het CRM bij 2.871 rijen het straatadres. Bij 1.897 rijen stonden de postcode en de gemeente samen in één veld.

Tijdens de vergelijking viel ons op dat 2.435 ondernemingen meer dan één keer in het CRM voorkwamen. Daar konden goede redenen voor zijn. Een werkgever kan bijvoorbeeld verschillende werkplaatsen hebben of nog een ouder, inactief dossier in het CRM hebben staan.

> Bij een terugkerend ondernemingsnummer vroegen we ons voortaan af of het om een dubbel dossier ging of om twee verschillende werkplaatsen.

---

# Van onderneming naar werkplaats

Een onderneming kan haar maatschappelijke zetel in de ene gemeente hebben en haar werknemers in een andere gemeente tewerkstellen. Voor Mtech+ maakt dat verschil uit. We moesten dus kunnen achterhalen op welke vestiging de gegevens betrekking hadden.

## De bestanden aan elkaar koppelen

We gebruikten het ondernemingsnummer om in de verschillende bestanden naar dezelfde werkgever te zoeken. Binnen het CRM volgden we elke rij afzonderlijk via `accountid`. Zo konden we ook na de verwerking terugvinden uit welk dossier een waarde kwam.

In de NOM-lijsten konden we het vestigingsnummer vergelijken met de KBO. In de CRM-export ontbrak zo’n apart nummer. Daar vergeleken we de bedrijfsnaam en het bestaande adres met de mogelijke werkplaatsen. Bij verschillende kandidaten hielden we de opties beschikbaar voor controle.

Ook de periode bleek belangrijk. De NOM-lijsten gingen over het derde kwartaal van 2025, terwijl de KBO-export van 4 december 2026 dateerde. Als een onderneming alleen in de oudere lijst voorkwam, hielden we het dossier apart om de historiek te kunnen onderzoeken.

## Van adres naar gemeente

We brachten adressen eerst in een vergelijkbare vorm. We hielden onder meer rekening met hoofdletters, accenten en de schrijfwijze van busnummers. Daarna gebruikten we de postcodelijst van bpost en de REFNIS-tabel van Statbel om de gemeente te bepalen.

Bij 47 NOM-rijen konden we via de postcode een gemeentecode vinden terwijl een bruikbaar straatadres ontbrak. Dat voorbeeld leerde ons dat een geldige code op zichzelf nog onvoldoende zegt over de werkplaats. Daarom vermelden we ook hoe zeker de koppeling is.

## Een prototype dat we opnieuw kunnen gebruiken

We bouwden de verwerking op in Jupyter-notebooks. Met Python en pandas konden we de grote KBO-bestanden in delen inlezen en de bronnen vergelijken. Met openpyxl behielden we de Excel-opmaak en konden we in de werkbestanden aanduiden welke gegevens aandacht vroegen.

We splitsten de verwerking van CRM en NOM op. Zo konden we de controles per bron afzonderlijk testen. Daarna brachten we de resultaten samen voor de rapportering. De oorspronkelijke bestanden bleven bewaard, zodat we elke stap konden narekenen.

> Bij de ontwikkeling bleek vooral de herkomst van een waarde belangrijk. Een medewerker moet kunnen zien welke bron een adres voorstelt en waarom er nog twijfel bestaat.

---

# Resultaten en terugblik

Om te beoordelen of onze aanpak werkte, controleerden we de verwerkte bestanden opnieuw. We gingen na of elke bronrij terug te vinden was, welke gegevens waren aangevuld en waar Mtech+ nog informatie moet opvragen.

## Wat de verwerking opleverde

| Uitkomst | CRM-rijen | NOM-rijen |
| --- | ---: | ---: |
| In de oorspronkelijke bestanden | 9.454 | 7.101 |
| Apart voor controle van het ondernemingsnummer | 1.055 | 52 |
| Behouden in de hoofdbestanden | 8.399 | 7.049 |

In de NOM-lijsten werkten we 1.145 adressen bij. Voor 6.588 van de 7.049 behouden rijen konden we de werkplaats bevestigen. Bij 333 rijen waren er meerdere mogelijkheden en bij 128 bleef de werkplaats onzeker.

Voor 8.196 CRM-rijen vonden we een mogelijke NIS-code. We vulden alle 7.751 codes in waarvoor de gevonden adressen naar één gemeente wezen. Bij 4.392 daarvan bleef een waarschuwing over de koppeling met het dossier zichtbaar. Door elk veld apart te controleren, konden we ook adressen en fondsen aanvullen wanneer de aantallen onzeker waren. We vulden 8.337 lege cellen in en behielden de werknemersaantallen. Alle 129 tests slaagden.

## De overdracht aan Mtech+

We maakten een [HTML-poster](resultaten/rapport/datakwaliteit_rapport.html) die de situatie voor en na de verwerking toont. Voor wie een individueel dossier onderzoekt, bevatten de Excel-werkbestanden de bronwaarden, voorstellen en redenen voor controle. Het [datakwaliteitsregister](data_quality_register.md) beschrijft de terugkerende problemen en de bijbehorende acties.

In de [jaarlijkse handleiding](handleiding.md) legden we vast welke bestanden nodig zijn, in welke volgorde de notebooks worden uitgevoerd en hoe de resultaten gecontroleerd kunnen worden. Zo kan Mtech+ bij een volgende levering dezelfde stappen doorlopen en de resultaten over de jaren vergelijken.

## Wat we meenemen

We hebben geleerd hoeveel invloed de registratie aan de bron heeft op de rest van het werk. Als we opnieuw zouden beginnen, zouden we al bij de start met de CRM-beheerder bepalen wanneer een dossier voor een onderneming staat en wanneer voor één werkplaats. We zouden ook voorstellen om het vestigingsnummer en de periode van de werknemersaantallen meteen vast te leggen. Dat zou de jaarlijkse vergelijking eenvoudiger maken.
