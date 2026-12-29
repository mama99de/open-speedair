# open speedAIr

<picture><source media="(prefers-color-scheme: dark)" srcset="logo/logo_dunkel.svg"><img src="logo/logo_hell.svg" alt="Logo open speedAIr" width="520"></picture>

**Ein quelloffener Elektro-Speedflieger aus Kohlefaser, gebaut in Formen aus dem 3D-Drucker.**

![open speedAIr im Flug (Rendering)](bilder/flug.jpg)

> **Status v2: komplett durchgerechnet, noch nicht gebaut und nicht geflogen.**
> Alle Werte stammen aus Rechnungen. Kein Bild zeigt ein echtes Modell. Genau deshalb steht das Projekt hier: Wir suchen Leute, die mitprüfen, probedrucken und mitbauen.

*English summary at the end.*

## Worum es geht

Schnelle Voll-CFK-Modelle entstehen sonst in teuren gefrästen Formen. open speedAIr soll zeigen, dass ein normaler Filamentdrucker reicht: Formen drucken, glätten, laminieren, fliegen. Der Name sagt, worum es geht: **open** für quelloffen, **Speed**, **Air** und darin **AI**, denn der Entwurf ist mit einer KI entstanden und in 70 Optimierungsschleifen gerechnet worden.

## Eckdaten

| | Wert |
|---|---|
| Spannweite, Fläche | 1600 mm, 16 dm² |
| Fluggewicht | ca. 1,17 kg |
| Höchsttempo waagerecht | ca. 320 km/h (280 bis 340, je nach Oberfläche der Formen), höchstens 30 s am Stück |
| Mit 45 A Akkustrom | ca. 300 km/h |
| Zulässig, auch im Sturzflug | **250 km/h**, nach bestandener Volllastprobe und Anlenkungstest **360 km/h** |
| Landetempo | ca. 11 m/s mit Klappen |
| Motor | Hobbywing XRotor 3115, 1050 KV, ohne Getriebe |
| Regler | Sequre 28120, 120 A, Firmware ESCape32 |
| Akku | 6S1P EVE INR18650-**30PL** (tabless), im Regler auf 55 A begrenzt |
| Zweiter Rumpf | für 6S1P 21700, z. B. EVE **40PL**: gleich schnell, ein Drittel mehr Flugzeit, 1,32 kg |
| Luftschraube | Klappluftschraube 7×12,5 Zoll |
| Profile | eigene, optimiert ab MH 54, MH 30 und RG 14 (Flügel) sowie NACA 0008 und HT13 (Leitwerk) |
| Kleinster nötiger Druckraum | 245 × 245 × 245 mm |
| Filament für alle Formen | ca. 6 bis 7 kg (geschätzt) |

## Übersicht

![Übersicht mit Einbauten](bilder/uebersicht.png)

![Teileübersicht: Motor, Regler, Akku, Servos und Luftschraube](bilder/teile.png)

![Innenleben (Rendering)](bilder/innen.jpg)

## Was ist besonders?

- **Formen aus dem Filamentdrucker.** 24 Segmente, verschraubt und verstiftet.
- **Flügel mit Formschluss.** Vorn steckt die Flügelnase unter einer Lippe im Rumpf, hinten halten zwei versenkte M4-Schrauben. Der Akku kommt durch die Flügelöffnung, eine Haube gibt es nicht.
- **Gedruckte Hilfsstege.** Zwei 1,2 mm dünne Leisten je Seite heben die Beulsicherheit der dünnen Schale von 0,97 auf 3,6.
- **Motor direkt am Rumpf.** Er ist auf die Stirn der Rumpfnase geschraubt, seine Glocke dreht frei im Luftstrom. Das kostet rechnerisch rund 6 km/h, hält die Wicklung bei Vollgas aber deutlich kühler als ein eingebauter Motor.
- **Günstiger Antrieb.** Ein Drohnenmotor für gut 20 Euro statt eines teuren Getriebemotors.
- **So offen wie möglich.** ESCape32, EdgeTX, ExpressLRS und nur freie Rechenprogramme.

![Motor direkt an der Rumpfnase (Rendering)](bilder/nase.jpg)

![Schnitt durch die Nase mit Regler und Akku](bilder/nase_schnitt.png)

## Strömungsrechnung

Bei 320 km/h zeigt die 3D-Rechnung praktisch keine Ablösung, und der Flieger ist längsstabil. Bleibt die Strömung nirgends laminar, sind eher 280 bis 300 km/h zu erwarten. Einzelheiten und Grenzen stehen in der [Berechnung](docs/berechnung.md#3d-strömungsrechnung).

![Ergebnisse der 3D-Strömungsrechnung](bilder/stroemung.png)

## Design

Sichtkohle und Plotterfolie statt Lack. Fünf Vorschläge mit Schnittdateien liegen in [dekor](dekor/README.md).

![Fünf Designs (Renderings)](dekor/designs_3d.jpg)

## Loslegen

1. [Einkaufsliste](docs/einkaufsliste.md)
2. [Bauanleitung](docs/bauanleitung.md)
3. [Belegungsplan (PDF)](docs/belegungsplan.pdf)
4. [Berechnungen und Grenzen](docs/berechnung.md)
5. [Alle Optimierungsschleifen](docs/optimierung.md)

Bitte zuerst nur **ein** Formsegment probedrucken, zum Beispiel `leitwerk_A.stl`, und das Ergebnis melden.

![Formen mit Laminat (Rendering)](bilder/formen.jpg)

## Hier brauchen wir euch

| Offene Frage | Was hilft |
|---|---|
| **Ruderflattern:** mit steifer Anlenkung rechnerisch ab 468 km/h, mit weicher schon ab 301 km/h, mit lockerer Leitwerksflosse ab 212 km/h | Nachrechnung, Standschwingversuch, Messwerte echter Anlenkungen |
| **Formen:** Wie glatt wird eine gedruckte Form wirklich? | Probedrucke, Messung der Welligkeit, Tipps zu Füller und Trennmittel |
| **Flügellippe:** soll rund 600 N aufnehmen | Belastungsversuch am Probestück |
| **3D-Strömungsrechnung:** ohne Propellerstrahl und ohne laminare Strömung gerechnet | Nachrechnung mit Umschlagmodell und Propeller |
| **Antrieb:** Ströme und Motortemperatur sind nur gerechnet | Messungen im Flug und am Stand, Motortemperatur mit der geschlossenen Nase, passendes Mittelstück für die M5-Welle |
| **Anlenkung am Leitwerk:** konstruiert, aber noch nicht gebaut und gemessen | Messung von Spiel und Steifigkeit an einem Probeaufbau |

Wie du mitmachst, steht in [CONTRIBUTING.md](CONTRIBUTING.md). Auch Kritik und schlechte Messwerte sind ausdrücklich willkommen.

## Sicherheit

**Dieses Modell ist nichts für Einsteiger.** Bei Höchsttempo trägt es rund 5000 Joule, das kann Menschen töten. Lass den Entwurf vor dem Bau von jemandem prüfen, der sich mit schnellen Modellen auskennt. Die Prüfungen vor dem Erstflug stehen in der [Bauanleitung](docs/bauanleitung.md#7-prüfen-vor-dem-erstflug) und sind nicht freiwillig. Fliege nur auf geeignetem Gelände, versichert, mit großem Abstand zu Menschen und nach den Regeln deines Landes. Nachbau und Betrieb erfolgen auf eigene Verantwortung.

## Verwendete Werkzeuge

[AeroSandbox](https://github.com/peterdsharpe/AeroSandbox) und [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil), [XFOIL](https://web.mit.edu/drela/Public/web/xfoil/), [SU2](https://github.com/su2code/SU2), [OpenFOAM](https://www.openfoam.com/), [CalculiX](http://www.calculix.de/), [Manifold](https://github.com/elalish/manifold), [Blender](https://www.blender.org/)

## Lizenz

| Teil | Lizenz |
|---|---|
| Konstruktion, STL, CAD, Profile | CERN-OHL-S-2.0 |
| Skripte in `berechnung/` | MIT |
| Texte und Bilder | CC BY-SA 4.0 |

Kurz: Bauen, ändern und verkaufen ist erlaubt. Wer geänderte Konstruktionen weitergibt, muss sie ebenfalls offenlegen.

## English summary

open speedAIr is an open-source electric speed plane with a 1.6 m wingspan and about 1.18 kg flying weight. Wing, fuselage and V-tail are hand laminated in carbon fibre, using moulds from an ordinary filament 3D printer (245 mm cube is enough). The design was developed with the help of an AI in 70 optimisation loops. **It has not been built or flown yet.** All figures are calculated, including about 320 km/h in level flight. Test prints, independent flutter and strength checks, and criticism are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
