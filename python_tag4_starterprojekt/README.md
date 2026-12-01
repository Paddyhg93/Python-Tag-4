# IT-Support und Systemadmin Diagnose-Tool

## Was macht das Programm?

Das IT-Support und Systemadmin Diagnose-Tool ist ein Konsolenprogramm für
einfache Aufgaben im IT-Support und in der Systemadministration. Über ein Menü
kannst du Tickets erfassen, vorhandene Benutzer-, Geräte- und Ticketdaten
anzeigen, eine Logdatei durchsuchen, einen Ordner zählen und einen Systemreport
erstellen. Das Programm verwendet nur die Python-Standardbibliothek; zusätzliche
Pakete müssen nicht installiert werden.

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

## Programm starten

Voraussetzung ist eine installierte Python-3-Version. Öffne ein Terminal und
wechsle in den Ordner, in dem `main.py` liegt. Starte das Programm dort mit:

```bash
python main.py
```

Falls der Befehl `python` nicht verfügbar ist, kann je nach Installation auch
`py main.py` (Windows) oder `python3 main.py` verwendet werden.

Nach dem Start erscheint das Menü. Gib die Zahl der gewünschten Aktion ein und
bestätige mit der Eingabetaste. Folge anschließend den angezeigten Fragen.
Nach jeder Aktion erscheint das Menü erneut. Mit **8** wird das Programm
beendet.

## Menüoptionen

1. **Neues Ticket erstellen**
   Das Programm fragt nacheinander Name, Abteilung, Problem, Priorität und
   Status ab. Keine dieser Eingaben darf leer sein. Das Ticket wird mit den
   Angaben in `tickets/neue_tickets.txt` gespeichert. Neue Tickets werden
   angehängt; bereits vorhandene Tickets bleiben erhalten und werden durch eine
   Leerzeile getrennt.

2. **Bestehende Tickets anzeigen**
   Die Ticketdaten werden aus `data/tickets.csv` gelesen. Angezeigt werden
   Ticket-ID, Name, Abteilung, Problem, Priorität und Status in Tabellenform.

3. **Benutzerliste anzeigen**
   Die Benutzerdaten werden aus `data/benutzer.csv` gelesen. Die Tabelle zeigt
   Benutzername, Name, Abteilung, Rolle und Status. Für jedes Konto, dessen
   Status nicht „aktiv“ ist, erscheint zusätzlich eine Warnung.

4. **Inventarliste anzeigen**
   Die Gerätedaten werden aus `data/inventar.csv` gelesen. Die Tabelle enthält
   Geräte-ID, Gerät, Benutzer, Abteilung, Standort und Status. Bei den
   Statuswerten „defekt“, „wartung“ oder „verloren“ weist das Programm
   zusätzlich auf das betroffene Gerät hin.

5. **Logdatei durchsuchen**
   Das Programm fragt ein Suchwort ab und prüft damit jede Zeile in
   `logs/server.log`. Die Suche unterscheidet nicht zwischen Groß- und
   Kleinschreibung. Passende Zeilen und die Anzahl der Treffer werden
   ausgegeben. Gibt es keine passenden Zeilen, erscheint „Keine Treffer
   gefunden“.

6. **Ordner analysieren**
   Gib den Pfad zu einem Ordner ein. Das Programm prüft, ob der Pfad existiert
   und tatsächlich ein Ordner ist. Anschließend zeigt es die Anzahl der Dateien
   und der direkten Unterordner darin an. Bei einem ungültigen Pfad erscheint
   eine Fehlermeldung.

7. **Systemreport erstellen**
   Das Programm erstellt beziehungsweise überschreibt
   `reports/system_report.txt`. Der Report enthält Datum und Uhrzeit, das
   aktuelle Arbeitsverzeichnis, die rekursive Anzahl der Dateien im
   Projektordner, die Ausgabe eines passenden Systembefehls sowie die Anzahl
   der Logzeilen mit ERROR und WARN. Nach dem Schreiben wird eine Bestätigung
   im Terminal angezeigt.

8. **Programm beenden**
   Beendet das Programm. Bei allen anderen Aktionen kehrt es anschließend
   wieder zum Hauptmenü zurück.

Die Ordner `tickets/` und `reports/` werden bei Bedarf automatisch angelegt.
