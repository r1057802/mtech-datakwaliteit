# Mtech+ | Datakwaliteit van CRM en NOM

Dit project helpt Mtech+ jaarlijks de werkgeversgegevens in het CRM en de regionale NOM-lijsten te controleren. Het vergelijkt de werkplaatsen met de Kruispuntbank van Ondernemingen (KBO) en koppelt postcodes via bpost en Statbel aan officiële gemeentecodes (NIS).

De notebooks maken nieuwe Excelbestanden en een HTML-rapport. De originele bestanden blijven bewaard. Er is geen rechtstreekse verbinding met het CRM.

**[HTML-poster](resultaten/rapport/datakwaliteit_rapport.html)** · **[Datakwaliteitsregister](data_quality_register.md)** · **[Jaarlijkse handleiding](handleiding.md)** · **[Trajectverslag (PDF)](resultaten/rapport/trajectverslag.pdf)**

## Resultaten bekijken

Download de HTML-poster en open het bestand in je browser. Met de vier tabbladen vergelijk je CRM en NOM vóór en na de verwerking. Hiervoor heb je geen Python of bronbestanden nodig.

De controle van 30 december 2026 gebruikte de NOM-lijsten van het derde kwartaal van 2025 en de KBO-export van 4 december 2026.

| Bron | Oorspronkelijke rijen | Apart voor KBO-controle | In hoofdbestand | Met ingevulde NIS-code |
| --- | ---: | ---: | ---: | ---: |
| CRM | 9.454 | 1.055 | 8.399 | 7.751 |
| NOM | 7.101 | 52 | 7.049 | 7.049 |

De tellingen gaan over rijen. Eén werkgever kan meerdere werkplaatsen of CRM-dossiers hebben. Bij 4.392 ingevulde CRM-codes vraagt de koppeling met het dossier nog controle. Bekijk daarvoor `nis_waarschuwing` in het lokale controlebestand.

## Zelf starten op Windows

Download het project via **Code → Download ZIP** op GitHub en pak het uit, of gebruik een bestaande clone. Open de map met deze README in VS Code. Installeer de extensies **Python** en **Jupyter** van Microsoft.

Open **Terminal → New Terminal** en voer in PowerShell de volgende opdrachten uit. De gebruikte pakketversies staan in [requirements.txt](requirements.txt).

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Het project is getest met Python 3.13. Kies in elke notebook via **Select Kernel → Python Environments** de omgeving `.venv`.

**Testen zonder bronbestanden** kan in [testcases.ipynb](notebooks/testcases.ipynb). Voer de eerste twee codeblokken uit tot en met het einde van deel 1. Je ziet dan de resultaten van 91 ingebouwde voorbeelden. Deel 2 vergelijkt de echte Excelbestanden en vereist een lokale verwerking.

## Welke bestanden voeg je lokaal toe?

Gebruik de vier invoermappen die al in de repository staan. De bestanden `.gitkeep` houden de lege mappen in Git. Laat ze staan en sluit Excel voor je de notebooks start.

| Map | Bestanden | Herkomst |
| --- | --- | --- |
| `bronbestanden/crm/` | Eén originele export met de naam `mtech+_werkgevers_PC.xlsx`, inclusief de groene markeringen. | Mtech+ |
| `bronbestanden/balans/` | Zeven regionale `WG_BALANS_*.xlsx`-bestanden van hetzelfde kwartaal. Behoud de originele namen en de tabbladen `Arbeiders` en `Bedienden`. | Mtech+ |
| `kbo_zip/` | Pak de volledige KBO-export hier uit. Zet `enterprise.csv`, `establishment.csv`, `address.csv`, `denomination.csv`, `activity.csv`, `code.csv` en `meta.csv` rechtstreeks in de map. | [KBO Open Data](https://kbopub.economie.fgov.be/kbo-open-data/login) |
| `nis code/` | Eén Nederlandse postcodelijst, bijvoorbeeld `zipcodes_num_nl_2025.xls`. | [bpost](https://www.bpost.be/nl/postcodevalidatie-tool) |
| `nis code/` | Eén REFNIS-tabel, bijvoorbeeld `TU_COM_REFNIS-20250101.xlsx`. | [Statbel](https://statbel.fgov.be/nl/open-data/refnis-code-0) |

**Bij een volgende jaarcontrole** kun je het gecontroleerde bestand `resultaten/crm_ingevuld/aantalperiodes.csv` uit de vorige ronde kopiëren naar `bronbestanden/crm/aantalperiodes.csv`. Zonder die historiek blijven afwijkende bestaande werknemersaantallen behouden.

## Notebooks uitvoeren

Kies per notebook **Run All** en wacht tot alle cellen klaar zijn. Stop bij een fout. De gedeelde CRM-regels staan in [crm_regels.py](notebooks/crm_regels.py).

| Stap | Notebook | Uitkomst onder `resultaten/` |
| --- | --- | --- |
| 1 | [CRM controleren en aanvullen](notebooks/schoonmaak_groene_velden.ipynb) | `crm_gecontroleerd/` met de beslissingen per dossier en `crm_ingevuld/` met de export en uitzonderingen. |
| 2 | [NOM-lijsten verwerken](notebooks/balans_invullen.ipynb) | `balans_gecontroleerd/` en `balans_ingevuld/` met vestigingen, adressen en NIS-codes. |
| 3 | [Resultaten narekenen](notebooks/controle_resultaten.ipynb) | `datakwaliteit/` met Excel- en JSON-tabellen voor CRM en NOM. |
| 4 | [HTML-poster maken](notebooks/datakwaliteit_rapport.ipynb) | `rapport/datakwaliteit_rapport.html` wordt vernieuwd met de cijfers uit stap 3. |
| 5 | [Beslisregels en bestanden testen](notebooks/testcases.ipynb) | De notebook toont per controle **PASS** of **FAIL**. Onderzoek elke fout vóór gebruik van de export. |
| Optioneel | [Dossiers voor opvolging verzamelen](notebooks/audit_opdracht.ipynb) | `datakwaliteit/audit_opvolging.xlsx` met onder meer nulverschillen, fondsopties en openstaande NIS- en NACE-vragen. |

Bij de gedocumenteerde uitvoering slaagden 91 voorbeeldtests en 38 bestandscontroles. De [handleiding](handleiding.md) beschrijft ook hoe je de aantallen narekent en het register bijwerkt.

## Wat mag naar GitHub?

De repository bevat de code, documentatie, lege invoermappen en twee rapportbestanden. [De Git-regels](.gitignore) houden de invoerbestanden, lokale Python-omgeving, detailbestanden en opvolglijsten buiten Git.

Controleer vóór een commit ook de opgeslagen uitvoer van de notebooks en de vernieuwde HTML-poster. Git kan gegevens die in een notebook of rapport staan niet afzonderlijk uitsluiten. Wis uitvoer met dossiergegevens en controleer met `git diff --cached --name-only` welke bestanden klaarstaan.
