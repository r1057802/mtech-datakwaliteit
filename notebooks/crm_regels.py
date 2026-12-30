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
    def plaats(s):
        return naam_volledig(" ".join(re.findall(r"\(([^)]*)\)", tekst(s))))
    crm, nom = plaats(naam), plaats(records[0]["naam"])
    if crm and nom and crm != nom:
        return None, "andere vestiging in balans"
    return records[0], "enige balansvermelding van dit KBO-nummer"


def beslis(rij, bron, voorstellen, peildatum):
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
    if groepen[2] is None:
        redenen.append("Onvolledige NOM-aantallen")
    elif any(tekst(bron.get(k)) and aantal(bron[k]) != v for k, v in zip(AANTALLEN, groepen)):
        redenen.append("Aantallen in CRM en NOM verschillen")
    if redenen:
        return CONTROLE, " | ".join(redenen), {}

    # Eén geheel voor de drie aantallen. Ook een expliciete nul blijft staan.
    waarden = {**voorstellen, **dict(zip(AANTALLEN, groepen))}
    plan = {k: v for k, v in waarden.items() if not tekst(bron.get(k)) and tekst(v)}
    if not plan:
        return BEHOUDEN, "Geen veilige aanvulling nodig of beschikbaar", {}
    return AUTOMATISCH, "Unieke match via " + koppeling + ". Aangevuld – " + ", ".join(plan), plan
