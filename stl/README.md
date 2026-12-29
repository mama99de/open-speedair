# Druckdateien

Alle Dateien liegen in Druckrichtung, Einheit Millimeter.

**`formen/`**: 24 Formsegmente, je einmal drucken. PETG oder ASA, 3 bis 4 Wände, 10 % Füllung, höchstens 0,16 mm Schichthöhe. Das längste Teil ist 241,5 mm hoch (`rumpf_rechts_4` und `rumpf_links_4`, mit dem 10-mm-Kanal für den Schlauch zum Aufblasen).

**`innenteile/`**, ASA mit 100 % Füllung, wenn nicht anders angegeben:

| Datei | Stück | Zweck |
|---|---|---|
| `steg_0` | 1 | Holmsteg in Rumpfmitte |
| `steg_1` bis `steg_4` | je 2 | Holmstege |
| `hv1`–`hv3`, `hh1`–`hh3` | je 2 | Hilfsstege vorn und hinten gegen Beulen |
| `rs1`–`rs4` | je 2 | Ruderabschlüsse, mit Kohle ummanteln |
| `mutternplatte` | 1 | trägt die M4-Einsätze der Flügelschrauben |
| `schraubbuchse` | 2 | im Flügel an den Schrauben |
| `keil_l`, `keil_r` | je 1 | zentrieren den Flügel im Rumpf |
| `servowange` | 8 | je zwei neben jedem Flügelservo |
| `servobrett` | 1 | trägt die Leitwerksservos |
| `haltering` | 1 | ringsum im Rumpf verklebt, daran wird der vordere Akkuanschlag geschraubt |
| `akkuanschlag_vorn`, `akkuanschlag_hinten` | je 1 | halten den Akku |
| `verbinder_klebehilfe`, `stopfen`, `flossenkern` | siehe Bauanleitung | zum Einkleben des Leitwerksverbinders |

Die Stege für die linke Seite sind gespiegelt: im Slicer „Spiegeln“ wählen oder das Teil umdrehen.

Dateien mit der Endung `_21700` und die Formen `rumpf21_…` gehören zum zweiten Rumpf. Der Motorspant wird nicht gedruckt, sondern aus GFK gefräst: `cad/motorspant.dxf`.
