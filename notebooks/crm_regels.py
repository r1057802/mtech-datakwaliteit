"""Beslisregels voor de CRM-export en de bijbehorende testnotebook."""
import calendar
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
import re
import unicodedata


AUTOMATISCH = "Automatisch aanvullen"
CONTROLE = "Manueel controleren"
BEHOUDEN = "Behouden"
AANTALLEN = ("mt_numberworkers", "mt_numberclerks", "mt_numberemployees")
NIS = "mt_niscodeidname"
DEELS = "Deels aangevuld, rest controleren"
ACTUALISEREN = "Automatisch actualiseren"


def tekst(waarde):
    return "" if waarde is None else str(waarde).strip()


def kwartaal_einde(kwartaal):
    match = re.fullmatch(r"(\d{4})-K([1-4])", kwartaal)
    if not match:
        raise ValueError(f"Ongeldig NOM-kwartaal {kwartaal!r}")
    jaar, nr = map(int, match.groups())
    maand = nr * 3
    return date(jaar, maand, calendar.monthrange(jaar, maand)[1])


def bevestigingsdatum(waarde):
    if isinstance(waarde, datetime):
        return waarde.date()
    if isinstance(waarde, date):
        return waarde
    for formaat in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(tekst(waarde).split(" ")[0], formaat).date()
        except ValueError:
            continue
    raise ValueError("Onleesbare CRM-bevestigingsdatum")


def aantal(waarde):
    """Nul is een geldig aantal. Leeg, negatief en niet-geheel blijven onbekend."""
    try:
        getal = Decimal(tekst(waarde).replace(",", "."))
    except InvalidOperation:
        return None
    if getal.is_finite() and getal >= 0 and getal == getal.to_integral_value():
        return int(getal)
    return None


def nom_aantallen(arbeiders, bedienden):
    a, b = aantal(arbeiders), aantal(bedienden)
    return a, b, a + b if a is not None and b is not None else None


def naam_volledig(waarde):
    naam = unicodedata.normalize("NFKD", tekst(waarde).lower())
    return re.sub(r"[^a-z0-9]", "", naam)


def plaats_in_naam(naam):
    return naam_volledig(" ".join(re.findall(r"\(([^)]*)\)", tekst(naam))))


def voorloopnul(nummer):
    """Geef alleen een kandidaat voor een negencijferig nummer met juist controlegetal."""
    if re.fullmatch(r"[0-9]{9}", nummer) and 97 - int(nummer[:-2]) % 97 == int(nummer[-2:]):
        return "0" + nummer
    return ""


def kbo_controle(crm_nummers, kbo, nom):
    """Normaliseer voor de vergelijking. Een herstelde sleutel mag geen dossiers samenvoegen."""
    bestaand = set(crm_nummers)
    kandidaten = {n: voorloopnul(n) for n in bestaand if voorloopnul(n)}
    hersteld = {n: k for n, k in kandidaten.items() if k in kbo}
    ontbrekend = (set(nom) & set(kbo)) - bestaand - set(hersteld.values())
    return hersteld, sorted(ontbrekend)


def open_vestigingen(rest):
    """Het Excel- en JSON-rapport verwachten beide uitkomsten, ook als er geen rest is."""
    import pandas as pd
    kolommen = pd.MultiIndex.from_product([
        ["Rijen", "Bedrijven"],
        ["Nog fout (rood, geen vervanger)", "Nog leeg (ongekend of plaatshouder)"],
    ])
    tabel = (rest.groupby(["waarom_rest", "eind_vest"])
             .agg(Rijen=("kbo", "size"), Bedrijven=("kbo", "nunique"))
             .unstack(fill_value=0).reindex(columns=kolommen, fill_value=0))
    tabel.index.name = "Waarom niet in te vullen"
    if tabel.iloc[:, :2].to_numpy().sum() != len(rest):
        raise ValueError("Onbekende categorie bij de open vestigingen")
    return tabel


def kies_balansrecord(records, naam, adressen):
    """De mogelijke records zijn al beperkt tot hetzelfde KBO-nummer."""
    records = list(records)
    if not records:
        return None, "niet in balans"
    sleutel = naam_volledig(naam)
    op_naam = [r for r in records if sleutel and naam_volledig(r["naam"]) == sleutel]
    op_adres = [r for r in records if r["adres_sleutels"] & adressen]
    if len(op_naam) == 1:
        if op_adres and op_naam[0] not in op_adres:
            return None, "naam en adres wijzen naar andere balansvermeldingen"
        return op_naam[0], "naam"
    if len(op_adres) == 1:
        return op_adres[0], "adres"
    if len(records) != 1:
        return None, "meerdere balansvermeldingen - niet toe te wijzen"
    crm, nom = plaats_in_naam(naam), plaats_in_naam(records[0]["naam"])
    if crm and nom and crm != nom:
        return None, "andere vestiging in balans"
    return records[0], "enige balansvermelding van dit KBO-nummer"


def kwartaal(datum):
    return f"{datum.year}-K{(datum.month - 1) // 3 + 1}"


def vorige_periodes(historiek, bron, kbo):
    """Een oude periode geldt alleen voor dezelfde onderneming en dezelfde waarden."""
    if not historiek or historiek.get("kbo_schoon") != kbo:
        return {}
    return {k: tekst(historiek.get(k + "_periode")) for k in AANTALLEN
            if aantal(bron.get(k)) is not None and aantal(bron[k]) == aantal(historiek.get(k))}


def nieuwer_dan_crm(bron, periodes, peildatum):
    """Geen vervanging op basis van alleen een algemene bevestigingsdatum."""
    try:
        bevestiging = bron.get("mt_datelastconfirm")
        if tekst(bevestiging) and bevestigingsdatum(bevestiging) >= peildatum.replace(
                month=peildatum.month - 2, day=1):
            return False
        return all(kwartaal_einde(periodes.get(k, "")) < peildatum
                   for k in AANTALLEN if tekst(bron.get(k)))
    except ValueError:
        return False


ZEKERE_GEMEENTEN = {"zeker", "zeker (alle kandidaatadressen in dezelfde gemeente)"}


def nis_waarschuwing(rij, bron, peildatum):
    """Signaleer twijfel over de koppeling. Deze controles blijven gelden voor de overige velden."""
    def veld(k):
        return tekst(rij.get(k))

    if veld("in_kbo") != "ja":
        return "Ondernemingsnummer niet bevestigd door de KBO-lijst"
    if bron.get("statecodename") not in {"Actief", "Inactief"}:
        return "Onbekende CRM-status"
    # Een inactief dossier zegt niets over het bestaan van de onderneming.
    # Een aparte KBO-waarschuwing of twijfel over de identiteit blijft wel relevant.
    status = veld("status_check")
    alleen_status = (bron.get("statecodename") == "Inactief"
                     and status == "CRM inactief, maar actief in KBO en in balans - nakijken")
    if (not status or "let op" in status or ("nakijken" in status and not alleen_status)
            or "nakijken" in veld("rsz_check")
            or not veld("naam_check").startswith("gelijk")):
        return "Naam of status onvoldoende bevestigd"
    try:
        if tekst(bron.get("mt_datelastconfirm")) and bevestigingsdatum(bron["mt_datelastconfirm"]) > peildatum:
            return "Recentere CRM-bevestiging"
    except ValueError:
        return "Onleesbare CRM-bevestigingsdatum"
    if not (veld("nis_status").startswith("zeker") and re.fullmatch(r"[0-9]{5}", veld("nis_code"))
            and veld("vestigingsnummer") and veld("kbo_adres")):
        return "Geen eenduidige gemeente uit een KBO-vestiging"
    if veld("extra_controle") or veld("provincie_check") not in {"gelijk", "CRM leeg"}:
        return "Afwijkend adres of provincie"
    if veld("postcode_check") not in {"gelijk", "CRM leeg - aangevuld uit KBO", "meerdere adressen"}:
        return "Postcode onvoldoende bevestigd"
    if veld("postcode_check") == "meerdere adressen" and tekst(bron.get("address1_postalcode")):
        pc = re.search(r"\b[0-9]{4}\b", tekst(bron["address1_postalcode"]))
        if not pc or pc.group() not in veld("kbo_postcode").split(" | "):
            return "Postcode past niet bij de kandidaatadressen"
    if veld("postcode_check").startswith("CRM leeg") and tekst(bron.get("address1_postalcode")):
        return "Onleesbare CRM-postcode"
    if any(s in veld("nom_controle") for s in ("Verschillende plaatsvermeldingen",
                                              "Alleen het KBO-nummer", "CRM-adres past niet")):
        return "Naam of adres van de werkplaats wijkt af"
    if veld("adres_bron") not in {"balans (KBO bevestigt)", "KBO (niet in balans)",
                                 "balans", "meerdere adressen - handmatig kiezen"}:
        return "Geen bevestigde adresbron"
    # Zonder passende NOM-rij of bij een keuze uit vestigingen moet het CRM-adres zelf passen.
    straat = tekst(bron.get("address1_line1"))
    if straat:
        def straatcode(s):
            # Huisnummer 123 is geen huisnummer 1 met bus 23.
            # KBO vermeldt soms de deelgemeente achter de straat, bv. WERFWEG(KOR) 1.
            if veld("postcode_check") == "gelijk":
                s = re.sub(r"\([A-Za-z.]{1,8}\)(?=\s+\d)", "", s)
            s = re.sub(r"(?<=\d)\s*[-–]\s*(?=\d)", " tot ", s)
            s = re.sub(r"(?<=\d)\s*/\s*(?=\w)", " bus ", s)
            return naam_volledig(re.sub(r"\b(boite|boîte|bte|box)\b", "bus", s, flags=re.I))
        if straatcode(straat) not in {straatcode(a) for a in veld("kbo_adres").split("|")}:
            return "CRM-straat of huisnummer wijkt af van KBO"
    elif veld("adres_bron") not in {"balans (KBO bevestigt)", "meerdere adressen - handmatig kiezen"}:
        return "Geen CRM-adres ter bevestiging"
    if veld("balans_koppeling") not in {"naam", "adres", "enige balansvermelding van dit KBO-nummer",
                                       "niet in balans"} and "gedeeld" not in veld("balans_koppeling"):
        return "Onzekere vestigingskeuze"
    if veld("balans_koppeling") == "niet in balans" and veld("adres_bron") != "KBO (niet in balans)":
        return "Geen passende KBO- of NOM-koppeling"
    if not straat and "gedeeld" in (veld("nom_controle") + veld("balans_koppeling")):
        return "Gedeelde vermelding zonder eigen CRM-adres"
    return ""


def nis_besluit(rij, bron):
    """Een eenduidige gemeentecode uit de adrescontrole mag zelfstandig worden ingevuld."""
    if tekst(bron.get(NIS)) or tekst(bron.get("mt_niscodeid")):
        return "Bestaande NIS-code of interne koppeling behouden"
    if tekst(rij.get("in_kbo")) != "ja":
        return "Ondernemingsnummer niet bevestigd door de KBO-lijst"
    status = tekst(rij.get("nis_status"))
    if status not in ZEKERE_GEMEENTEN:
        return status or "Geen bevestigde gemeente"
    if not re.fullmatch(r"[0-9]{5}", tekst(rij.get("nis_code"))):
        return "Geen enkele geldige NIS-code"
    if not tekst(rij.get("vestigingsnummer")) or not tekst(rij.get("kbo_adres")):
        return "Vestigingsnummer of adres ontbreekt"
    return "NIS aanvullen"


def _overige_velden(rij, bron, voorstellen, peildatum, periodes):
    """Geef beslissing, reden en de enige velden die naar Excel mogen.

    De gecontroleerde rij bevat aanwijzingen uit KBO en NOM. Bron bevat
    de oorspronkelijke Excelwaarden, inclusief de bevestigingsdatum.
    """
    def veld(k):
        return tekst(rij.get(k))

    redenen = []
    koppeling = veld("balans_koppeling")
    match = koppeling.split(";")[0] in {"naam", "adres", "enige balansvermelding van dit KBO-nummer"}
    if not match and koppeling != "niet in balans":
        redenen.append(koppeling or "Koppeling ontbreekt")
    if "gedeeld" in koppeling:
        redenen.append("Gedeelde NOM-vermelding")
    if veld("nom_controle"):
        redenen.append(veld("nom_controle"))
    if veld("meerdere_vestigingen") == "ja" or veld("meerdere_adressen") or "|" in veld("kbo_adres"):
        redenen.append("Meerdere mogelijke vestigingen of adressen")
    if (veld("extra_controle")
            or veld("postcode_check").startswith(("andere gemeente", "zelfde gemeente, andere"))
            or veld("provincie_check").startswith("verschilt")):
        redenen.append("Afwijkend adres, postcode of provincie")
    for k in ("naam_check", "rsz_check", "nace_check", "fonds_check", "status_check", "aantal_check"):
        melding = veld(k)
        if k == "aantal_check" and melding.startswith("verschilt:"):
            continue  # hieronder numeriek toetsen aan de gedateerde CRM-waarden
        if "nakijken" in melding.lower() or "let op" in melding or melding.startswith(
            ("verschilt", "ongeldig", "niet te bevestigen", "CRM leeg - meerdere")
        ):
            redenen.append(f"{k} – {melding}")
    bestaand = [aantal(bron.get(k)) for k in AANTALLEN]
    if None not in bestaand and bestaand[0] + bestaand[1] != bestaand[2]:
        redenen.append("Som van arbeiders en bedienden wijkt af van het CRM-totaal")
    if not match and not redenen:
        return BEHOUDEN, "Geen NOM-match", {}
    actief = tekst(bron.get("statecodename")) == "Actief"
    if not actief:
        redenen.append("CRM-rij niet actief")
    datum = bron.get("mt_datelastconfirm")
    if tekst(datum):
        try:
            if bevestigingsdatum(datum) > peildatum:
                redenen.append(f"CRM bevestigd na {peildatum:%d-%m-%Y}")
        except ValueError:
            redenen.append("Onleesbare CRM-bevestigingsdatum")
    if not match:
        redenen.append("Geen unieke NOM-match")
        return CONTROLE, " | ".join(redenen), {}

    if not veld("naam_check").startswith("gelijk") and "nakijken" not in veld("naam_check"):
        redenen.append("Naam niet eenduidig bevestigd door KBO")
    if veld("nis_status") != "zeker" or not veld("vestigingsnummer"):
        redenen.append("Werkplaats niet eenduidig bevestigd")
    if actief and not veld("status_check").startswith("klopt: actief in KBO en in balans"):
        redenen.append("Actieve status niet bevestigd")
    groepen = nom_aantallen(rij.get("arbeiders_balans"), rij.get("bedienden_balans"))
    afwijkend = any(tekst(bron.get(k)) and aantal(bron[k]) != v for k, v in zip(AANTALLEN, groepen))
    if groepen[2] is None:
        redenen.append("Onvolledige NOM-aantallen")
    elif any(tekst(bron.get(k)) and aantal(bron[k]) is None for k in AANTALLEN):
        redenen.append("Ongeldig aantal in CRM")
    elif any(tekst(p) and (not re.fullmatch(r"[1-9][0-9]{3}-K[1-4]", tekst(p))
                           or tekst(p) > kwartaal(peildatum)) for p in periodes.values()):
        redenen.append("Recentere of ongeldige CRM-periode")
    elif afwijkend and not nieuwer_dan_crm(bron, periodes, peildatum):
        redenen.append("Aantallen verschillen, NOM niet aantoonbaar recenter")
    if not redenen and (veld("adres_bron") or veld("nis_code")):
        # Ook bij een al ingevulde NIS-code moet de werkplaats zelf passen.
        twijfel = nis_waarschuwing(rij, bron, peildatum)
        if twijfel:
            redenen.append(twijfel)
    if redenen:
        return CONTROLE, " | ".join(redenen), {}

    # Eén geheel voor de drie aantallen. Ook een expliciete nul blijft staan.
    plan = {k: v for k, v in voorstellen.items() if not tekst(bron.get(k)) and tekst(v)}
    plan.update({k: v for k, v in zip(AANTALLEN, groepen) if aantal(bron.get(k)) != v})
    if afwijkend:
        return ACTUALISEREN, f"Nieuwere NOM-aantallen uit {kwartaal(peildatum)}", plan
    if not plan:
        return BEHOUDEN, "Geen veilige aanvulling nodig of beschikbaar", {}
    return AUTOMATISCH, "Unieke match via " + koppeling + ". Aangevuld – " + ", ".join(plan), plan


STAD = "address1_city"
STRAAT = "address1_line1"
POSTCODE = "address1_postalcode"
PROVINCIE = "mt_provinceidname"
NACE = "mt_nacecodeidname"
FONDSEN = {
    "mt_managementorganizationworkeridname": ("arbeiders", "arbeiders_balans"),
    "mt_managementorganizationclerkidname": ("bedienden", "bedienden_balans"),
}


def nulverschil(rij, bron):
    """Noteer beide richtingen. Een ontbrekend of ongeldig getal is geen nul."""
    meldingen = []
    for k, veld, label in zip(AANTALLEN, ("arbeiders_balans", "bedienden_balans", "werknemers_balans"),
                               ("Arbeiders", "Bedienden", "Totaal"), strict=True):
        crm, nom = aantal(bron.get(k)), aantal(rij.get(veld))
        if crm is not None and nom is not None and (crm == 0) != (nom == 0):
            meldingen.append(f"{label} CRM {crm}, NOM {nom}")
    return " | ".join(meldingen)


def veldplan(rij, bron, voorstellen, peildatum, bewijs):
    """Beoordeel lege velden op hun eigen bronnen. Aantallen en RSZ lopen apart."""
    plan, redenen = {}, []
    if bron.get("statecodename") != "Actief" or rij.get("in_kbo") != "ja":
        return plan, redenen
    code = tekst(rij.get("nis_code"))
    if (rij.get("nis_status") not in ZEKERE_GEMEENTEN or not bewijs.get("gemeente")
            or not tekst(rij.get("vestigingsnummer")) or not tekst(rij.get("kbo_adres"))
            or not re.fullmatch(r"[0-9]{5}", code)
            or tekst(bron.get(NIS)) not in ("", code)
            or (tekst(bron.get("mt_niscodeid")) and not tekst(bron.get(NIS)))):
        return plan, redenen

    def voeg_toe(k, reden, met_id=False):
        waarde = voorstellen.get(k)
        if tekst(bron.get(k)) or not tekst(waarde) or "|" in tekst(waarde):
            return
        if met_id:
            idkol = k.removesuffix("name")
            nieuw = tekst(voorstellen.get(idkol))
            if not nieuw or tekst(bron.get(idkol)) not in ("", nieuw):
                return
            if not tekst(bron.get(idkol)):
                plan[idkol] = nieuw
        plan[k] = waarde
        redenen.append(reden)

    # De officiële gemeentenaam hoort bij dezelfde code, ook bij meerdere adressen.
    if voorstellen.get(STAD) == bewijs["gemeente"] == rij.get("kbo_gemeente"):
        voeg_toe(STAD, "Gemeente uit REFNIS bij de zekere NIS-code")
    if nis_waarschuwing(rij, bron, peildatum):
        return plan, redenen
    if (bewijs.get("provincie") and voorstellen.get(PROVINCIE) == bewijs["provincie"]
            and rij.get("postcode_check") == "gelijk"):
        voeg_toe(PROVINCIE, "Provincie uit de overeenkomende postcode en CRM-ID", True)

    # Alleen een eenduidige NOM-koppeling kan gegevens van de werkplaats leveren.
    if (rij.get("balans_koppeling") not in {"naam", "adres", "enige balansvermelding van dit KBO-nummer"}
            or tekst(rij.get("nom_controle")) or rij.get("nis_status") != "zeker"
            or rij.get("meerdere_vestigingen") == "ja" or tekst(rij.get("meerdere_adressen"))
            or not tekst(rij.get("status_check")).startswith("klopt: actief in KBO en in balans")):
        return plan, redenen
    if (bewijs.get("enige_vestiging") and rij.get("adres_bron") == "balans (KBO bevestigt)"
            and voorstellen.get(STRAAT) == rij.get("kbo_adres")
            and voorstellen.get(POSTCODE) == rij.get("kbo_postcode")):
        voeg_toe(STRAAT, "Straat en nummer van de enige KBO-vestiging, bevestigd door NOM")
        voeg_toe(POSTCODE, "Postcode van dezelfde KBO-vestiging")
    if (rij.get("nace_check") == "CRM leeg - voorstel uit balans"
            and bewijs.get("nace_rsz") == voorstellen.get(NACE) == rij.get("nace_2025")):
        voeg_toe(NACE, "NACE gelijk in NOM en de KBO-RSZ-activiteit, unieke CRM-ID", True)
    for k, (groep, aantalveld) in FONDSEN.items():
        fonds = tekst(rij.get("fonds_" + groep + "_balans"))
        # De vermelding van het fonds zelf levert het bewijs, ook bij expliciet nul.
        if fonds and "|" not in fonds and groep in tekst(rij.get("fonds_check")) and (
                tekst(rij.get("fonds_check")).startswith("CRM leeg") and aantal(rij.get(aantalveld)) is not None):
            voeg_toe(k, f"Fonds {groep} uit NOM met unieke CRM-koppeling, los van het aantal", True)
    return plan, redenen


def beoordeel(rij, bron, voorstellen, peildatum, periodes=None, bewijs=None):
    """Eén schrijfplan met afzonderlijke verantwoording voor NIS en werknemers."""
    periodes = periodes or {}
    overig = {k: v for k, v in voorstellen.items() if k != NIS and k not in AANTALLEN}
    keuze, reden, plan = _overige_velden(rij, bron, overig, peildatum, periodes)
    bevestigd = keuze in (AUTOMATISCH, ACTUALISEREN) or (
        keuze == BEHOUDEN and rij.get("balans_koppeling") != "niet in balans")
    na = dict(periodes)
    if bevestigd:
        na = {k: kwartaal(peildatum) for k in AANTALLEN}
    nis = nis_besluit(rij, bron)
    if nis == "NIS aanvullen":
        plan[NIS] = tekst(rij["nis_code"])
        waarschuwing = nis_waarschuwing(rij, bron, peildatum)
        if waarschuwing:
            if set(plan) != {NIS}:
                raise ValueError("Bij een waarschuwing over de koppeling mag alleen NIS wijzigen")
            reden = f"{waarschuwing}. {reden}"
        if keuze == CONTROLE or waarschuwing:
            keuze = DEELS
        elif keuze == BEHOUDEN:
            keuze = AUTOMATISCH
        reden = "NIS ingevuld op basis van één gemeente. " + reden
    # Extra aanvullingen geven nooit toestemming om aantallen of hun periode te wijzigen.
    if bewijs:
        extra, toelichting = veldplan(rij, bron, voorstellen, peildatum, bewijs)
        if extra:
            plan.update(extra)
            if keuze == CONTROLE:
                keuze = DEELS
            elif keuze == BEHOUDEN:
                keuze = AUTOMATISCH
            reden = " | ".join([reden, *toelichting])
    return keuze, reden, plan, nis, na


def beslis(rij, bron, voorstellen, peildatum, periodes=None):
    return beoordeel(rij, bron, voorstellen, peildatum, periodes)[:3]
