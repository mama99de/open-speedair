# Rechenskripte

Arbeitsskripte aus der Entwicklung, unaufgeräumt und mit festen Pfaden (`/home/claude/...`). Vor dem Ausführen die Pfade anpassen. Aufräumen ist ein guter erster Beitrag.

| Ordner | Inhalt |
|---|---|
| `aero` | Profile, Widerstand, Antrieb, Leitwerk, Randbögen (AeroSandbox, NeuralFoil, XFOIL) |
| `cfd` | Profilströmung mit SU2 und eigenem Netz |
| `festigkeit` | Flügel als Schalenmodell (CalculiX), Beulen, Flattern. `ganz.py` und `ganz3.py` rechnen den ganzen Flieger |
| `formen` | erzeugt und prüft die Druckformen |
| `cad` | erzeugt das 3D-Modell |
| `bilder` | Blender-Szenen und Übersichtszeichnung |
| `struktur` | Flattern des ganzen Fliegers, Ruderwirkung, Lippe, Servoöffnungen, Verbinderknick |
| `wirbelgitter` | Wirbelgitter mit Profilpolaren, Trimmung und Gleitpolare |
| `stroemung3d` | 3D-Strömungsrechnung mit OpenFOAM, Ergebnisse in `ergebnis.txt` |
| `dekor` | Designs und Schnittdateien |

**Reihenfolge für neue Geometrie:** `aero/freeze2.py`, `aero/freeze3.py`, `formen/formen.py`, `formen/pruefen.py`, `cad/modell.py`.

`fl.py` rechnet ohne Hilfsstege, der Endstand v1 steht in `fl_v1.py`.
