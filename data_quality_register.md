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
| Automatisch aanvullen | 958 | De controle laat aanvulling toe. Bij 234 rijen bevestigen CRM en KBO de gemeente zonder NOM-match. |
| Deels aangevuld, rest controleren | 6.793 | Afzonderlijk bevestigde gegevens zijn ingevuld. De koppeling of andere gegevens vragen nog controle. |
| Automatisch actualiseren | 0 | Voor geen enkel afwijkend werknemersaantal kon een oudere CRM-periode worden aangetoond. |
| Manueel controleren | 512 | 241 actieve en 271 inactieve rijen blijven volledig ongewijzigd. |
| Behouden | 136 | Geen bruikbare NOM-match of geen aanvulling nodig. |
| **Totaal** | **8.399** | **8.337 lege cellen aangevuld in 7.751 rijen. Geen bestaande waarde vervangen of gewist.** |

Voor **7.305 rijen** blijft een controle nodig. Dat zijn de 512 volledig ongewijzigde rijen met een waarschuwing en de 6.793 rijen met een gedeeltelijke aanvulling.

Open het blad `organisaties` in het gecontroleerde CRM-bestand. Vergelijk `beslissing`, `reden_beslissing`, `nis_beslissing`, `nis_waarschuwing` en `gewijzigde_velden`. Het blad `Manueel controleren` in `resultaten/datakwaliteit/audit_opvolging.xlsx` bevat beide groepen met hun rijnummers.

**129 tests geslaagd** in [testcases.ipynb](notebooks/testcases.ipynb). De 91 voorbeelden en 38 bestandscontroles omvatten ook de echte Volvo-rij. Deze behoudt 2.854 arbeiders, 959 bedienden en 3.813 werknemers. Bij 2.877 van de 3.213 inactieve CRM-rijen is uitsluitend de lege NIS-code ingevuld. Alle statussen en werknemersaantallen bleven behouden. Bij 176 rijen ligt de bevestigingsdatum na 30 september 2025, waaronder 154 in 2026. Van die 176 rijen kregen er 171 alleen de NIS-code en 2 ook de bijbehorende gemeentenaam. De overige 3 bleven ongewijzigd.

Bekijk de [HTML-poster](resultaten/rapport/datakwaliteit_rapport.html#p2) en het [trajectverslag](trajectverslag.md) voor de resultaten en de gemaakte keuzes.

**Begin met deze controles**

1. Maak de lokale opvolglijst `resultaten/datakwaliteit/audit_opvolging.xlsx` met [audit_opdracht.ipynb](notebooks/audit_opdracht.ipynb). Begin met de 1.699 actieve rijen met een somverschil of een gedeelde NOM-vermelding. Ze staan bovenaan in `Manueel controleren`. Controleer de werkplaats en referentieperiode voordat je een totaal overneemt.
2. Bekijk de 1.055 CRM-uitzonderingen en 52 NOM-uitzonderingen. Controleer eerst de 54 CRM-rijen die nog in de NOM-lijsten voorkomen. Afwezigheid in de gebruikte KBO-lijst bewijst geen stopzetting.
3. Onderzoek de 648 CRM-rijen zonder ingevulde NIS-code op het blad `NIS nakijken`. Bij 203 daarvan ontbreekt zelfs een voorstel.
4. Controleer op `NIS met waarschuwing` eerst de 475 dossiers waarin de gemeente afwijkt van de CRM-postcode. Bij NOM hebben 128 rijen een NIS-code op basis van een onbevestigde postcode.
5. Vergelijk bij NACE de voorgestelde code met de werkelijk ingevulde code. Leg twijfelgevallen voor aan de CRM-beheerder.

## De 15 groene CRM-velden

De tweede kolom telt uitsluitend lege cellen in de **9.454 bronrijen**. Een ingevulde cel kan ook fout zijn. De laatste kolom beschrijft de controle of wijziging in de uitvoer. De oorspronkelijke export blijft bewaard.

| Veld in de CRM-export | Leeg in bron | Wat is gecontroleerd of ingevuld? |
| --- | ---: | --- |
| `accountid` | 0 | Identificeert de CRM-rij. Geen dubbele ID in de koppeltabel. Blijft behouden. |
| `name` | 0 | 529 namen met de waarschuwing ‘nakijken’ behouden. De KBO-naam staat in het controlebestand. |
| `statecodename` | 0 | Signalen uit KBO en NOM in `status_check`. De CRM-status blijft behouden. |
| `mt_organizationno` | 3 | Vorm, controlecijfer en aanwezigheid in de KBO. Bij een probleem gaat de rij apart. |
| `address1_line1` | 2.871 | 102 straatadressen aangevuld. |
| `address1_postalcode` | 2.877 | 102 postcodes aangevuld. |
| `address1_city` | 2.878 | 238 gemeenten aangevuld. |
| `mt_niscodeid` | 9.454 | De interne ID blijft leeg. Van de 8.196 rijen met een voorstel krijgen er 7.751 een zichtbare code in `mt_niscodeidname`. |
| `mt_rszno` | 230 | Vergelijking met NOM en controle van de vorm. Geen wijzigingen. |
| `mt_nacecodeidname` | 1.413 | 14 aangevuld met een eenduidige CRM-ID. Zie DQ-21 en DQ-22. |
| `mt_numberworkers` | 3.151 | Geen wijziging van de arbeidersaantallen. |
| `mt_numberclerks` | 3.251 | Geen wijziging van de bediendenaantallen. |
| `mt_numberemployees` | 2.310 | Geen wijziging van de werknemerstotalen. Zie DQ-23. |
| `mt_managementorganizationworkeridname` | 162 | 37 fondsen voor arbeiders aangevuld. |
| `mt_managementorganizationclerkidname` | 392 | 11 fondsen voor bedienden aangevuld. |

De kolommen `mt_niscodeidname` en `mt_provinceidname` geven extra informatie. Ze tellen niet mee als groen veld. De tellingen van wijzigingen gaan over de 8.399 behouden rijen. In totaal zijn 10 provincies toegevoegd. De 8.337 ingevulde cellen omvatten ook 72 interne CRM-ID’s voor provincie, NACE en fondsen.

### Welke gegevens konden los van de aantallen worden aangevuld?

Vergeleken met de vorige export zijn bij **268 actieve dossiers** 482 zichtbare velden en 62 bijbehorende ID’s extra ingevuld. Een veld dat al een waarde had, bleef behouden.

| Extra aanvulling | Aantal velden | Hoe is dit gecontroleerd? |
| --- | ---: | --- |
| Gemeente | 230 | De officiële naam in REFNIS hoort bij de zekere NIS-code. Bij 131 dossiers blijft er een waarschuwing over de koppeling. |
| Straat en nummer, postcode | 95 + 95 | KBO en NOM bevestigen dezelfde enige vestiging. Bij 93 ontbreekt een volledige werknemersverdeling en bij 2 verschilt het totaal. |
| Provincie | 10 | De postcode komt overeen en verwijst naar de bevestigde gemeente. De provincie heeft één CRM-ID. |
| NACE | 9 | NOM en de RSZ-activiteit in KBO geven dezelfde code en er is één passende CRM-ID. |
| Fonds voor arbeiders of bedienden | 34 + 9 | NOM vermeldt een fonds voor de groep. De fondsnaam en CRM-ID zijn eenduidig gekoppeld. |

Bij de **43 extra fondsen** vermeldt CRM voor de betrokken groep telkens nul. NOM vermeldt 41 keer ook nul en bij twee dossiers respectievelijk 1 en 99 bedienden. De werknemersaantallen bleven staan. Het blad `Fonds bij nul` telt alle 48 ingevulde fondsen in 47 dossiers, inclusief de 5 eerdere aanvullingen.

## CRM | KBO-nummer en dubbele rijen

Open `resultaten\crm_gecontroleerd\mtech+_werkgevers_PC_gecontroleerd.xlsx`. Bij `uitzonderingen` staan de 1.055 apart gezette rijen. Bij `organisaties` staan de 8.399 behouden rijen, ongeacht de CRM-status.

| Nr. | Vaststelling | Wat doet Mtech+? |
| --- | --- | --- |
| DQ-01 | 72 ongeldige of ontbrekende KBO-nummers. 6 leeg of zonder cijfers, 48 met verkeerde lengte, 3 met verkeerd begincijfer en 15 met fout controlecijfer. | Filter `uitzonderingen` op `reden`. Bekijk de 44 kandidaten op `kbo_herstel`. Bij 38 bevestigt KBO het nummer na toevoeging van een nul. Alle 38 komen al elders in CRM voor. Controleer het dossier vóór samenvoeging. |
| DQ-02 | 983 rijen met een geldig formaat ontbreken in deze KBO-lijst. Het gaat om 795 nummers. 54 rijen met 33 nummers staan nog in NOM. | Filter op `in_wg_balans` = `ja`. Controleer het nummer en de historiek in [KBO Public Search](https://kbopub.economie.fgov.be/kbopub/zoeknummerform.html). |
| DQ-03 | Van die 983 rijen staan er 255 in het CRM op `Actief`. | Controleer de status op de juiste datum en zoek een eventueel opvolgend nummer. |
| DQ-04 | 75 inactieve CRM-rijen bij 58 bedrijven komen voor in KBO en NOM zonder andere actieve CRM-rij. | Zoek in `status_check` naar `CRM inactief, maar actief in KBO en in balans`. Bevestig de status. |
| DQ-05 | 2.435 ondernemingen met meerdere CRM-rijen. Bij 2.006 is er een actieve rij, bij 238 geen en bij 191 meer dan een. | Vergelijk bij meerdere actieve rijen de naam, vestiging, het adres en paritair comité. Voeg rijen alleen samen na bevestiging. |
| DQ-06 | De CRM-bron bevat geen apart vestigingsnummer. Een ondernemingsnummer kan bij verschillende werkplaatsen horen. | Laat het vestigingseenheidsnummer per werkplaats registreren waar dat mogelijk is. |

Alle 44 kandidaten zijn inactieve CRM-rijen. Bij 42 staan ook letters vóór de cijfers. De herstelde sleutel dient voor vergelijking. De oorspronkelijke waarde en het afzonderlijke dossier blijven bewaard. Op `nom_zonder_crm` staat één onderneming die in NOM en KBO voorkomt en na die vergelijking nog in het CRM ontbreekt. Controleer MTTECH (1006311157) vóór aanmaak.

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
| DQ-15 | Alle 9.454 interne NIS-ID’s zijn leeg. Bij 8.196 behouden rijen is een code voorgesteld en bij 203 ontbreekt een voorstel. De export bevat 7.751 zichtbare codes. | Gebruik `koppeltabel` voor de gevonden codes. Laat de CRM-beheerder de interne koppeling regelen. |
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

### Wat betekent de CRM-status voor de NIS-code?

| Status van de CRM-rij | Rijen | Met voorstel | Gemeente als zeker ingedeeld | Ingevuld in de export |
| --- | ---: | ---: | ---: | ---: |
| Actief | 5.186 | 5.090 | 4.874 | 4.874 |
| Inactief | 3.213 | 3.106 | 2.877 | 2.877 |
| **Samen** | **8.399** | **8.196** | **7.751** | **7.751** |

De KBO-lijst van 4 december 2026 bevat alle **5.765 verschillende ondernemingsnummers** van de 8.399 behouden CRM-rijen. Het veld `in_kbo` bevestigt dat de onderneming in deze lijst staat. De CRM-status geldt per dossier. Bij 2.053 ondernemingen zijn er zowel actieve als inactieve dossiers.

Alle **7.751** rijen met `nis_status` **zeker** hebben nu een zichtbare code in `mt_niscodeidname`. Bij 7.705 rijen is er één kandidaatadres en bij 46 leiden alle kandidaatadressen naar dezelfde gemeente. De status ‘zeker’ geldt voor de gemeente van de gevonden adressen. De koppeling tussen een adres en het juiste CRM-dossier kan nog controle vragen.

Bij **4.392** ingevulde codes staat het eerste signaal in `nis_waarschuwing`. Het betreft 2.999 keer het adres of de vestigingskeuze, 1.231 keer de naam of de status en 162 keer een recentere bevestiging als eerste signaal. De overige controles blijven beschikbaar naast de code. Zo wijkt de gemeente bij 475 dossiers af van die van de CRM-postcode. Controleer deze rijen via `postcode_check`. De oorspronkelijke CRM-adressen zijn daarbij behouden.

Op het blad `NIS nakijken` staan de **648** rijen zonder ingevulde code, waarvan 312 actief en 336 inactief. Bij 252 zijn meerdere gemeenten mogelijk, bij 193 is er alleen een oude CRM-postcode en bij 203 ontbreekt een voorstel.

## CRM | Naam, RSZ, NACE, aantallen, fonds en status

In de laatste kolom lees je welke filters je in `organisaties` kunt gebruiken. De controle gebruikt de NOM-vermelding die bij dezelfde naam, hetzelfde adres of de enige vermelding van het KBO-nummer hoort. In `balans_koppeling` zie je welke koppeling is gebruikt.

| Nr. | Vaststelling | Wat doet Mtech+? |
| --- | --- | --- |
| DQ-17 | Alle 529 namen met ‘nakijken’ bleven behouden. De strengere koppeling markeert één naam extra tegenover de vorige ronde. | Controleer via `naam_check` en `naam_kbo` of de officiële naam bij het juiste KBO-nummer hoort. |
| DQ-18 | 15 geldige RSZ-nummers wijken af van NOM. Geen ervan is overschreven. | Vergelijk `rsz_check` en `rsz_schoon` met het KBO-nummer. |
| DQ-19 | 29 RSZ-nummers met onjuiste lengte of controlegetal. 10 blijven open en 19 staan apart. | Controleer ook de afwijkende nummers in `crm_rsz_overzicht` en vraag het juiste nummer op. |
| DQ-20 | 233 leeg of zonder cijfers. 149 blijven leeg en 84 staan apart. Van 41 nummers met ontbrekende voorloopnullen blijven er 27 ongewijzigd en staan er 14 apart. | Vraag ontbrekende nummers op. Bekijk `crm_rsz_overzicht` voor de verdeling. |
| DQ-21 | Alle 2.344 bestaande NACE-codes uit 2008 bleven behouden. Bij 2.341 is een actuele code voorgesteld. | Filter `nace_check` op `oude code` en vergelijk het voorstel met het eindbestand. |
| DQ-22 | 1.413 lege NACE-velden in de bron. Van 862 voorstellen voor lege velden zijn er 14 ingevuld. Bij 602 behouden rijen wijkt de bestaande code af. | Bekijk `nace_check` en `nace_2025`. Controleer de activiteit en de beschikbare CRM-koppeling. |
| DQ-23 | 440 rijen verschillen van een volledig NOM-record, waarvan 335 alleen in het totaal. Bij 2.552 is de NOM-verdeling onvolledig of niet eenduidig. In 448 CRM-bronrijen klopt de som al niet. | Controleer `aantal_check` en `balans_koppeling`. Controleer de afbakening van het totaal en voorkom dubbeltelling. |
| DQ-24 | Bij 129 behouden rijen wijkt het fonds af, waarvan 36 met CRM-status `Actief`. | Controleer `fonds_check` en bevestig welke CRM-fondsnaam bij elk provinciaal fonds hoort. |
| DQ-25 | 336 rijen hebben een KBO-melding van faillissement of ontbinding. 106 staan in het CRM op `Actief`. | Filter `status_check` op `let op` en beoordeel de actuele situatie voor een statuswijziging. |

De 8.399 rijen vallen voor de aantallen in vijf groepen. Bij 2.269 komen de aantallen overeen, bij 739 zijn de drie CRM-velden leeg en bij 440 verschillen de waarden. Verder zijn er 2.552 onvolledige NOM-vermeldingen en 2.399 rijen zonder bruikbare koppeling. Geen van de 739 lege combinaties voldeed aan alle overige voorwaarden. In deze levering is geen enkel werknemersveld automatisch ingevuld.

In `nom_controle` staan 2.873 rijen die een NOM-vermelding delen, inclusief inactieve rijen. Daarvan delen 72 actieve CRM-rijen bij 35 ondernemingsnummers een vermelding met minstens één andere actieve rij. Tel deze aantallen niet per CRM-rij op. Controleer eerst of ze bij de onderneming of bij de werkplaats horen.

Bij 2.000 actieve koppelingen ontbreekt één groep voor de volledige onderneming in NOM. Voor die groep vermeldt CRM 1.344 keer expliciet nul, 655 keer niets en één keer twee bedienden. Een ontbrekende groep blijft daarom onbekend. In `aantalperiodes.csv` krijgen 724 rijen een bevestigde periode voor alle drie de aantallen. Een nieuwere volledige NOM kan een bestaand aantal alleen vervangen bij een betrouwbare koppeling en een aantoonbaar ouder kwartaal voor alle bestaande aantallen.

Op het blad `Nulverschillen` staan **52 actieve dossiers** met een nul in de ene bron en een positief aantal in de andere. Bij 43 vermeldt CRM nul en bij 9 vermeldt NOM nul. Dit kan gaan om arbeiders, bedienden of het totaal. In 26 dossiers verschilt het totaal op die manier. Controleer per dossier de vestiging en de periode. Een ontbrekend of ongeldig getal telt nooit als nul. Ook bij 293 inactieve dossiers staat een signaal in `nulverschil` in het controlebestand.

Drie selecties in de opvolglijst helpen bij de resterende actieve dossiers. De groepen kunnen overlappen.

- Op `Fondskeuze` staan 8 dossiers met nul bedienden in beide bronnen. Voor Oost- en West-Vlaanderen komt zowel een provinciale als een gezamenlijke fondsnaam voor. Controleer de juiste CRM-koppeling.
- Op `NACE zonder ID` staan 24 voorstellen met een gelijke code in NOM en KBO. Voor de 14 verschillende codes ontbreekt een CRM-ID in de bron. Vraag de referentietabel op bij de CRM-beheerder.
- Op `RSZ open` staan 11 lege velden met een voorstel. Bij 8 is de NOM-vermelding gedeeld, bij 2 hoort ze bij een andere CRM-rij en bij 1 zijn er meerdere kandidaten.

Bij een recentere CRM-bevestiging kan alleen een lege NIS-code en, op actieve dossiers, de bijbehorende lege gemeentenaam worden aangevuld. Laat Mtech+ bepalen welke velden die datum werkelijk bevestigt. De regel voor het RSZ-controlegetal en de koppeling van fondsnamen zijn uit de gegevens afgeleid. Laat Mtech+ deze regels bevestigen.

### Welke NACE-voorstellen zijn overgenomen?

Vergelijk `mt_nacecodeidname` per `accountid` tussen het gecontroleerde en het ingevulde CRM-bestand. De notebook neemt een voorstel alleen over bij een leeg veld, een unieke CRM-ID en een goedgekeurde automatische aanvulling.

| Groep | Rijen | Werkelijk gewijzigd of aangevuld | Voorstel aanwezig, waarde behouden | Geen voorstel |
| --- | ---: | ---: | ---: | ---: |
| Oude code uit 2008 | 2.344 | 0 | 2.341 | 3 |
| Afwijkende bestaande code | 602 | 0 | 597 | 5 |
| Leeg veld met voorstel | 862 | 14 | 848 | 0 |

Bij 2.938 bestaande codes bleef de waarde behouden ondanks een voorstel. Daarnaast zijn er 848 lege velden met een ongebruikt voorstel, waarvan 253 op actieve dossiers. De tabel toont alleen deze drie groepen.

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
| Beslissingen en bescherming | CRM | `crm_deel6_beslissingen`, `crm_deel6_nis_per_status`, `crm_deel6_nis_signalen`, `crm_deel6_beschermd` |
| Groene velden | CRM | `crm_bron_lege_velden`, `crm_deel6_ingevuld` |
| DQ-01 tot DQ-06 | CRM | `crm_bron_kbo`, `crm_bron_dubbels`, `crm_deel1_redenen`, `crm_deel1_herstel`, `crm_deel1_in_nom` |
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
