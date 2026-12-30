# Mtech+ | Datakwaliteitsregister CRM en NOM

**Controle van 30 december 2026** met `mtech+_werkgevers_PC.xlsx`, WG_BALANS 2025-K3, KBO van 4 december 2026, bpost 2025 en REFNIS van 1 januari 2025.

De [jaarlijkse handleiding](handleiding.md) beschrijft hoe je de bestanden maakt. Dit register laat zien wat er met de gegevens is gebeurd en wat Mtech+ nog moet nakijken.

## Overzicht van de controle

| Waar staan de rijen? | CRM | NOM |
| --- | ---: | ---: |
| In de oorspronkelijke bestanden | 9.454 | 7.101 |
| Apart gezet voor controle van het KBO-nummer | 1.055 | 52 |
| Behouden in de ingevulde hoofdbestanden | 8.399 | 7.049 |
| Met minstens één NIS-code in de controle | 8.196 | 7.049 |
| Zonder NIS-code in de controle | 203 | 0 |

De aantallen zijn rijen, tenzij er uitdrukkelijk bedrijven of nummers staat. Een onderneming kan meerdere rijen hebben. Een rij kan ook meerdere problemen hebben. Tel de DQ-regels daarom niet bij elkaar op.

## Welke CRM-rijen zijn aangepast?

| Beslissing | Rijen | Uitkomst in het hoofdbestand |
| --- | ---: | --- |
| Automatisch aanvullen | 832 | 882 lege cellen aangevuld, inclusief 832 zichtbare NIS-codes en 11 bijbehorende ID’s voor NACE en fondsen. |
| Manueel controleren | 6.863 | 4.048 actieve en 2.815 inactieve rijen blijven ongewijzigd. De redenen staan per rij in de controle. |
| Behouden | 704 | Geen NOM-match en geen bijkomend signaal dat manuele controle vraagt. |
| **Totaal** | **8.399** | **Geen bestaande waarde vervangen of gewist.** |

Open `crm_gecontroleerd` en filter het blad `organisaties` op `beslissing`. Lees `reden_beslissing` naast de bronwaarden en voorstellen. Het blad `Manueel controleren` in `resultaten/datakwaliteit/audit_opvolging.xlsx` verwijst naar de bijbehorende rijnummers. Een voorstel in de controletabel kan afwijken van de uiteindelijke export.

**45 tests geslaagd** in [testcases.ipynb](notebooks/testcases.ipynb). De 30 voorbeelden en 15 bestandscontroles omvatten ook de echte Volvo-rij. Deze behoudt 2.854 arbeiders, 959 bedienden en 3.813 werknemers. Geen van de 3.213 inactieve CRM-rijen in het hoofdbestand is aangepast. Bij 176 rijen ligt de bevestigingsdatum na 30 september 2025, waaronder 154 in 2026. Ook die rijen zijn ongewijzigd.

Bekijk de [HTML-poster](resultaten/rapport/datakwaliteit_rapport.html#p2) en het [trajectverslag](trajectverslag.md) voor de resultaten en de gemaakte keuzes.

**Begin met deze controles**

1. Begin in [de opvolglijst](resultaten/datakwaliteit/audit_opvolging.xlsx) met de 1.699 actieve rijen met een somverschil of een gedeelde NOM-vermelding. Ze staan bovenaan in `Manueel controleren`. Controleer de werkplaats en referentieperiode voordat je een totaal overneemt.
2. Bekijk de 1.055 CRM-uitzonderingen en 52 NOM-uitzonderingen. Controleer eerst de 54 CRM-rijen die nog in de NOM-lijsten voorkomen. Afwezigheid in de gebruikte KBO-lijst bewijst geen stopzetting.
3. Zoek voor de 203 CRM-rijen zonder NIS-code het adres van de werkplaats op.
4. Bevestig de werkplaats bij meerdere adressen of een oude postcode. Bij NOM hebben 128 rijen een NIS-code op basis van een onbevestigde postcode.
5. Vergelijk bij NACE de voorgestelde code met de werkelijk ingevulde code. Leg twijfelgevallen voor aan de CRM-beheerder.

## De 15 groene CRM-velden

De tweede kolom telt uitsluitend lege cellen in de **9.454 bronrijen**. Een ingevulde cel kan ook fout zijn. De laatste kolom beschrijft de controle of wijziging in de uitvoer. De oorspronkelijke export blijft bewaard.

| Veld in de CRM-export | Leeg in bron | Wat is gecontroleerd of ingevuld? |
| --- | ---: | --- |
| `accountid` | 0 | Identificeert de CRM-rij. Geen dubbele ID in de koppeltabel. Blijft behouden. |
| `name` | 0 | 529 namen met de waarschuwing ‘nakijken’ behouden. De KBO-naam staat in het controlebestand. |
| `statecodename` | 0 | Signalen uit KBO en NOM in `status_check`. De CRM-status blijft behouden. |
| `mt_organizationno` | 3 | Vorm, controlecijfer en aanwezigheid in de KBO. Bij een probleem gaat de rij apart. |
| `address1_line1` | 2.871 | 9 straatadressen aangevuld. |
| `address1_postalcode` | 2.877 | 9 postcodes aangevuld. |
| `address1_city` | 2.878 | 10 gemeenten aangevuld. |
| `mt_niscodeid` | 9.454 | De interne ID blijft leeg. Van de 8.196 rijen met een voorstel krijgen er 832 een zichtbare code in `mt_niscodeidname`. |
| `mt_rszno` | 230 | Vergelijking met NOM en controle van de vorm. Geen wijzigingen. |
| `mt_nacecodeidname` | 1.413 | 5 aangevuld met een eenduidige CRM-ID. Zie DQ-21 en DQ-22. |
| `mt_numberworkers` | 3.151 | Geen wijziging van de arbeidersaantallen. |
| `mt_numberclerks` | 3.251 | Geen wijziging van de bediendenaantallen. |
| `mt_numberemployees` | 2.310 | Geen wijziging van de werknemerstotalen. Zie DQ-23. |
| `mt_managementorganizationworkeridname` | 162 | 4 fondsen voor arbeiders aangevuld. |
| `mt_managementorganizationclerkidname` | 392 | 2 fondsen voor bedienden aangevuld. |

De kolommen `mt_niscodeidname` en `mt_provinceidname` geven extra informatie. Ze tellen niet mee als groen veld. De tellingen van wijzigingen gaan over de 8.399 behouden rijen.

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
| DQ-14 | 8 postcodes bevatten geen los blok van vier cijfers. 6 blijven ongewijzigd en 2 staan apart. De NIS-controle vindt 6 behouden rijen zonder bruikbare Belgische postcode. | Bekijk de 6 via `nis_open` en `nis_status`. Controleer land en werkadres. |
| DQ-15 | Alle 9.454 interne NIS-ID’s zijn leeg. Bij 8.196 behouden rijen is een code voorgesteld en bij 203 ontbreekt een voorstel. De export bevat 832 zichtbare codes. | Gebruik `koppeltabel` voor de gevonden codes. Laat de CRM-beheerder de interne koppeling regelen. |
| DQ-16 | Bij 1.897 rijen staat tekst na een los blok van vier cijfers. 1.739 blijven ongewijzigd en 158 staan apart. | Controleer in `address1_postalcode` of de tekst een plaatsnaam is of deel uitmaakt van een buitenlandse postcode. |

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
| DQ-17 | Alle 529 namen met ‘nakijken’ bleven behouden. De strengere koppeling markeert één naam extra tegenover de vorige ronde. | Controleer via `naam_check` en `naam_kbo` of de officiële naam bij het juiste KBO-nummer hoort. |
| DQ-18 | 15 geldige RSZ-nummers wijken af van NOM. Geen ervan is overschreven. | Vergelijk `rsz_check` en `rsz_schoon` met het KBO-nummer. |
| DQ-19 | 29 RSZ-nummers met onjuiste lengte of controlegetal. 10 blijven open en 19 staan apart. | Controleer ook de afwijkende nummers in `crm_rsz_overzicht` en vraag het juiste nummer op. |
| DQ-20 | 233 leeg of zonder cijfers. 149 blijven leeg en 84 staan apart. Van 41 nummers met ontbrekende voorloopnullen blijven er 27 ongewijzigd en staan er 14 apart. | Vraag ontbrekende nummers op. Bekijk `crm_rsz_overzicht` voor de verdeling. |
| DQ-21 | Alle 2.344 bestaande NACE-codes uit 2008 bleven behouden. Bij 2.341 is een actuele code voorgesteld. | Filter `nace_check` op `oude code` en vergelijk het voorstel met het eindbestand. |
| DQ-22 | 1.413 lege NACE-velden in de bron. Van 862 voorstellen voor lege velden zijn er 5 ingevuld. Bij 602 behouden rijen wijkt de bestaande code af. | Bekijk `nace_check` en `nace_2025`. Controleer de activiteit en de beschikbare CRM-koppeling. |
| DQ-23 | 440 rijen verschillen van een volledig NOM-record, waarvan 335 alleen in het totaal. Bij 2.552 is de NOM-verdeling onvolledig of niet eenduidig. In 448 CRM-bronrijen klopt de som al niet. | Controleer `aantal_check` en `balans_koppeling`. Controleer de afbakening van het totaal en voorkom dubbeltelling. |
| DQ-24 | Bij 129 behouden rijen wijkt het fonds af, waarvan 36 met CRM-status `Actief`. | Controleer `fonds_check` en bevestig welke CRM-fondsnaam bij elk provinciaal fonds hoort. |
| DQ-25 | 336 rijen hebben een KBO-melding van faillissement of ontbinding. 106 staan in het CRM op `Actief`. | Filter `status_check` op `let op` en beoordeel de actuele situatie voor een statuswijziging. |

De 8.399 rijen vallen voor de aantallen in vijf groepen. Bij 2.269 komen de aantallen overeen, bij 739 zijn de drie CRM-velden leeg en bij 440 verschillen de waarden. Verder zijn er 2.552 onvolledige NOM-vermeldingen en 2.399 rijen zonder bruikbare koppeling. Geen van de 739 lege combinaties voldeed aan alle overige voorwaarden. In deze levering is geen enkel werknemersveld automatisch ingevuld.

In `nom_controle` staan 2.873 rijen die een NOM-vermelding delen, inclusief inactieve rijen. Daarvan delen 72 actieve CRM-rijen bij 35 ondernemingsnummers een vermelding met minstens één andere actieve rij. Tel deze aantallen niet per CRM-rij op. Controleer eerst of ze bij de onderneming of bij de werkplaats horen.

De CRM-bevestigingsdatum geldt uit voorzorg voor de volledige rij. Laat Mtech+ bepalen welke velden die datum werkelijk bevestigt. De regel voor het RSZ-controlegetal en de koppeling van fondsnamen zijn uit de gegevens afgeleid. Laat Mtech+ deze regels bevestigen.

### Welke NACE-voorstellen zijn overgenomen?

Vergelijk `mt_nacecodeidname` per `accountid` tussen het gecontroleerde en het ingevulde CRM-bestand. De notebook neemt een voorstel alleen over bij een leeg veld, een unieke CRM-ID en een goedgekeurde automatische aanvulling.

| Groep | Rijen | Werkelijk gewijzigd of aangevuld | Voorstel aanwezig, waarde behouden | Geen voorstel |
| --- | ---: | ---: | ---: | ---: |
| Oude code uit 2008 | 2.344 | 0 | 2.341 | 3 |
| Afwijkende bestaande code | 602 | 0 | 597 | 5 |
| Leeg veld met voorstel | 862 | 5 | 857 | 0 |

Bij 2.938 bestaande codes bleef de waarde behouden ondanks een voorstel. Daarnaast zijn er 857 lege velden met een ongebruikt voorstel. De tabel toont alleen deze drie groepen.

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
2. Voer na het aanmaken van de CRM-bestanden ook `notebooks/testcases.ipynb` uit. Onderzoek elke FAIL en voer de controles opnieuw uit. Werk eerst het overzicht en de tabel met 15 velden bij. Controleer de sommen uit stap 10 van de handleiding.
3. Werk de DQ-regels en de samenvatting bovenaan bij. Gebruik onderstaande tabbladen voor de tellingen. Controleer aanvullende uitsplitsingen in de werkbestanden.

| Onderdeel | Bestand | Tabbladen voor de jaarlijkse telling |
| --- | --- | --- |
| Beslissingen en bescherming | CRM | `crm_deel6_beslissingen`, `crm_deel6_beschermd` |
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
