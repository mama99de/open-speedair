# Berechnungen, Annahmen und Grenzen

> Alles hier ist gerechnet. Messwerte ersetzen diese Zahlen, sobald es sie gibt.

## Flugleistung

| Annahme zur Oberfläche | Höchsttempo, Grenze 55 A | mit 45 A |
|---|---|---|
| sehr glatte Form | 339 km/h | 320 km/h |
| ordentlich geschliffen (Planungswert) | **322 km/h** | 301 km/h |
| deutlich wellig, 25 % Zusatzwiderstand | 281 km/h | 264 km/h |

Mit frisch geladenem Akku sind es beim Planungswert rund 332 km/h.

Widerstand bei 342 km/h: Flügel 6,6 N, Rumpf 1,5 N, Leitwerk 1,0 N, Rest 0,6 N. Zwei Drittel macht also der Flügel aus.

**Was wie viel bringt**

| Maßnahme | Wirkung |
|---|---|
| Ruderspalte abdichten | bis 17 km/h |
| Oberfläche von mittel auf sehr glatt | 15 km/h |
| Gestänge verkleiden | bis 4,6 km/h |
| Motor offen statt verkleidet | kostet rund 6 km/h (3 bis 12) |
| Schrauben versenken | 1,4 km/h |
| Leitwerk, Rumpfrohr, Leitwerkshebel verändern | je höchstens 1 km/h |

## Antriebsströme

![Ströme und Motortemperatur](../bilder/stroeme.png)

Vollgas, Zellspannung 3,7 V. Der Regler begrenzt den **Akkustrom** auf 55 A. Der **Motorstrom** ist bei Teilgas und in der Begrenzung höher.

| Tempo | ohne Grenze | ohne Grenze, Akku voll | Akku mit Grenze | Motor mit Grenze | Schub |
|---|---|---|---|---|---|
| Stand | 36 A | 43 A | 36 A | 36 A | 14,5 N |
| 100 km/h | 47 A | 54 A | 47 A | 47 A | 15,0 N |
| 160 km/h | 59 A | 65 A | 55 A | 57 A | 15,0 N |
| 200 km/h | **74 A** | 78 A | 55 A | **64 A** | 13,6 N |
| 240 km/h | **73 A** | **89 A** | 55 A | 62 A | 12,0 N |
| 280 km/h | 67 A | 84 A | 55 A | 59 A | 10,6 N |
| 320 km/h | 59 A | 76 A | 55 A | 56 A | 9,5 N |

Mit vollem Akku steigt der Motorstrom bei 200 km/h auf 69 A. Erlaubt sind 70 A für 30 s, deshalb die Grenze nicht höher stellen.

**Waagerechter Flug mit gleichbleibendem Tempo**

| Tempo | Akkustrom | Motorstrom | Flugzeit mit 2,4 Ah |
|---|---|---|---|
| 150 km/h | 7 A | 16 A | 22 min |
| 200 km/h | 14 A | 25 A | 10 min |
| 250 km/h | 26 A | 36 A | 6 min |
| 290 km/h | 40 A | 47 A | 4 min |

**Verlustwärme bei Vollgas:** Motor 130 bis 160 W, Regler 16 bis 21 W, je Zelle rund 20 W.

**Motortemperatur.** Grobe Zwei-Körper-Rechnung, die Wicklung kann leicht 20 bis 30 °C darüber oder darunter liegen.

| Zustand | eng im Rumpf | frei im Luftstrom |
|---|---|---|
| Vollgas 325 km/h, nach 30 s | ca. 125 °C | ca. 90 °C |
| Beschleunigen um 200 km/h, nach 30 s | ca. 150 °C | ca. 120 °C |
| 290 km/h mit 45 A, dauernd | überhitzt | ca. 100 °C |

Im Dauerbetrieb begrenzt jetzt der Akku, nicht mehr der Motor. Ein [unabhängiger Zelltest](https://www.e-cigarette-forum.com/threads/bench-test-results-eve-30pl-60a-3000mah-tabless-18650-with-ccc-logo.991749) schätzt für die 30PL 45 A als echten Dauerstrom, 60 A gelten nur mit Abschaltung bei 80 °C. Deshalb höchstens 30 s Vollgas am Stück. Beim Start arbeitet das Blatt teilweise abgerissen, die Werte unter 100 km/h sind am unsichersten. Die Luftschraubendaten sind gerechnet, nicht vermessen.

## Profile

![Profile](../bilder/profile.png)

Das eigene Wurzelprofil (8,2 % dick) entstand ab drei Startpunkten: MH 54, MH 30 und RG 14. Alle drei Läufe endeten bei fast derselben Form. Außen ist es 7,4 % dick.

| Vergleich mit gleich dickem MH 54 bei Re 800.000 | Eigenes Profil | MH 54 | Unterschied |
|---|---|---|---|
| XFOIL | 0,00422 | 0,00466 | 9,4 % weniger |
| SU2 (RANS mit Umschlagmodell) | 0,00464 | 0,00488 | 4,9 % weniger |
| SU2, voll turbulent | 0,01124 | 0,01124 | kein Unterschied |

Der Vorteil kommt allein aus der längeren laminaren Laufstrecke. **Auf einer rauen Oberfläche ist er weg.** Das Verfahren wurde vorher am Profil E387 geprüft (Re 300.000): cl 0,805 gegen 0,836 und cd 0,0112 gegen 0,0098 bei XFOIL. Für Vergleiche ist das gut genug, für absolute Werte nicht.

## Leitwerk

Alle Varianten mit gleicher Höhen- und Seitenstabilität, gerechnet noch mit dem Stand v1:

| | Fläche | Höchsttempo | Formpaare |
|---|---|---|---|
| **V-Leitwerk 42°** | 177 cm² | 335,2 km/h | 1 |
| Kreuzleitwerk | 197 cm² | 334,1 km/h | 2 |
| T-Leitwerk | 169 cm² | 335,5 km/h | 2 |

Gewählt wurde das V-Leitwerk: weniger Fläche und Ecken als das Kreuzleitwerk, einfacher und steifer zu bauen als das T-Leitwerk. Danach wurden die Spitzen gerundet, der gerade Abschluss kostet rechnerisch rund 20 % mehr Leitwerkswiderstand.

### Leitwerksprofil

![Leitwerksprofil](../bilder/leitwerksprofil.png)

Bis v2.1 war hier ein NACA 0008 eingebaut. Seit v2.2 ist es ein eigenes, 7,4 % dickes symmetrisches Profil. Zwei Optimierungsläufe, gestartet vom NACA 0008 und vom HT13 (Mark Drela), endeten bei fast derselben Form (größter Abstand 0,025 % der Tiefe).

| Alle mit 0,6 % dicker Hinterkante | NACA 0008 | JX-Fe-250 | Eigenes Profil |
|---|---|---|---|
| cd × 10.000, ruhige Luft (Ncrit 9) | 62 | 59 | **57** |
| cd × 10.000, etwas Turbulenz (Ncrit 5) | 65 | 73 | **62** |
| cd × 10.000, stark turbulent (Ncrit 2,5) | 80 | 90 | **75** |
| Auftriebsbeiwert bei 1° Ruder, 40 km/h | 0,020 | **0,050** | 0,034 |
| Größter Auftriebsbeiwert bei 40 km/h | 0,75 | **0,76** | 0,68 |

Widerstand bei Re 410.000 und Mach 0,26, gewichtet über 0 bis 2° Anstellwinkel. NeuralFoil bestätigt die Reihenfolge.

- **Tempo:** bringt nur rund 0,5 km/h.
- **Steuerung:** Beim Landen wirkt ein kleiner Ausschlag um die Mitte rund 70 % stärker als beim NACA 0008.
- **Gute Alternative:** Das [JX-Fe von Jochen Günzel](https://github.com/jxjo/Airfoils) (CC BY-SA 4.0) reagiert um die Mitte noch direkter. Es ist für Segler ohne Propellerstrahl ausgelegt und hat bei Turbulenz mehr Widerstand. Hier dient es nur als Vergleich, seine Form steckt nicht im Modell.
- **Festigkeit:** Die Flosse ist rechnerisch rund 24 % weniger verdrehsteif, verdreht sich unter hoher Last aber nur um etwa 0,15°.

### Leitwerksverbinder

| Fall | Moment in der Mitte | Biegung im Arm 10 × 3 mm | Querzug im Knick |
|---|---|---|---|
| 250 km/h, größter Auftrieb | 1,3 Nm | 83 MPa | 10 MPa |
| 360 km/h, normales Abfangen | 1,3 Nm | 89 MPa | 11 MPa |
| 360 km/h, größter Auftrieb | 2,6 Nm | 172 MPa | 22 MPa |

Die Arme haben rund fünffache Reserve. Kritisch ist der Knick: Quer zur Faser hält handlaminierte Kohle nur grob 25 bis 35 MPa, im Extremfall bleibt also wenig Reserve. Die Mumpe im Rohr stützt den Knick, siehe [Festigkeit](#rumpf-lippe-und-klebungen). Ein Bruchversuch gehört trotzdem dazu.

## Festigkeit

Grenzlast 876 N am ganzen Flügel, das entspricht rund 80-facher Erdbeschleunigung. Schalenmodell in CalculiX, Handlaminat vorsichtig angesetzt.

| Prüfung | Ergebnis | Zulässig (angesetzt) |
|---|---|---|
| Holmgurt | 346 MPa Druck | ca. 700 MPa |
| Schale, Schub | 63 MPa | ca. 120 MPa |
| Beulen ohne Hilfsstege | Faktor 0,97 | mindestens 1,5 |
| **Beulen mit Hilfsstegen** | **Faktor 3,6** | mindestens 1,5 |
| Durchbiegung bei 740 mm | 123 mm | |
| Lippe am Rumpf, 2 mm Gewebe | 118 MPa | ca. 350 MPa, nur mit durchgehendem Gewebe |

Der Beulfaktor wurde mit drei Netzfeinheiten, zwei Laststufen und an einer ebenen Platte gegen die Formel geprüft (5,08 gegen 5,04 N/mm).

### Rumpf, Lippe und Klebungen

![Flattern, Ruderwirkung und Festigkeit](../bilder/struktur.png)

Seit v2.7 als Schalenmodell gerechnet, Last 600 N an der Lippe, dazu die Massenkräfte von Akku und Nase bei 80 g:

| Stelle | Spannung | angesetzt zulässig |
|---|---|---|
| Lippe 2 mm | 136 MPa | ca. 350 MPa |
| **Rumpfhaut an den Ecken der Lippe, ohne Rahmen** | **örtlich rund 300 MPa** | ca. 120 MPa |
| dieselbe Stelle mit Rahmen aus 3 Lagen Gewebe 200 g | 126 MPa | ca. 350 MPa |
| Klebung zwischen Holmgurt und Steg (Handrechnung) | rund 7 MPa | ca. 12 MPa |
| Klebung an der Flügelnase, 3 mm breit (Handrechnung) | rund 1 MPa | ca. 12 MPa |

Der Wert an der Ecke hängt vom Netz ab, die Schwachstelle selbst nicht: Dort springt die Wand von 2,5 auf 0,54 mm. **Der Rahmen um die Flügelöffnung ist deshalb Pflicht.** Er wiegt rund 4 g.

- **Servoöffnungen:** kein messbarer Einfluss. Beulfaktor 3,7, Durchbiegung und Gurtspannung unverändert.
- **Knick im Verbinder:** Gute Mumpe nimmt dem Knick mehr als die Hälfte des Moments ab, der Querzug sinkt im Extremfall von 22 auf rund 10 MPa. Hohlräume machen das zunichte.

## Flattern

Ganzer Flieger: Flügel als Balken, abgeglichen am Schalenmodell, dazu alle Starrkörperbewegungen, Rumpfrohr mit Biegung nach oben **und zur Seite** und Drehung, biegsame Flossen mit nachgiebigem Verbinder und alle Ruder. Luftkräfte nach Theodorsen, 1 % Dämpfung. „Vorsichtig“ heißt: 60 % Schubsteifigkeit, 81 % Holmsteifigkeit. Die früheren 461 km/h galten für eine schwächere Anlenkung und waren zu günstig: Das neue Modell ergibt dafür 413 km/h.

| Fall, vorsichtig gerechnet | Flattern ab |
|---|---|
| Querruder 5, Klappe 9, V-Leitwerk 2 Nm/rad (**neue Vorgabe**) | **468 km/h** |
| 4 / 7 / 2 Nm/rad (Test bis v2.6) | 436 km/h, bei halber Dämpfung 395 km/h |
| 2 / 3,5 / 2 Nm/rad | 334 km/h |
| 1,5 / 3 / 2 Nm/rad | 301 km/h |
| **Flosse sitzt locker** | **212 km/h** |

- Bestimmend sind Querruder und Flügeldrehung. Rumpf und Verbinder begrenzen nicht, solange die Flosse fest und ohne Spiel sitzt.
- Die Anlenkung am V-Leitwerk braucht mindestens 0,7 Nm/rad, sonst sinkt die Grenze.
- Damit sind 360 km/h mit 30 % Abstand zulässig, aber nur mit bestandenem Test aus der [Bauanleitung](bauanleitung.md#7-prüfen-vor-dem-erstflug). Bei halber Dämpfung bleiben 18 %. Die Rechnung ersetzt keinen Standschwingversuch am fertigen Flieger.

## Wirkung der Verformung

| Tempo | Querruder | Höhenruder | Stabilitätsmaß |
|---|---|---|---|
| langsam | 100 % | 100 % | 16 % |
| 250 km/h | 83 % | 78 % | 14 % |
| 320 km/h | 74 % | 67 % | 12 bis 13 % |
| 360 km/h | 68 % | 60 % | 12 % |

Der Flieger bleibt steuerbar und stabil, Ruderumkehr gibt es in diesem Bereich nicht. Der Propellerstrahl fehlt. Schwerpunkt deshalb erst nach hinten legen, wenn der Schnellflug erprobt ist.

## Ruder und Servos

| Ruder | Lage am Flügel | Servo bei | nötig (Sicherheit 2,5) | Servo kann |
|---|---|---|---|---|
| Wölbklappe | 32 bis 337 mm | 110 mm | 12,9 Ncm | 53 Ncm |
| Querruder | 340 bis 728 mm | 356 mm | 16,1 Ncm | 18 Ncm |
| V-Leitwerk | | im Rumpf | 4,8 Ncm | 28 Ncm |

Weiter außen ist der Flügel für die 7 bis 8 mm hohen Servos zu dünn. Das Querruder verdreht sich bis zum äußeren Ende rechnerisch nur um 0,3°.

## Langsamflug

| Klappenstellung | Landetempo | Abriss beginnt |
|---|---|---|
| ohne | 11,8 m/s | fast überall gleichzeitig |
| Wölbklappe 10°, Querruder 4° | 11,1 m/s | innen, gutmütig |

## Gewicht und Schwerpunkt

| Teil | Gramm | Lage y in mm |
|---|---|---|
| Akku 6S1P | 305 | -49 |
| Flügel | 270 | 14 |
| Rumpf | 140 | 70 |
| Motor | 126 | -204 |
| Kabel, Kondensator, Stecker | 50 | -60 |
| Schrauben, Gestänge | 40 | 30 |
| Spinner und Blätter | 36 | -241 |
| Flügelservos | 34 | 35 |
| V-Leitwerk | 32 | 593 |
| Hilfsstege und Ruderabschlüsse | 30 | 5 |
| Regler | 26 | -152 |
| Leitwerksservos | 18 | 190 |
| Kleinteile, Lippe | 15 | 20 |
| Akkuanschläge, Haltering | 13 | -64 |
| Leitwerksverbinder, Mumpe, Kerne, Hörner, Gabelköpfe | 12 | 592 |
| Verstärkung Rumpfrohr | 10 | 330 |
| Empfänger | 8 | -111 |
| Motorspant, längere Nase | 7 | -183 |
| **Summe** | **1172** | **-9** |

Stabilitätsmaß rund 11 bis 12 % der mittleren Flügeltiefe.

## 3D-Strömungsrechnung

![Ergebnisse der 3D-Strömungsrechnung](../bilder/stroemung.png)

OpenFOAM 1912, stationär, Turbulenzmodell k-ω SST mit Wandfunktionen, halbes Modell mit Symmetrieebene, 89 m/s (320 km/h). Gerechnet ist die geschlossene Außenhaut mit Motor und Spinner.

| Anstellwinkel des Rumpfs | Auftriebsbeiwert | Widerstand | Nickmomentbeiwert |
|---|---|---|---|
| −1° (etwa Geradeausflug) | 0,011 | 13,0 N | −0,006 |
| 0° | 0,103 | 12,7 N | −0,022 |
| 2° | 0,287 | 14,2 N | −0,053 |
| 5° | 0,537 | 23,2 N | −0,097 |

**Was herauskommt**
- **Keine nennenswerte Ablösung.** Rückströmung gibt es im Geradeausflug nur auf 0,23 % der Oberfläche, bei 5° auf 1 %. Übergang von Flügel zu Rumpf, Motorstufe und Leitwerksansatz sind unauffällig.
- **Längsstabil.** Das Stabilitätsmaß beträgt hier rund 17 % der mittleren Flügeltiefe, das einfachere Verfahren ergab 11 bis 12 %. Der Propellerstrahl fehlt und wirkt eher destabilisierend. Der Schwerpunkt bleibt deshalb, wo er ist.
- **Rumpf mit Motor und Leitwerk passen zu den Formeln:** 1,5 statt 1,4 N und 1,1 statt 1,0 N.
- **Flügel:** 9,8 N gegen 8,3 N aus XFOIL, beide voll turbulent. Der 3D-Wert ist wegen des Netzes noch zu hoch.
- **Beide Rümpfe sind praktisch gleich gut:** 13,03 N mit dem 21700-Rumpf, 12,92 N mit dem 18650-Rumpf.
- **Neue Rumpfnase (v2.8):** Der durchgehende Bogen ändert den Widerstand kaum. 18650: 12,92 statt 13,00 N auf dem mittleren und 12,48 statt 12,49 N auf dem feinsten Netz. 21700: 13,03 statt 13,02 N. Solche Unterschiede liegen unter der Genauigkeit der Rechnung.

**Wie genau ist das?** Der Widerstand hängt noch vom Netz ab: 13,6 N (0,53 Mio. Zellen), 13,0 N (0,86 Mio.), 12,5 N (1,38 Mio.). Auf unendlich feines Netz hochgerechnet liegen etwa 11 bis 12 N nahe. Die Tabelle stammt vom mittleren Netz und noch von der Rumpfnase aus v2.7.

**Was das fürs Tempo heißt:** Die Rechnung nimmt überall turbulente Strömung an, das ist der ungünstige Fall. Der Planungswert von 322 km/h (8,8 N) setzt voraus, dass die Strömung vorn am Flügel glatt anliegt. Gelingt das nicht, sind eher 280 bis 300 km/h zu erwarten. **Die glatte Flügelvorderseite ist damit der wichtigste Punkt beim Bau.**

**Nicht enthalten:** Propellerstrahl, laminare Laufstrecken, Ruderspalte, Kühlluft durch die Nase, der 2,5 mm schmale Drehspalt am Motor, Anlenkungen, Verformung, Landung und Überziehen.

## Wirbelgitter-Analyse

![Wirbelgitter-Analyse](../bilder/wirbelgitter.png)

Eigenes Wirbelgitterverfahren für Flügel und V-Leitwerk mit Profilpolaren aus NeuralFoil je Streifen, also die Rechenart von FLZ_Vortex, aber nicht das Programm selbst. Jeder Punkt ist ausgetrimmt. Der Rumpf geht nur über sein Kippmoment und den Widerstand aus der 3D-Rechnung ein.

| Größe | Rumpf 18650, 1,17 kg | Rumpf 21700, 1,32 kg |
|---|---|---|
| Beste Gleitzahl | 24 bei 51 km/h | 24 bei 55 km/h |
| Geringstes Sinken | 0,59 m/s bei 48 km/h | 0,61 m/s bei 53 km/h |
| Abriss ohne Klappen | 43 km/h | 46 km/h |
| Abriss mit Klappen 10°/4° | 41 km/h | 43 km/h |

- Die Auftriebsverteilung liegt fast genau auf der Ellipse.
- Ohne Klappen beginnt der Abriss am Randbogen, der restliche Flügel ist dann zu rund 90 % ausgelastet. Mit Klappen beginnt er innen am Rumpf.
- Neutralpunkt bei `y = 12,9 mm`, Stabilitätsmaß 20 %. Die 3D-Rechnung ergibt 17 %, das ältere Verfahren 11 bis 12 %.
- Bei 320 km/h steht das Höhenruder auf 0°, bei 45 km/h auf rund −6°.

Die Profilwerte gelten für eine glatte Oberfläche. Bei sehr kleinen Tiefen am Randbogen sind sie unsicher.

## Zweiter Rumpf für 21700

![Rumpf für sechs 21700-Zellen im Vergleich](../bilder/rumpf_21700.png)

| | Rumpf 1, 18650 | Rumpf 2, 21700 |
|---|---|---|
| Zelle | EVE 30PL, 3,0 Ah | EVE 40PL, 4,0 Ah |
| Akku mit Verkabelung | 305 g | 443 g |
| Größter Querschnitt | 47,8 × 52,0 mm | 56,6 × 55,4 mm |
| Fluggewicht | 1,17 kg | 1,32 kg |
| Höchsttempo mit 55 A | 321 km/h | 322 km/h, also gleich |
| Flugzeit bei 200 km/h, 80 % entladen | 10 min | 13,5 min |
| Erwärmung der Zellen nach 30 s mit 55 A | 12 °C | 7 °C |
| Landetempo | 11,1 m/s | 11,8 m/s |
| Akkumitte | y = -48 mm, kein Blei | y = -36 mm, kein Blei |
| Flattern mit geforderter Anlenkung | ab 468 km/h | ab 468 km/h |

Gerechnet mit 5,1 mΩ je Zelle aus einem [unabhängigen Test der 40PL](https://e-cigarette-forum.com/threads/bench-test-results-eve-40pl-70a-4000mah-21700.987035). Derselbe Test schätzt den echten Dauerstrom auf 45 A, das Datenblatt nennt 70 A mit Temperaturabschaltung. **Die Grenze von 55 A bleibt deshalb, sie schützt auch den Motor.** Das höhere Gewicht belastet den Holm bei gleicher Beschleunigung rund 17 % mehr: Mit Rumpf 2 höchstens 68 g statt 80 g fliegen und den Lasttest mit der gleichen Kraft machen. Ab `y = 229 mm` ist der Rumpf gleich, der Übergang weicht um höchstens 0,05 mm ab.

## Formen

24 Segmente, alle wasserdicht und höchstens 245 mm groß. Abweichung der Flügelform vom gerechneten Profil: im Mittel 0,026 mm, höchstens 0,059 mm. Dazu kommen Drucktoleranz und Schleifen.

## Was noch nicht gerechnet ist

- Schwingungsformen und Dämpfung am echten Flieger (Standschwingversuch)
- Biegsame Ruder: Querruder und Klappe sind in sich steif angenommen
- Temperatur von Motor, Regler und Akku mit der geschlossenen Nase
- Strömung um den offenen Motor und den Lufteinlass
- Einfluss des Propellers auf Stabilität und Flugdynamik
- Klebefugen im Detail, Ermüdung, harte Landungen
