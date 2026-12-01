# IT-Support und Systemadmin Diagnose-Tool

## Projektbeschreibung

Ein einfaches Python-Konsolenprogramm für typische Aufgaben im IT-Support und in der Systemadministration. Es verwaltet neue Tickets, zeigt vorhandene CSV-Daten an, durchsucht eine Logdatei, analysiert Ordner und erstellt einen Systemreport.

## Ordnerstruktur

```text
python_abschlussprojekt/
  main.py
  README.md
  data/
    inventar.csv
    benutzer.csv
    tickets.csv
  logs/
    server.log
  reports/
    system_report.txt   (wird beim Erstellen des Reports angelegt)
  tickets/
    neue_tickets.txt    (wird beim Speichern eines Tickets angelegt)
```

## Start

Im Projektordner ausführen:

```bash
python main.py
```

## Menüoptionen

1. **Neues Ticket erstellen:** Fragt Ticketdaten ab und hängt sie an `tickets/neue_tickets.txt` an.
2. **Bestehende Tickets anzeigen:** Gibt Tickets aus `data/tickets.csv` tabellarisch aus.
3. **Benutzerliste anzeigen:** Zeigt Benutzer aus `data/benutzer.csv` und warnt bei nicht aktiven Konten.
4. **Inventarliste anzeigen:** Zeigt Geräte aus `data/inventar.csv` und warnt bei defekten, zu wartenden oder verlorenen Geräten.
5. **Logdatei durchsuchen:** Sucht ein Wort in `logs/server.log`, ohne Groß- und Kleinschreibung zu unterscheiden.
6. **Ordner analysieren:** Zählt Dateien und Unterordner im eingegebenen Ordner.
7. **Systemreport erstellen:** Schreibt Systeminformationen und eine Log-Zusammenfassung nach `reports/system_report.txt`.
8. **Programm beenden:** Beendet das Programm.
