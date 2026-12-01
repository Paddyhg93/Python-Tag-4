# Dieses Programm hilft bei einfachen IT-Support- und Systemadmin-Aufgaben:
# Es verwaltet Tickets, zeigt CSV-Daten an, durchsucht Logs und erstellt
# einen Systemreport. Start: python main.py

import csv
import platform
import subprocess
from datetime import datetime
from pathlib import Path


# Alle Projektdateien werden relativ zu diesem Skript gefunden.
PROJEKT_ORDNER = Path(__file__).parent
DATEN_ORDNER = PROJEKT_ORDNER / "data"
LOG_DATEI = PROJEKT_ORDNER / "logs" / "server.log"
TICKET_DATEI = PROJEKT_ORDNER / "tickets" / "neue_tickets.txt"
REPORT_DATEI = PROJEKT_ORDNER / "reports" / "system_report.txt"


def eingabe_erfragen(feldname):
    """Fragt einen nicht leeren Text ab und gibt ihn zurück."""
    while True:
        wert = input(f"{feldname}: ").strip()
        if wert:
            return wert
        print(
            "Die Eingabe darf nicht leer sein. "
            "Bitte versuchen Sie es erneut."
        )


def tabelle_ausgeben(dateipfad, spalten):
    """Liest eine CSV-Datei und gibt ausgewählte Spalten tabellarisch aus."""
    try:
        with dateipfad.open("r", encoding="utf-8", newline="") as datei:
            leser = csv.DictReader(datei)
            zeilen = list(leser)
    except FileNotFoundError:
        print(f"Die Datei wurde nicht gefunden: {dateipfad}")
        return []
    except (OSError, UnicodeDecodeError) as fehler:
        print(f"Die Datei konnte nicht gelesen werden: {fehler}")
        return []

    if not zeilen:
        print("Die Datei enthält keine Datensätze.")
        return []

    # Die Breite richtet sich nach Überschrift und längstem Tabellenwert.
    breiten = []
    for feldname, ueberschrift in spalten:
        breiten.append(
            max(
                len(ueberschrift),
                *(len(str(zeile.get(feldname, ""))) for zeile in zeilen),
            )
        )

    kopf = " | ".join(
        ueberschrift.ljust(breite)
        for (_, ueberschrift), breite in zip(spalten, breiten)
    )
    trennlinie = "-+-".join("-" * breite for breite in breiten)
    print(kopf)
    print(trennlinie)

    for zeile in zeilen:
        print(
            " | ".join(
                str(zeile.get(feldname, "")).ljust(breite)
                for (feldname, _), breite in zip(spalten, breiten)
            )
        )

    return zeilen


def neues_ticket_erstellen():
    """Fragt Ticketdaten ab und hängt ein Ticket an die Ticketdatei an."""
    print("\nNeues Ticket erstellen")
    ticket = {
        "Name": eingabe_erfragen("Name"),
        "Abteilung": eingabe_erfragen("Abteilung"),
        "Problem": eingabe_erfragen("Problem"),
        "Priorität": eingabe_erfragen("Priorität"),
        "Status": eingabe_erfragen("Status"),
    }

    try:
        TICKET_DATEI.parent.mkdir(parents=True, exist_ok=True)

        # Bestehende Tickets bleiben erhalten.
        # Leerzeilen trennen die einzelnen Einträge.
        if TICKET_DATEI.exists():
            bisheriger_inhalt = TICKET_DATEI.read_text(encoding="utf-8")
            if bisheriger_inhalt and not bisheriger_inhalt.endswith("\n\n"):
                if bisheriger_inhalt.endswith("\n"):
                    trennzeichen = "\n"
                else:
                    trennzeichen = "\n\n"
            else:
                trennzeichen = ""
        else:
            trennzeichen = ""

        ticket_text = "\n".join(
            f"{feld}: {wert}"
            for feld, wert in ticket.items()
        )
        with TICKET_DATEI.open("a", encoding="utf-8") as datei:
            datei.write(trennzeichen + ticket_text + "\n\n")

        print(f"Das Ticket wurde gespeichert: {TICKET_DATEI}")
    except (OSError, UnicodeDecodeError) as fehler:
        print(f"Das Ticket konnte nicht gespeichert werden: {fehler}")


def tickets_anzeigen():
    """Zeigt vorhandene Tickets aus der vorgegebenen CSV-Datei an."""
    print("\nBestehende Tickets")
    tabelle_ausgeben(
        DATEN_ORDNER / "tickets.csv",
        [
            ("ticket_id", "Ticket-ID"),
            ("name", "Name"),
            ("abteilung", "Abteilung"),
            ("problem", "Problem"),
            ("prioritaet", "Priorität"),
            ("status", "Status"),
        ],
    )


def benutzerliste_anzeigen():
    """Zeigt Benutzer an und warnt bei nicht aktiven Konten."""
    print("\nBenutzerliste")
    benutzer = tabelle_ausgeben(
        DATEN_ORDNER / "benutzer.csv",
        [
            ("username", "Benutzername"),
            ("name", "Name"),
            ("abteilung", "Abteilung"),
            ("rolle", "Rolle"),
            ("status", "Status"),
        ],
    )

    for person in benutzer:
        if person.get("status", "").casefold() != "aktiv":
            print(
                "Achtung: Dieser Benutzer ist nicht aktiv: "
                f"{person.get('username', '')}"
            )


def inventarliste_anzeigen():
    """Zeigt alle Geräte an und warnt bei auffälligem Gerätestatus."""
    print("\nInventarliste")
    geraete = tabelle_ausgeben(
        DATEN_ORDNER / "inventar.csv",
        [
            ("geraete_id", "Geräte-ID"),
            ("geraet", "Gerät"),
            ("benutzer", "Benutzer"),
            ("abteilung", "Abteilung"),
            ("standort", "Standort"),
            ("status", "Status"),
        ],
    )

    auffaellige_status = {"defekt", "wartung", "verloren"}
    for geraet in geraete:
        if geraet.get("status", "").casefold() in auffaellige_status:
            print(
                "Achtung: Gerät mit auffälligem Status "
                f"({geraet.get('status', '')}): "
                f"{geraet.get('geraete_id', '')}"
            )


def logdatei_durchsuchen():
    """Sucht ohne Beachtung der Groß- und Kleinschreibung in der Logdatei."""
    suchwort = eingabe_erfragen("Suchwort")

    try:
        with LOG_DATEI.open("r", encoding="utf-8") as datei:
            treffer = [
                zeile.rstrip("\n")
                for zeile in datei
                if suchwort.casefold() in zeile.casefold()
            ]
    except FileNotFoundError:
        print(f"Die Logdatei wurde nicht gefunden: {LOG_DATEI}")
        return
    except (OSError, UnicodeDecodeError) as fehler:
        print(f"Die Logdatei konnte nicht gelesen werden: {fehler}")
        return

    if treffer:
        for zeile in treffer:
            print(zeile)
        print(f"Anzahl der Treffer: {len(treffer)}")
    else:
        print("Keine Treffer gefunden")


def ordner_analysieren():
    """Prüft einen eingegebenen Ordner und zählt Dateien und Unterordner."""
    ordnerpfad = Path(eingabe_erfragen("Ordnerpfad"))

    if not ordnerpfad.exists():
        print("Der angegebene Pfad existiert nicht.")
        return
    if not ordnerpfad.is_dir():
        print("Der angegebene Pfad ist kein Ordner.")
        return

    try:
        inhalt = list(ordnerpfad.iterdir())
    except OSError as fehler:
        print(f"Der Ordner konnte nicht gelesen werden: {fehler}")
        return

    dateien = sum(1 for eintrag in inhalt if eintrag.is_file())
    unterordner = sum(1 for eintrag in inhalt if eintrag.is_dir())
    print(f"Anzahl der Dateien: {dateien}")
    print(f"Anzahl der Unterordner: {unterordner}")


def logzeilen_zaehlen():
    """Zählt ERROR- und WARN-Zeilen und gibt beide Zahlen zurück."""
    try:
        with LOG_DATEI.open("r", encoding="utf-8") as datei:
            error_anzahl = 0
            warn_anzahl = 0
            for zeile in datei:
                if "ERROR" in zeile.upper():
                    error_anzahl += 1
                if "WARN" in zeile.upper():
                    warn_anzahl += 1
            return error_anzahl, warn_anzahl
    except FileNotFoundError:
        print(f"Die Logdatei wurde nicht gefunden: {LOG_DATEI}")
        return None
    except (OSError, UnicodeDecodeError) as fehler:
        print(f"Die Logdatei konnte nicht gelesen werden: {fehler}")
        return None


def systemreport_erstellen():
    """Erstellt einen Bericht mit Projekt-, System- und Loginformationen."""
    zeitpunkt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    arbeitsverzeichnis = Path.cwd()

    try:
        dateianzahl = sum(
            1 for pfad in PROJEKT_ORDNER.rglob("*") if pfad.is_file()
        )
    except OSError as fehler:
        print(f"Die Projektdateien konnten nicht gezählt werden: {fehler}")
        return

    if platform.system() == "Windows":
        befehl = ["cmd", "/c", "ver"]
        systemname = "Windows"
    else:
        befehl = ["uname", "-a"]
        systemname = platform.system()

    try:
        ergebnis = subprocess.run(
            befehl,
            capture_output=True,
            text=True,
        )
        systemausgabe = ergebnis.stdout.strip() or ergebnis.stderr.strip()
        if ergebnis.returncode != 0:
            systemausgabe = (
                f"Befehl mit Fehlercode {ergebnis.returncode} beendet. "
                f"{systemausgabe}"
            )
    except OSError as fehler:
        systemausgabe = (
            f"Systembefehl konnte nicht ausgeführt werden: {fehler}"
        )

    log_anzahlen = logzeilen_zaehlen()
    if log_anzahlen is None:
        log_zusammenfassung = (
            "Die Logdatei konnte nicht vollständig ausgewertet werden."
        )
    else:
        error_anzahl, warn_anzahl = log_anzahlen
        log_zusammenfassung = (
            f"ERROR-Zeilen: {error_anzahl}\n"
            f"WARN-Zeilen: {warn_anzahl}"
        )

    bericht = (
        "IT-Support und Systemadmin Diagnose-Tool - Systemreport\n"
        f"Datum und Uhrzeit: {zeitpunkt}\n"
        f"Aktuelles Arbeitsverzeichnis: {arbeitsverzeichnis}\n"
        f"Anzahl Dateien im Projektordner (rekursiv): {dateianzahl}\n"
        f"System ({systemname}): {systemausgabe}\n"
        "Zusammenfassung der Logdatei:\n"
        f"{log_zusammenfassung}\n"
    )

    try:
        REPORT_DATEI.parent.mkdir(parents=True, exist_ok=True)
        with REPORT_DATEI.open("w", encoding="utf-8") as datei:
            datei.write(bericht)
    except OSError as fehler:
        print(f"Der Systemreport konnte nicht geschrieben werden: {fehler}")
        return

    print(f"Der Systemreport wurde erstellt: {REPORT_DATEI}")


def menue_anzeigen():
    """Gibt das Hauptmenü mit allen verfügbaren Aktionen aus."""
    print("\nIT-Support und Systemadmin Diagnose-Tool")
    print("1 Neues Ticket erstellen")
    print("2 Bestehende Tickets anzeigen")
    print("3 Benutzerliste anzeigen")
    print("4 Inventarliste anzeigen")
    print("5 Logdatei durchsuchen")
    print("6 Ordner analysieren")
    print("7 Systemreport erstellen")
    print("8 Programm beenden")


def main():
    """Zeigt das Menü wiederholt an und startet die ausgewählte Funktion."""
    while True:
        menue_anzeigen()
        auswahl = input("Bitte wählen Sie eine Option (1-8): ").strip()

        if auswahl == "1":
            neues_ticket_erstellen()
        elif auswahl == "2":
            tickets_anzeigen()
        elif auswahl == "3":
            benutzerliste_anzeigen()
        elif auswahl == "4":
            inventarliste_anzeigen()
        elif auswahl == "5":
            logdatei_durchsuchen()
        elif auswahl == "6":
            ordner_analysieren()
        elif auswahl == "7":
            systemreport_erstellen()
        elif auswahl == "8":
            print("Das Programm wird beendet.")
            break
        else:
            print("Ungültige Eingabe. Bitte wählen Sie eine Zahl von 1 bis 8.")


if __name__ == "__main__":
    main()
