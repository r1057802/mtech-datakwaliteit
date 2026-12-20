# Mtech+ | Datakwaliteitsregister CRM en NOM

**Uitvoering van 20 december 2026** met `mtech+_werkgevers_PC.xlsx`, WG_BALANS 2025-K3, KBO van 4 december 2026, bpost 2025 en REFNIS van 1 januari 2025.

De [jaarlijkse handleiding](KBO_adressen_handleiding.md) beschrijft hoe je de bestanden maakt. Dit register laat zien wat er met de gegevens is gebeurd en wat Mtech+ nog moet nakijken.

## Overzicht van de controle

| Waar staan de rijen? | CRM | NOM |
| --- | ---: | ---: |
| In de oorspronkelijke bestanden | 9.454 | 7.101 |
| Apart gezet voor controle van het KBO-nummer | 1.055 | 52 |
| Behouden in de ingevulde hoofdbestanden | 8.399 | 7.049 |
| Daarvan met minstens een NIS-code | 8.196 | 7.049 |
| Daarvan zonder NIS-code | 203 | 0 |

De aantallen zijn rijen, tenzij er uitdrukkelijk bedrijven of nummers staat. Een onderneming kan meerdere rijen hebben. Een rij kan ook meerdere problemen hebben. Tel de DQ-regels daarom niet bij elkaar op.

**Begin met deze controles**

1. Bekijk de 1.055 CRM-uitzonderingen en 52 NOM-uitzonderingen. Controleer eerst de 54 CRM-rijen die nog in de NOM-lijsten voorkomen. Afwezigheid in de gebruikte KBO-lijst bewijst geen stopzetting.
2. Zoek voor de 203 CRM-rijen zonder NIS-code het adres van de werkplaats op.
3. Bevestig de werkplaats bij meerdere adressen of een oude postcode. Bij NOM hebben 128 rijen een NIS-code op basis van een onbevestigde postcode.
4. Vergelijk bij NACE de voorgestelde code met de werkelijk ingevulde code. Leg twijfelgevallen voor aan de CRM-beheerder.

## De 15 groene CRM-velden

De tweede kolom telt uitsluitend lege cellen in de **9.454 bronrijen**. Een ingevulde cel kan ook fout zijn. De laatste kolom beschrijft de controle of wijziging in de uitvoer. De oorspronkelijke export blijft bewaard.

| Veld in de CRM-export | Leeg in bron | Wat is gecontroleerd of ingevuld? |
| --- | ---: | --- |
| `accountid` | 0 | Identificeert de CRM-rij. Geen dubbele ID in de koppeltabel. Blijft behouden. |
| `name` | 0 | Vergelijking met de KBO-naam en andere benamingen. 528 namen vervangen. |
| `statecodename` | 0 | Signalen uit KBO en NOM in `status_check`. De CRM-status blijft behouden. |
| `mt_organizationno` | 3 | Vorm, controlecijfer en aanwezigheid in de KBO. Bij een probleem gaat de rij apart. |
| `address1_line1` | 2.871 | Adres vergeleken met NOM en KBO. 2.330 aangevuld en 4.253 vervangen. |
| `address1_postalcode` | 2.877 | Postcode van de vestiging. 2.335 aangevuld en 2.154 vervangen. |
| `address1_city` | 2.878 | Gemeente van de vestiging. 2.336 aangevuld en 5.033 vervangen. |
| `mt_niscodeid` | 9.454 | De interne CRM-ID blijft leeg. De zichtbare code staat bij 8.196 rijen in `mt_niscodeidname`. |
| `mt_rszno` | 230 | Vergelijking met NOM en controle van de vorm. 32 aangevuld en 276 vervangen, inclusief wijzigingen in opmaak. |
| `mt_nacecodeidname` | 1.413 | Voorstel uit NOM of KBO. 617 aangevuld en 1.642 vervangen. Zie DQ-21 en DQ-22. |
| `mt_numberworkers` | 3.151 | Arbeiders volgens de gekoppelde NOM-vermelding. 1.194 aangevuld en 102 vervangen. |
| `mt_numberclerks` | 3.251 | Bedienden volgens de gekoppelde NOM-vermelding. 1.119 aangevuld en 145 vervangen. |
| `mt_numberemployees` | 2.310 | Totaal volgens de gekoppelde NOM-vermelding. 1.051 aangevuld en 763 vervangen. |
| `mt_managementorganizationworkeridname` | 162 | Fonds voor arbeiders. 82 aangevuld en 103 vervangen. |
| `mt_managementorganizationclerkidname` | 392 | Fonds voor bedienden. 27 aangevuld en 38 vervangen. |

De kolommen `mt_niscodeidname` en `mt_provinceidname` geven extra informatie. Ze tellen niet mee als groen veld. Een vervanging kan ook een andere schrijfwijze zijn. De tellingen van wijzigingen gaan over de 8.399 behouden rijen.

## CRM | KBO-nummer en dubbele rijen

Open `resultaten\crm_gecontroleerd\mtech+_werkgevers_PC_gecontroleerd.xlsx`. Bij `uitzonderingen` staan de 1.055 apart gezette rijen. Bij `organisaties` staan de 8.399 behouden rijen, ongeacht de CRM-status.

| Nr. | Vaststelling | Wat doet Mtech+? |
| --- | --- | --- |
| DQ-01 | 72 ongeldige of ontbrekende KBO-nummers. 6 leeg of zonder cijfers, 48 met verkeerde lengte, 3 met verkeerd begincijfer en 15 met fout controlecijfer. | Filter `uitzonderingen` op `reden`. Zoek het nummer op voordat je cijfers of voorloopnullen toevoegt. |
| DQ-02 | 983 rijen met een geldig formaat ontbreken in deze KBO-lijst. Het gaat om 795 nummers. 54 rijen met 33 nummers staan nog in NOM. | Filter op `in_wg_balans` = `ja`. Controleer het nummer en de historiek in [KBO Public Search](https://kbopub.economie.fgov.be/kbopub/zoeknummerform.html). |
| DQ-03 | Van die 983 rijen staan er 255 in het CRM op `Actief`. | Controleer de status op de juiste datum en zoek een eventueel opvolgend nummer. |
| DQ-04 | 75 inactieve CRM-rijen bij 58 bedrijven komen voor in KBO en NOM zonder andere actieve CRM-rij. | Zoek in `status_check` naar `CRM inactief, maar actief in KBO en in balans`. Bevestig de status. |
| DQ-05 | 2.435 ondernemingen met meerdere CRM-rijen. Bij 2.006 is er een actieve rij, bij 238 geen en bij 191 meer dan een. | Vergelijk bij meerdere actieve rijen de naam, vestiging, het adres en paritair comité. Voeg rijen alleen samen na bevestiging. |
| DQ-06 | De CRM-bron bevat geen apart vestigingsnummer. Een ondernemingsnummer kan bij verschillende werkplaatsen horen. | Laat het vestigingseenheidsnummer per werkplaats registreren waar dat mogelijk is. |

## CRM | Adres en NIS-code

De controle gebruikt een passende NOM-vermelding of KBO-vestiging. Als de oude CRM-rij exact past bij een andere KBO-vestiging, krijgt die vestiging voorrang. Een oud adres kan onbevestigd blijven. De maatschappelijke zetel wordt niet automatisch als werkplaats gekozen.

| Nr. | Vaststelling | Wat doet Mtech+? |
| --- | --- | --- |
| DQ-07 | In de bron ontbreken 2.871 straatadressen, 2.877 postcodes en 2.878 gemeenten. | Bekijk de aanvullingen per veld hierboven. Volg ontbrekende werkplaatsen op via `nis_open`. |
| DQ-08 | 910 rijen steunen op een oud CRM-adres. Daarvan staan er 199 in `organisaties` en 711 apart. | Filter op `adres_bron` = `oud adres (geel)` en bevestig het werkadres. |
| DQ-09 | 298 rijen hebben meerdere mogelijke adressen. Bij 252 zijn er ook meerdere NIS-codes. | Controleer `meerdere_adressen` en `nis_status`. Kies de werkplaats die bij deze CRM-rij hoort. |
| DQ-10 | Bij 197 behouden rijen ontbreken zowel adres als postcode. | Vraag het werkadres op. Deze rijen staan in `nis_open`. |
| DQ-11 | Bij 101 rijen zonder adres en 105 met een oud adres is het KBO-nummer niet teruggevonden in `establishment.csv`. | Zoek de werkplaats op bij de werkgever. Deze gevallen overlappen met DQ-08 en DQ-10. |
| DQ-12 | Bij 475 rijen wijkt de gemeente af. Bij 77 verandert alleen de postcode binnen dezelfde gemeente. | Filter op `postcode_check` en vergelijk de vestiging met de CRM-rij. |
| DQ-13 | De provincie verschilt bij 427 rijen in de totale controle, waarvan 411 in `organisaties`. | Filter op `provincie_check` = `verschilt` en controleer `mt_provinceidname`. |
| DQ-14 | Bij 8 postcodes ontbreekt een los blok van vier cijfers. Daarvan is er 1 hersteld, blijven er 5 open en staan er 2 apart. De NIS-controle beoordeelt ook de geldigheid van de postcode en vindt 6 behouden rijen zonder bruikbare Belgische postcode. | Bekijk de 6 via `nis_open` en `nis_status`. Controleer land en werkadres. |
| DQ-15 | Alle 9.454 interne NIS-ID's zijn leeg. Er is een zichtbare NIS-code voor 8.196 behouden rijen. Bij 203 ontbreekt de code nog. | Gebruik `koppeltabel` voor de gevonden codes. Laat de CRM-beheerder de interne koppeling regelen. |
| DQ-16 | Bij 1.897 rijen staat tekst na een los blok van vier cijfers. Bij 1.689 blijft alleen de postcode over, 50 blijven ongewijzigd en 158 staan apart. | Controleer in `address1_postalcode` of de tekst een plaatsnaam is of deel uitmaakt van een buitenlandse postcode. |

### Hoe zeker is de CRM-koppeling?

| Tabblad | Betekenis | Rijen |
| --- | --- | ---: |
| `koppeltabel` | Bevestigd op basis van een KBO- of NOM-adres | 7.751 |
| `koppeltabel` | Meerdere gemeenten mogelijk | 252 |
| `koppeltabel` | Alleen de oude CRM-postcode beschikbaar | 193 |
| `nis_open` | Geen adres en geen postcode | 197 |
| `nis_open` | Ongeldige of buitenlandse postcode | 6 |
| **Totaal** | **Alle behouden CRM-rijen** | **8.399** |

De 8.196 rijen in `koppeltabel` hebben elk een eigen `accountid`. Alle opgenomen NIS-codes komen voor in de gebruikte geldige REFNIS-lijst. Een geldige gemeentecode kan nog bij de verkeerde werkplaats horen.

## CRM | Naam, RSZ, NACE, aantallen, fonds en status

In de laatste kolom lees je welke filters je in `organisaties` kunt gebruiken. De controle gebruikt de NOM-vermelding die bij dezelfde naam, hetzelfde adres of de enige vermelding van het KBO-nummer hoort. In `balans_koppeling` zie je welke koppeling is gebruikt.

| Nr. | Vaststelling | Wat doet Mtech+? |
| --- | --- | --- |
| DQ-17 | 528 afwijkende namen zijn vervangen in de ingevulde versie. | Controleer in `naam_check` of de officiële naam bij het juiste KBO-nummer hoort. |
| DQ-18 | 15 RSZ-nummers met een geldig controlegetal weken af van NOM. Ze zijn vervangen. | Vergelijk `rsz_check` en `rsz_schoon` met het KBO-nummer. |
| DQ-19 | 29 RSZ-nummers met onjuiste lengte of controlegetal. 2 zijn verbeterd, 8 blijven onbevestigd en 19 staan apart. | Zoek in `rsz_check` naar `niet te bevestigen` en vraag het juiste nummer op. |
| DQ-20 | 233 leeg of zonder cijfers. 32 zijn aangevuld, 117 blijven leeg en 84 staan apart. Van 41 nummers met ontbrekende voorloopnullen zijn er 27 hersteld en 14 apart gezet. | Vraag ontbrekende nummers op. Bekijk `crm_rsz_overzicht` voor de verdeling. |
| DQ-21 | 2.344 bestaande NACE-codes zijn bevestigd als NACE-BEL 2008. 1.301 zijn gewijzigd en 1.043 bleven behouden. | Filter `nace_check` op `oude code` en vergelijk het voorstel met het eindbestand. |
| DQ-22 | 1.413 lege NACE-velden in de bron. Van 862 voorstellen zijn er 617 ingevuld. Bij 602 behouden rijen wijkt de bestaande code af. | Bekijk `nace_check` en `nace_2025`. Controleer de activiteit en de beschikbare CRM-koppeling. |
| DQ-23 | Bij 802 behouden rijen wijken aantallen af. Bij 637 verschilt alleen het totaal. 72 actieve CRM-rijen bij 35 KBO-nummers delen een NOM-vermelding. | Controleer `aantal_check` en `balans_koppeling`. Controleer de afbakening van het totaal en voorkom dubbeltelling. |
| DQ-24 | Bij 129 behouden rijen wijkt het fonds af, waarvan 36 met CRM-status `Actief`. | Controleer `fonds_check` en bevestig welke CRM-fondsnaam bij elk provinciaal fonds hoort. |
| DQ-25 | 336 rijen hebben een KBO-melding van faillissement of ontbinding. 106 staan in het CRM op `Actief`. | Filter `status_check` op `let op` en beoordeel de actuele situatie voor een statuswijziging. |

Bij 2.397 behouden rijen kon de controle van aantallen en fondsen geen bruikbare NOM-vermelding vinden. Onbekende aantallen mogen niet als nul worden gelezen. De regel voor het RSZ-controlegetal en de koppeling van fondsnamen zijn uit de gegevens afgeleid. Laat Mtech+ deze regels bevestigen.

### Welke NACE-voorstellen zijn overgenomen?

Vergelijk `mt_nacecodeidname` per `accountid` tussen het gecontroleerde en het ingevulde CRM-bestand. De notebook neemt een voorstel alleen over als de code gekoppeld kan worden aan een beschikbare CRM-ID.

| Groep | Rijen | Werkelijk gewijzigd of aangevuld | Voorstel aanwezig, waarde behouden | Geen voorstel |
| --- | ---: | ---: | ---: | ---: |
| Oude code uit 2008 | 2.344 | 1.301 | 1.040 | 3 |
| Afwijkende bestaande code | 602 | 338 | 259 | 5 |
| Leeg veld met voorstel | 862 | 617 | 245 | 0 |

Bij **1.299 bestaande codes** bleef de waarde behouden ondanks een voorstel. Dat zijn 1.040 oude en 259 afwijkende codes. De 245 lege velden met een ongebruikt voorstel vormen een aparte groep. De tabel toont alleen deze drie groepen. De telling van alle vervangingen per veld staat in `crm_deel6_ingevuld`.

## NOM | Onderneming, werkplaats en NIS-code

Open een regiobestand in `resultaten\balans_gecontroleerd`. Kijk in `Arbeiders`, `Bedienden` en `niet_meer_actief`. De bestandsnaam `niet_meer_actief` is een aanduiding voor de apart gezette rijen. De reden van afwezigheid moet nog worden nagegaan.

| Nr. | Vaststelling | Wat doet Mtech+? |
| --- | --- | --- |
| DQ-B01 | 52 van de 7.101 bronrijen ontbreken in de KBO-lijst. Het gaat om 34 ondernemingen. | Controleer de apart gezette nummers in KBO Public Search en zoek een eventueel nieuw nummer. |
| DQ-B02 | 120 behouden rijen met een waarschuwing. 109 betreffen opening van een faillissement en 11 vrijwillige ontbinding of vereffening. | Controleer de rood gemarkeerde cellen in `Ondernemingsnr.`. |
| DQ-B03 | 0 ontbrekende KBO-nummers of nummers met onjuist controlecijfer. | Herhaal de controle bij de volgende levering. |
| DQ-B04 | 50 adressen waren leeg of als onbekend geregistreerd. 3 zijn aangevuld. 47 blijven zonder bruikbaar straatadres. | Zoek in `Adres` ook op tekst zoals `ONBEKEND`, `ONGEKEND` of `INCONNU`. Vraag het werkadres op. |
| DQ-B05 | 100 rijen zonder bruikbaar vestigingsnummer, waarvan 79 met een tijdelijke code. 6 zijn ingevuld, 94 blijven zonder bruikbaar nummer. | Vraag het echte vestigingseenheidsnummer op. |
| DQ-B06 | 329 rijen met onjuiste vestigingsnummers. Bij 264 zijn foutieve nummers verwijderd en juiste behouden. Bij 31 is een vervanger gevonden. Bij 34 ontbreekt een vervanger. | Controleer `Vestigingen`. Een rode cel kan al verbeterd zijn. |
| DQ-B07 | 128 werkplaatsen blijven onzeker. Bij 118 ontbreekt een vestiging met Belgisch adres in de KBO. Bij 10 is geen eenduidige keuze mogelijk. | Bevestig het vestigingsnummer bij de werkgever. Dit zijn de 94 en 34 onopgeloste rijen hierboven. |
| DQ-B08 | 1.142 bestaande adressen vervangen. Samen met 3 aanvullingen zijn 1.145 adressen bijgewerkt. | Vergelijk bij twijfel de eerste vestiging met het oorspronkelijke correspondentieadres. |
| DQ-B09 | 452 postcodes en 451 gemeenten bijgewerkt. | Controleer bij twijfel het bijbehorende vestigingsadres. |
| DQ-B10 | 81 bestaande adressen, 128 postcodes en 127 gemeenten konden niet bevestigd worden. | Gebruik de oorspronkelijke gegevens als aanwijzing en bevestig de werkplaats. |
| DQ-B11 | 560 bronrijen bevatten meerdere vestigingsnummers. Bij 333 rijen zijn er verschillende adressen, samen 440 extra adressen. | Bekijk `Meerdere adressen` en `Meerdere NIS-codes` en bepaal welke werkplaats nodig is. |
| DQ-B12 | Bij 1.049 adressen is alleen de schrijfwijze aangepast. | Geen inhoudelijke correctie nodig wegens die wijziging alleen. |
| DQ-B13 | 7 kolommen bevatten uitsluitend nulwaarden in dit kwartaal. | Behoud de kolommen en controleer ze bij de volgende levering via `bron_vaste_kolommen`. |
| DQ-B14 | 0 dubbele rijen volgens de controle op hetzelfde tabblad, dezelfde provincie en dezelfde naam. | Behoud aparte vermeldingen voor verschillende regio's en werknemersgroepen. |
| DQ-B15 | Alle 7.049 behouden rijen kregen een geldige NIS-code. 6.588 hebben een bevestigde werkplaats, 333 meerdere mogelijkheden en 128 een onbevestigde postcode. | Bevestig de werkplaats bij de laatste twee groepen. De 52 apart gezette rijen vallen buiten deze telling. |

### Waarom hebben 47 rijen een NIS-code zonder bruikbaar straatadres?

Bij de 128 onbevestigde werkplaatsen hebben 81 rijen nog een adres uit de NOM-lijst. Bij de overige 47 ontbreekt een bruikbaar straatadres. Van die 47 staat bij 38 het vestigingsnummer op `ongekend` en bij 9 staan tijdelijke nummers. De postcode is wel beschikbaar. Daarmee kan het programma een gemeente en NIS-code vinden, ook wanneer het vestigingsnummer onbekend is of alleen een tijdelijke code bevat.

## Jaarlijks bijwerken

Dit Markdown-bestand verandert niet automatisch. Werk elk jaar in een kopie in de nieuwe jaarmap. Bewaar de vorige versie bij de bijbehorende bronbestanden.

1. Open `crm_controle_resultaten.xlsx` en `nom_controle_resultaten.xlsx` in `resultaten\datakwaliteit`. Neem de uitvoerdatum en de gebruikte gegevensversies over van `bronnen`.
2. Werk eerst het overzicht en de tabel met 15 velden bij. Controleer de sommen uit stap 10 van de handleiding.
3. Werk de DQ-regels en de samenvatting bovenaan bij. Gebruik onderstaande tabbladen voor de tellingen. Controleer aanvullende uitsplitsingen in de werkbestanden.

| Onderdeel | Bestand | Tabbladen voor de jaarlijkse telling |
| --- | --- | --- |
| Groene velden | CRM | `crm_bron_lege_velden`, `crm_deel6_ingevuld` |
| DQ-01 tot DQ-06 | CRM | `crm_bron_kbo`, `crm_bron_dubbels`, `crm_deel1_redenen`, `crm_deel1_in_nom` |
| DQ-07 tot DQ-16 | CRM | `crm_bron_problemen`, `crm_postcode_overzicht`, `crm_deel2_adres_per_groep`, `crm_deel3_nis_status`, `crm_deel3_postcode_check`, `crm_deel3_provincie_check` |
| DQ-17 tot DQ-25 | CRM | `crm_rsz_overzicht`, `crm_deel4_controles`, `crm_deel6_ingevuld` |
| DQ-B01 tot DQ-B07 | NOM | `bron_problemen`, `stap4_kbo_redenen`, `stap7_vestigingen_uitkomst`, `stap7_vestigingen_rest` |
| DQ-B08 tot DQ-B15 | NOM | `stap8_adres_toestand`, `stap8_meerdere_en_schrijfwijze`, `bron_vaste_kolommen`, `stap10_nis_resultaat`, `stap10_nis_zekerheid`, `stap12_zonder_kleur` |

4. Vergelijk voor NACE de twee CRM-versies op `accountid`. Controleer voor DQ-11 de ondernemingsnummers in `establishment.csv`. Controleer voor DQ-B14 per regio en tabblad of een naam dubbel voorkomt. Neem geen oude cijfers over als een telling ontbreekt. Schrijf dan *nog te controleren*.
5. Spreek per openstaand punt af wie dit opvolgt. Noteer geen persoonsgegevens in dit overzicht. Vul per DQ-nummer een regel in de tabel hieronder in.
6. Bewaar het register met **Ctrl+S** bij het rapport van hetzelfde jaar.

| DQ-nummer | Verantwoordelijke | Afgesproken actie | Status | Datum nagekeken |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
