# Mtech+ | Jaarlijkse controle van CRM en NOM

Voer dit project **een keer per jaar** uit zodra Mtech+ de nieuwe CRM-export en alle NOM-lijsten van het afgesproken kwartaal heeft bezorgd. In de vorige ronde was dat het derde kwartaal.

Je controleert de 15 groene CRM-velden en de vestigingsadressen in de NOM-lijsten. Waar mogelijk krijg je een NIS-code voor de gemeente van de werkplaats. Je krijgt aparte Excelbestanden en een rapport met vier pagina's. Het programma schrijft niets terug naar het CRM.

| Wat wil je doen? | Waar begin je? |
| --- | --- |
| Ik werk voor het eerst op deze computer. | Stap 1 |
| Alles is al geïnstalleerd en ik start het nieuwe jaar. | Stap 2 |
| Ik wil alleen het bestaande rapport bekijken of afdrukken. | Stap 9 |
| Ik wil een fout of een openstaande rij opzoeken. | Stap 10 en het [datakwaliteitsregister](data_quality_register.md) |

## 1. Installeer de programma's op Windows

Dit doe je eenmalig. Je hebt Python nodig om de code uit te voeren. In Visual Studio Code (VS Code) open je de bestanden met de code. Zo'n bestand heet een notebook.

1. Installeer [Python voor Windows](https://www.python.org/downloads/windows/). Python 3.13 is voor dit project getest. Vink **Add Python to PATH** aan als je die optie ziet.
2. Installeer [Visual Studio Code](https://code.visualstudio.com/).
3. Open VS Code en druk op **Ctrl+Shift+X**. Zoek **Python** van Microsoft en klik op **Install**. Doe hetzelfde voor **Jupyter** van Microsoft.
4. Kies bovenaan **Terminal > New Terminal**. Controleer de Python-versie.

```powershell
python --version
```

5. Bij een fout kijk je onderaan bij **Hulp bij problemen**. In stap 7 installeer je de pakketten in de nieuwe jaarmap.
6. Registreer je zo nodig bij [KBO Open Data](https://kbopub.economie.fgov.be/kbo-open-data/login). Bevestig je account via de e-mail. Je gebruikt die login opnieuw bij stap 5.

## 2. Maak een aparte map voor het nieuwe jaar

**Bij een nieuwe download van GitHub** pak je het zipbestand uit. Geef de map waarin `handleiding.md` staat de naam van het nieuwe werkjaar, bijvoorbeeld `Mtech+ 2027`. De invoermappen staan al klaar. Laat de lege bestanden `.gitkeep` staan en ga verder met stap 3.

**Als je vertrekt van de map van vorig jaar**, volg je deze stappen.

1. Sluit Excel en sluit de oude notebooks in VS Code.
2. Open Verkenner met **Windows+E**. Maak naast de vorige projectmap een nieuwe map, bijvoorbeeld `Mtech+ 2027`. Bewaar de map van vorig jaar volledig.
3. Kopieer de map `notebooks` en de bestanden `README.md`, `requirements.txt`, `handleiding.md`, `data_quality_register.md` en `.gitignore` naar de nieuwe map.
4. Maak in de jaarmap drie lege mappen aan met de namen `bronbestanden`, `kbo_zip` en `nis code`. Let op de spatie in `nis code`.
5. Open `bronbestanden` en maak daarin de twee submappen `crm` en `balans` aan.

**Zo ziet de jaarmap eruit na stap 2.** Een naam met `\` erachter is een map.

```text
Mtech+ 2027\
├── bronbestanden\
│   ├── crm\                       CRM-export (stap 3)
│   └── balans\                    NOM-lijsten (stap 4)
├── kbo_zip\                       Uitgepakte KBO-bestanden (stap 5)
├── nis code\                      bpost en Statbel (stap 6)
├── notebooks\                     Notebooks voor stap 8
├── .gitignore
├── README.md
├── requirements.txt
├── handleiding.md
└── data_quality_register.md
```

**Bij stap 8** maken de notebooks automatisch de map `resultaten` aan op hetzelfde niveau als `bronbestanden`. Laat de bronbestanden en resultaten van vorig jaar in de vorige jaarmap.

## 3. Zet de CRM-export klaar

1. Vraag Mtech+ om de volledige, originele CRM-export met de groene markeringen.
2. Plaats de export in `bronbestanden\crm`. Zorg dat het bestand precies `mtech+_werkgevers_PC.xlsx` heet. Dit is het enige Excelbestand in deze map.
3. Open het bestand in Excel. Controleer of de vier tabbladen hieronder aanwezig zijn.

| Tabblad | Wat kijk je na? |
| --- | --- |
| `organisaties` | Rij 1 bevat de kolomnamen. Elke CRM-rij heeft een `accountid`. |
| `velden_in_organisaties` | In kolom A staan vanaf rij 2 de veldnamen. De 15 gekozen velden hebben dezelfde groene celopmaak als vorig jaar. |
| `PC` | De lijst met paritaire comités is aanwezig. |
| `org-PC` | De koppeling met de organisaties via `accountid` is aanwezig. |

4. Vergelijk bij twijfel de groene velden met de lijst in het [register](data_quality_register.md). Vraag bij ontbrekende velden een volledige export. Bij een opmaakprobleem kun je de groene celopmaak van vorig jaar kopiëren met **Opmaak kopiëren/plakken**. De code herkent de effen vulkleur van het Excel-thema (Accent 6).
5. Noteer het aantal gegevensrijen van `organisaties` zonder de kopregel. Sluit Excel.

**Werknemersaantallen uit een vorige ronde.** Kopieer het gecontroleerde `resultaten\crm_ingevuld\aantalperiodes.csv` uit de vorige jaarmap ongewijzigd naar `bronbestanden\crm\aantalperiodes.csv` in de nieuwe jaarmap. Dit bestand is optioneel. Zonder dit bewijs vervangt de verwerking geen bestaand aantal. Bewaar het bestand bij de beveiligde CRM-export. Open en bewaar het niet opnieuw in Excel, zodat voorloopnullen behouden blijven.

De controle vergelijkt per veld de account-ID, het KBO-nummer en de waarde met de vorige export. Alleen een betrouwbare koppeling met beide groepen en een aantoonbaar nieuwer kwartaal kan de bestaande aantallen wijzigen. Bij een recentere CRM-bevestiging kan een lege NIS-code worden ingevuld als de adrescontrole één gemeente oplevert. Op actieve dossiers mag dan ook de bijbehorende lege gemeentenaam worden ingevuld. Bij een bevestiging in het NOM-kwartaal blijven afwijkende bestaande aantallen ook behouden. Een ontbrekende groep blijft onbekend.

## 4. Zet de NOM-lijsten klaar

1. Vraag Mtech+ om de Excelbestanden **Bijdrage per werkgever** (WG_BALANS) van hetzelfde kwartaal.
2. Zet de originele `.xlsx`-bestanden in `bronbestanden\balans`. Behoud de volledige bestandsnamen. De notebooks lezen het jaar, het kwartaal en de regio automatisch. Zo staat `_20284_Antwerpen_` voor Antwerpen in het vierde kwartaal van 2028. Je hoeft hiervoor geen code aan te passen.
3. Controleer of elke regio precies eenmaal aanwezig is. De huidige indeling telt zeven regio's.
   - Antwerpen, Hoofdstedelijk Gewest en Limburg
   - Oost-Vlaanderen en West-Vlaanderen
   - Vlaams-Brabant en Waals-Brabant
4. Open elk bestand. Controleer de tabbladen `Arbeiders` en `Bedienden`. De koppen staan op rij 6. Zoek onder meer `Ondernemingsnr.`, `Vestigingen`, `Bedrijfsnaam`, `Adres`, `Postcode`, `Gemeente`, `Taalkeuze`, `Rsz nummer`, `Nace`, `Beherend prov fonds` en `Aantal werknemers`.
5. Sluit de bestanden. Bewaar kopieën en andere kwartalen buiten deze map.

## 5. Download de volledige KBO-lijst

1. Meld je aan bij [KBO Open Data](https://kbopub.economie.fgov.be/kbo-open-data/login).
2. Download voor een actuele controle de recentste volledige lijst met `_Full.zip` in de naam. Een `Update` bevat alleen wijzigingen.
3. Klik in Verkenner met de rechtermuisknop op de zip en kies **Alles uitpakken**.
4. Kopieer de uitgepakte CSV-bestanden rechtstreeks naar `kbo_zip`. Je moet `kbo_zip\enterprise.csv` kunnen openen zonder nog een tussenmap te openen.
5. Controleer of minstens deze bestanden aanwezig zijn.

```text
enterprise.csv       establishment.csv       address.csv
denomination.csv     activity.csv            code.csv
meta.csv
```

6. Open alleen `meta.csv` met Kladblok. Noteer de datum bij `SnapshotDate`. Controleer of het een volledige levering is.

De datum bepaalt met welke situatie je vergelijkt. Een onderneming die tijdens het NOM-kwartaal bestond, kan ontbreken in een recentere KBO-lijst. Controleer de reden voor je een status wijzigt.

## 6. Download de twee lijsten voor de NIS-codes

| Waar download je de lijst? | Welke kies je? | Hoe herken je het bestand? |
| --- | --- | --- |
| [bpost](https://www.bpost.be/nl/postcodevalidatie-tool) | Download lijst met postcodes, **Per postcode**, Nederlands | `zipcodes_num_nl_2025.xls` is een voorbeeld. |
| [Statbel](https://statbel.fgov.be/nl/open-data/refnis-code-0) | De recentste REFNIS-tabel in Excel | `TU_COM_REFNIS-20250101.xlsx` is een voorbeeld. |

1. Plaats van elke lijst precies een versie in `nis code`. Behoud de originele bestandsnamen met hun eigen jaartal of datum.
2. Controleer bij bpost of `Postcode` en `Hoofdgemeente` aanwezig zijn. Zoek bij Statbel naar `CD_REFNIS` en `TX_REFNIS_NL`.
3. Sluit Excel. De notebooks zoeken eerst de hoofdgemeente bij de postcode en daarna de NIS-code van die gemeente.

## 7. Open de juiste projectmap

1. Open VS Code. Kies **File > Open Folder** en selecteer de volledige map van het nieuwe jaar.
2. Controleer links of je `bronbestanden`, `kbo_zip`, `nis code` en `notebooks` naast elkaar ziet. Werk je met OneDrive, wacht dan tot alle bestanden lokaal beschikbaar zijn.
3. Open deze handleiding in VS Code en druk op **Ctrl+Shift+V** voor de leesweergave.
4. Controleer nog eens of je de juiste jaargang open hebt. Sluit alle Excelbestanden voordat je verdergaat.
5. Open **Terminal > New Terminal** in de jaarmap met [requirements.txt](requirements.txt). Maak eenmalig per jaarmap de Python-omgeving aan en installeer de pakketten. Als je dit al via de [README](README.md) deed, ga je verder met stap 8.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 8. Voer de verwerking en de tests uit

Open links de map `notebooks`. Begin met nummer 1 uit de tabel. Volg voor elk bestand dezelfde stappen.

1. Dubbelklik op het bestand vanuit de nieuwe map. Sluit een eventueel nog geopend tabblad van vorig jaar.
2. Klik rechtsboven op **Select Kernel**. Kies **Python Environments** en daarna `.venv` uit de huidige jaarmap.
3. Klik bovenaan op **Run All** of **Alles uitvoeren**. Alle codeblokken worden nu in volgorde uitgevoerd.
4. Wacht tot het laatste blok klaar is. Bij een rode foutmelding stop je hier en kijk je onderaan bij **Hulp bij problemen**.
5. Controleer in Verkenner of het verwachte bestand van vandaag aanwezig is. Ga pas dan verder met het volgende nummer.

| Volgorde | Bestand in `notebooks` | Wat krijg je in `resultaten`? |
| --- | --- | --- |
| 1 | `schoonmaak_groene_velden.ipynb` | `crm_gecontroleerd` en `crm_ingevuld`. De NIS-controle zit hier al in. |
| 2 | `balans_invullen.ipynb` | `balans_gecontroleerd` en `balans_ingevuld` met de NOM-adressen en NIS-codes. |
| 3 | `controle_resultaten.ipynb` | `datakwaliteit` met twee Excelbestanden en twee JSON-bestanden met de cijfers voor het rapport. |
| 4 | `datakwaliteit_rapport.ipynb` | `rapport\datakwaliteit_rapport.html` met vier pagina's. |
| 5 | `testcases.ipynb` | Controle van de beslisregels en de opgeslagen CRM-bestanden. Bekijk het aantal PASS en FAIL onderaan. |

**Bij een FAIL** onderzoek je eerst het betrokken dossier en de reden in het controlebestand. Herhaal de verwerking en de tests voordat je de resultaten gebruikt.

Je hoeft geen code te typen. De extra notebook `audit_opdracht.ipynb` is alleen bedoeld voor aanvullend onderzoek. Zie stap 11.

## 9. Bekijk of print het rapport

1. Open in Verkenner de jaarmap en ga naar `resultaten\rapport`.
2. Dubbelklik op `datakwaliteit_rapport.html`. Dit bestand verschijnt na stap 8 en opent lokaal in je browser. Je hebt hiervoor geen ChatGPT of VS Code nodig.
3. Klik bovenaan achtereenvolgens op **CRM voor**, **CRM na**, **NOM voor** en **NOM na**. Bij *voor* zie je problemen in de bron. Bij *na* zie je wat er is aangepast en wat nog aandacht vraagt.
4. Wil je een pdf? Klik op **Afdrukken** en kies **Opslaan als PDF**. Kies A3 liggend, zet achtergrondafbeeldingen aan en kop- en voetteksten uit. Controleer in het afdrukvoorbeeld of alle vier de pagina's volledig zichtbaar zijn.

## 10. Controleer of alle rijen terug te vinden zijn

Gebruik de aantallen van dit jaar. De getallen hieronder zijn een rekenvoorbeeld uit de uitvoering van 30 december 2026.

### CRM

1. Open `resultaten\crm_gecontroleerd\mtech+_werkgevers_PC_gecontroleerd.xlsx` en kies onderaan het tabblad `controle`.
2. Vergelijk de datums en het kwartaal met de bestanden die je hebt klaargezet. Vergelijk het aantal invoerrijen met je telling uit stap 3.
3. Controleer beide sommen. De tabbladen `koppeltabel` en `nis_open` zijn samen een uitsplitsing van `organisaties`.

| Controle | Voorbeeld |
| --- | --- |
| Bron = `organisaties` + `uitzonderingen` | 9.454 = 8.399 + 1.055 |
| `organisaties` = `koppeltabel` + `nis_open` | 8.399 = 8.196 + 203 |

4. Controleer of **dubbele accountid in de koppeltabel** en **NIS-codes buiten de geldige REFNIS-lijst** beide op nul staan.
5. Open `uitzonderingen` en filter op `reden` en `in_wg_balans`. Open daarna `nis_open` en filter op `nis_status`. Gebruik in Excel **Gegevens > Filter** als er nog geen pijltjes boven de kolommen staan.
6. Bekijk in `organisaties` de kolommen `adres_bron` en `nis_status`. Een ingevulde code uit een oud adres of meerdere mogelijke gemeenten vraagt nog controle.
7. Bekijk `kbo_herstel` voor de oorspronkelijke waarde, het nummer met voorloopnul en eventuele andere CRM-rijen met dat nummer. Controleer `nom_zonder_crm` voordat je een nieuw dossier aanmaakt. De verwerking voegt zelf geen dossiers samen of toe.
8. Filter `organisaties` op `statecodename` en lees `nis_beslissing` en `nis_waarschuwing` naast `beslissing`, `reden_beslissing` en `gewijzigde_velden`. De KBO-lijst bepaalt of de onderneming bestaat. Bij `in_kbo` = `ja` kan dezelfde onderneming een actief en een inactief CRM-dossier hebben. Op de inactieve rij mag alleen de lege NIS-code worden aangevuld als de gemeente van de vestiging betrouwbaar is vastgesteld. De status en de werknemersaantallen blijven daar ongewijzigd. Bij **Deels aangevuld, rest controleren** zie je in `gewijzigde_velden` welke gegevens zijn bevestigd. Een probleem met de aantallen blokkeert een apart bevestigd adres, een activiteit of een fonds niet. Neem deze rijen mee in de opvolging. Controleer bij **Automatisch actualiseren** de vorige en nieuwe kwartalen voor de drie aantallen.
9. In `crm_controle_resultaten.xlsx` toont `crm_deel6_nis_per_status` de aantallen per status. In dit voorbeeld zijn alle 7.751 zekere codes ingevuld, verdeeld over 4.874 actieve en 2.877 inactieve dossiers. Een bestaande code of interne koppeling blijft behouden.
10. Bekijk in `audit_opvolging.xlsx` na de extra controle uit stap 11 de tabbladen `NIS met waarschuwing` en `NIS nakijken`. Het eerste bevat ingevulde codes met een aandachtspunt bij de koppeling. Filter bijvoorbeeld op een afwijkend adres. Het tweede bevat lege codes waarbij de gevonden adressen verschillende gemeenten opleveren, alleen een oude postcode bekend is of een voorstel ontbreekt.
11. Controleer `crm_deel6_nulverschil` in `crm_controle_resultaten.xlsx`. In het blad `Nulverschillen` van de opvolglijst staan de actieve dossiers waarin één bron nul en de andere een positief aantal vermeldt. Kijk in `nulverschil` om welke groep of welk totaal het gaat. Vergelijk werkplaats en kwartaal. Behandel een lege groep als onbekend.
12. Controleer `Fonds bij nul` voor de ingevulde fondsen. Een expliciete nul sluit een fonds niet uit. De NOM-vermelding, de vertaling naar een CRM-fondsnaam en de interne ID moeten eenduidig zijn. Bekijk `Fondskeuze` voor alternatieve fondsnamen, `NACE zonder ID` voor bevestigde codes zonder CRM-koppeling en `RSZ open` voor niet overgenomen RSZ-voorstellen. Deze bladen kunnen dezelfde dossiers bevatten.

In het CRM-werkbestand betekent **rood** een ontbrekend of ongeldig KBO-nummer en **oranje** een nummer dat ontbreekt in de KBO-lijst. **Geel** wijst op een oud, onbevestigd adres en **blauw** op meerdere mogelijke adressen.

### NOM

1. Open `resultaten\datakwaliteit\nom_controle_resultaten.xlsx`. Kijk in `bronnen` of de datums kloppen. Controleer in `per_provincie` of je elke regio herkent.
2. Vergelijk `overzicht_rijen` met `stap12_zonder_kleur`. Tel alle rijen van `Arbeiders` en `Bedienden` uit de ingevulde regiobestanden en de afzonderlijke uitzonderingen precies eenmaal mee.
3. Controleer in `stap10_nis_resultaat` of er lege of ongeldige codes zijn. Bekijk in `stap10_nis_zekerheid` voor hoeveel rijen de werkplaats is bevestigd.

| Controle | Voorbeeld |
| --- | --- |
| Bron = behouden in de regio's + apart gezet | 7.101 = 7.049 + 52 |
| Behouden = een bevestigde werkplaats + meerdere mogelijke werkplaatsen + onbevestigd | 7.049 = 6.588 + 333 + 128 |

4. Open bij twijfel het bijbehorende bestand in `resultaten\balans_gecontroleerd`. Kijk naar `Vestigingen`, `Adres` en `Meerdere adressen`. Een postcode kan al een NIS-code opleveren terwijl het straatadres nog ontbreekt.

In de NOM-werkbestanden betekent **geel** dat een ontbrekende waarde is aangevuld. **Rood** kan wijzen op een waarschuwing, een fout of een waarde die al is vervangen. Vergelijk die cel met de oorspronkelijke NOM-lijst.

**Stop bij een verschil in de sommen, een verkeerde bron of een ontbrekende regio.** Zoek eerst uit waar het verschil vandaan komt. Een openstaande adresvraag mag in het register blijven staan.

## 11. Werk het datakwaliteitsregister bij

1. Open in `resultaten\datakwaliteit` de bestanden `crm_controle_resultaten.xlsx` en `nom_controle_resultaten.xlsx`. Bij `inhoud` vind je de lijst met tabbladen.
2. Open [data_quality_register.md](data_quality_register.md) in VS Code. Pas de tekst aan in het bewerkingsvenster. Het register wordt **handmatig** bijgewerkt.
3. Vul de nieuwe datum, bronnen, aantallen en openstaande acties in. Volg de tabel onder **Jaarlijks bijwerken** in het register. Behoud de DQ-nummers, zodat je de jaren kunt vergelijken.
4. Om de opvolglijst met onder meer nulverschillen en open keuzes te vernieuwen kun je na de tests ook `audit_opdracht.ipynb` uitvoeren. Sluit eerst Excel. De uitkomst staat in `resultaten\datakwaliteit\audit_opvolging.xlsx`.
5. Druk op **Ctrl+S** om op te slaan. Bekijk de opmaak met **Ctrl+Shift+V**.

## 12. Bewaar en bezorg de juiste bestanden

Alle mappen in deze tabel staan onder `resultaten`.

| Wat heb je nodig? | Welk bestand gebruik je? |
| --- | --- |
| CRM met ingevulde waarden | `crm_ingevuld\mtech+_werkgevers_PC.xlsx`. Dit heeft dezelfde naam als de bron. Controleer de map. |
| Bewijs per aantal voor de volgende ronde | `crm_ingevuld\aantalperiodes.csv` met de aantallen en het bevestigde kwartaal per veld. Een lege periode betekent dat het kwartaal onbekend is. |
| CRM-rijen die apart staan | `crm_ingevuld\mtech+_werkgevers_PC_niet_actief_of_ongeldig.xlsx` |
| NOM met ingevulde adressen en NIS-codes | De regiobestanden in `balans_ingevuld`. Meerdere waarden staan in dezelfde cel, gescheiden door een verticale streep. |
| NOM-rijen die apart staan | Het bestand dat eindigt op `_niet_meer_actief.xlsx` in `balans_ingevuld` |
| Onderzoek van een individuele rij | De werkbestanden met kleuren in `crm_gecontroleerd` en `balans_gecontroleerd` |
| Overzicht voor de bespreking | Het HTML-rapport of de pdf en het bijgewerkte register uit de jaarmap |

In het ingevulde CRM-bestand staat de NIS-code in `mt_niscodeidname`. De interne verwijzing `mt_niscodeid` blijft in de huidige export leeg. Spreek met de CRM-beheerder af hoe die verwijzing bij een import wordt gelegd.

- [ ] De datums, regio's en aantallen kloppen. Alle vier de rapportpagina's openen.
- [ ] De uitzonderingen zijn bewaard en er is afgesproken wie de openstaande punten opvolgt.
- [ ] De volledige jaarmap is bewaard op een beveiligde locatie. Alleen bevoegde personen ontvangen de detailbestanden.

Volgend jaar begin je opnieuw bij stap 2.

## Hulp bij problemen

| Wat zie je? | Wat doe je? |
| --- | --- |
| Windows herkent `python` niet. | Sluit VS Code en open het opnieuw. Probeer `py --version`. Als dat werkt, gebruik in stap 7 `py -m venv .venv` als eerste opdracht. |
| Geen kernel of `ModuleNotFoundError` | Controleer de extensies uit stap 1. Kies de omgeving `.venv` bij **Select Kernel** en herhaal de installatie van de pakketten uit stap 7. |
| Bestand ontbreekt of `FileNotFoundError` | Open de volledige jaarmap. Controleer namen, spaties, dubbele extensies en eventuele tussenmappen in `kbo_zip`. |
| `PermissionError` of een bestand begint met `~$` | Sluit Excel, wacht tot de synchronisatie klaar is en voer de betrokken notebook opnieuw uit. |
| Je ziet minder of meer dan 15 groene kolommen. | Controleer `velden_in_organisaties` en de groene celopmaak met de lijst in het register. Controleer of de opdracht gewijzigd is. |
| De notebook meldt een ongeldige NOM-bestandsnaam of verschillende periodes. | Controleer in `bronbestanden\balans` of alle bestanden van hetzelfde jaar en kwartaal zijn. Gebruik de originele bestandsnamen met vier cijfers voor het jaar, een kwartaal van 1 tot 4 en daarna de regio. Bewaar andere leveringen buiten deze map. |
| Een bron, kolomindeling, gemeentefusie of NACE-versie is gewijzigd. | Laat de koppelingen controleren. De huidige NACE-regels gebruiken NACE-BEL 2025. Controleer bij nieuwe fusies een paar gewijzigde gemeenten. |
| Het rapport toont oude cijfers. | Controleer de jaarmap en wijzigingsdatum van de twee JSON-bestanden en de HTML. Na een fout kan het oude rapport blijven staan. Herstel de fout, maak het rapport opnieuw en druk in de browser op **Ctrl+F5**. |

**Opnieuw uitvoeren**. Na een gewijzigde bron voer je de vier verwerkingsnotebooks en de tests opnieuw uit. Ging alleen de rapportopmaak mis en zijn beide JSON-bestanden actueel, dan volstaat nummer 4. Bij een fout halverwege kies je **Restart Kernel** en daarna **Run All** voor de betrokken notebook. Voer vervolgens de resterende notebooks uit. Bewaar handmatige opmerkingen buiten de gegenereerde Excelbestanden, want die worden bij een nieuwe uitvoering overschreven.
