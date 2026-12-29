# Optimierungsschleifen

73 Schleifen bis v2.8. Auch Irrwege und eigene Fehler stehen hier, damit sie niemand wiederholen muss.

| Nr. | Thema | Ergebnis |
|---|---|---|
| 1–2 | Widerstand aufteilen, 13 bekannte Profile vergleichen | Flügel macht rund zwei Drittel aus. Am besten: MH 54, NACA 1408, RG 14, MH 43 |
| 3 | Eigenes Profil ab MH 54, MH 30 und RG 14 | Alle drei Läufe enden bei derselben Form |
| 4–5 | Spannweite, Fläche, Zuspitzung | Wenig Einfluss, rund 4 km/h je dm² |
| 6 | Zellen und Luftschrauben | 6S mit tabless Zellen |
| 7–9 | Rumpf, Leitwerk, Abriss | schlanker Rumpf, V-Leitwerk |
| 10 | Welligkeit der Form | 0,1 mm unkritisch, 0,2 mm teuer |
| 11 | alles zusammen | erster Gesamtstand |
| 12–14 | Holm, Gewicht, Schalendicke | Biaxgelege statt zweier dünner Lagen |
| 15–17 | günstiger Motor ohne Getriebe | Drohnenmotor 3115 |
| 18–20 | Schwerpunkt, Fläche, Leitwerk neu | 16 dm² |
| 21 | kaufbare Klappblätter | 7×12,5 Zoll |
| 22–24 | Leitwerk, Holm, Bauhöhe für Servos | Wurzelprofil auf 8,2 % verdickt |
| 25 | Randbogen geschwungen statt gerade | bessere Auftriebsverteilung |
| 26 | Rumpfquerschnitt, Servos | 3D-Modell neu |
| 27 | V-, Kreuz- und T-Leitwerk im Vergleich | V-Leitwerk bleibt |
| 28 | Flügel als Schalenmodell | Erster Beulwert war ein Rechenartefakt, die Schale außerdem doppelt so dick angesetzt |
| 29 | richtig gerechnet, Rechenverfahren an Platte geprüft | Beulfaktor nur 0,97: zu schwach |
| 30 | Abhilfe verglichen | gedruckte Hilfsstege: Faktor 3,5 bei rund 20 g |
| 31–33 | Hilfsstege im Modell, Lippe, Rumpfrohr | Lippe mindestens 2 mm, wird am Flügel abgeformt |
| 34 | Flattern mit Rudern | Einheitenfehler durch Gegenprobe gefunden und behoben |
| 35–37 | Leitwerkshebel, Leitwerksdicke, Rumpfform | je höchstens 1 km/h: ausgereizt |
| 38–39 | Spalte, Gestänge, Kühlluft, Oberfläche | hier liegen die echten Reserven |
| 40–41 | Senkschrauben, Buchsen, Servohalter, Klebelehre | umgesetzt |
| 42 | Hilfsstege flach druckbar | Querschnittsfehler im CAD behoben |
| 43 | Ruderabschlüsse gedruckt | Festigkeit bestätigt |
| 44–46 | Abhilfe gegen Flattern gesucht | Draht in der Rudernase bringt wenig. Lösung: Abschluss mit Kohle ummanteln, Anlenkung prüfen, 340 km/h Grenze |
| 47 | Spitzen von Flügel und Leitwerk gerundet | stumpfer Stummel beseitigt |
| 48 | 13 Randbögen und 8 Leitwerksspitzen verglichen | Flügel liegt auf dem Optimum (Unterschiede unter 0,2 %), Leitwerksspitze auf 75 mm Länge gerundet. Klappenstellung für sichere Landung gefunden |
| 49 | Sicherheitsprüfung durch einen zweiten, unvoreingenommenen KI-Durchgang | sieben Mängel gefunden: Motor falsch herum gelagert, Akku zu eng an der Kohle, kein Scharfschaltstecker, Akku ungesichert, zu lange Vollgaszeit, Lippe zu schwach geplant, Tempogrenze nicht messbar. Alle im Entwurf oder in der Anleitung geändert, kostet 1 km/h |
| 50 | Flattern des ganzen Fliegers | gegenläufige Querruder sind kritischer als gedacht: 353 km/h |
| 51 | mehr Gewebe gegen Flattern | bringt nur rund 10 % |
| 52 | steifere Anlenkung | 526 km/h und mehr. Der Werkbanktest wurde entsprechend verschärft |
| 53 | Antriebsströme neu gerechnet, Akku- und Motorstrom getrennt | Teilgas belastet den Motor stärker als gedacht: 60 A am Akku wären bis 72 A im Motor |
| 54 | Motortemperatur, eng eingebaut gegen frei | frei rund 40 °C kühler nach 30 s Vollgas, dauerfest bei 45 A |
| 55 | Nase umgebaut: Motor auf offenem Träger vor dem Rumpf | Rumpf 33 mm kürzer, seitliche Einlässe entfallen. Dabei gefunden: Auslass und Steckeröffnung fehlten im 3D-Modell von v1 |
| 56 | Widerstand der offenen Nase | kostet geschätzt 6 km/h, Akku rückt 10 mm nach hinten |
| 57 | Stromgrenze 55 statt 60 A | Motor bleibt unter 70 A, auch mit vollem Akku |
| 58 | Übergang hinter dem Motor geglättet, Träger ohne Stützen druckbar | v2 |
| 59 | Hinweis aus der Praxis: Querruderservo saß neben dem Querruder | Querruder um 63 mm nach innen verlängert (340 statt 403 mm), Wölbklappe entsprechend kürzer |
| 60 | Bauhöhe der Flügelservos nachgemessen | Beide Servos waren 0,06 mm zu hoch, das CAD hatte es nicht gemeldet. Servos nach innen versetzt (110 und 356 mm), Öffnungen in der Unterschale ergänzt |
| 61 | Hinweis aus der Praxis: NACA 0008 am Leitwerk ist veraltet | Eigenes Leitwerksprofil, 7,4 % dick: 4 bis 9 % weniger Profilwiderstand (rund 0,5 km/h) und deutlich bessere Ruderwirkung um die Mitte |
| 62 | Befestigung in 3D durchgesehen | Klebelehre fürs Leitwerk hatte zwei dünne Wände zwischen Rohr und Flosse, damit war sie unbrauchbar. Klebestelle freigestellt |
| 63 | Wunsch aus der Praxis: Leitwerk mit durchgehendem Verbinder und Passstiften, Profilansatz höchstens 1 mm | V-Verbinder aus Kohle, lässt sich seitlich in den fertigen Rumpf einschieben und wird von hinten mit Mumpe verklebt. Rund 8 g mehr am Heck, Akku 16 mm nach vorn |
| 64 | Ruderanlenkung am Leitwerk | Gestänge tritt erst 27 mm vor dem Horn seitlich aus dem Rohr, Hebel 9,5 mm. Eine ganz innen liegende Anlenkung hätte nur rund 5 mm Hebel und damit zu viel Spiel |
| 65 | Zweiter Rumpf für 6 × 21700 | Nur vier Formteile neu. Der erste Entwurf hätte die Zellen umschlossen, aber der Akkublock wäre nicht durch die Öffnung gegangen: 5 mm breiter gebaut. Gleich schnell, rund ein Drittel mehr Flugzeit |
| 66 | Zweite Sicherheitsprüfung, neuer Rumpf und Anlenkung | Akkuanschläge berührten die Wand nicht, Flügelschrauben ragten zum Akku, Stecker kaum greifbar, Führungsrohre ohne Stützen, Kleben auf Wachs. Teile und Anleitung geändert |
| 67 | Motor direkt an den Rumpf geschraubt, Scharfschaltstecker entfällt | Geschlossene Stirn mit eingelegtem GFK-Spant statt gedrucktem Träger. Akku 13 bzw. 5 mm weiter vorn, dadurch kein Blei mehr. Vorderer Akkuanschlag jetzt abschraubbar, sonst wären Regler und Motorschrauben nicht erreichbar |
| 68 | 3D-Strömungsrechnung des ganzen Fliegers | Keine nennenswerte Ablösung, längsstabil, beide Rümpfe gleich gut. Ohne laminare Strömung am Flügel nur 280 bis 300 statt 322 km/h |
| 69 | Flattern neu, mit biegsamen Flossen, Verbinder und seitlicher Rumpfbiegung | Grenze für die alte Vorgabe 413 statt 461 km/h. Test für Querruder und Klappe verschärft, damit 468 km/h. Neuer Test für den Sitz der Flossen |
| 70 | Rumpf an der Flügelöffnung, Servoöffnungen, Verbinderknick, Ruderwirkung | Schwachstelle an den Ecken der Lippe gefunden, Rahmen aus 3 Lagen Gewebe ergänzt. Der Rest hält |
| 71 | Hinweis aus der Praxis: Knick in der Rumpfnase | Hinter dem Motor war der Rumpf erst zylindrisch und wurde dann schnell breiter. Jetzt ein durchgehender Bogen bis zur vollen Breite, bei beiden Rümpfen. Vorn genau 40 mm Durchmesser |
| 72 | Hinweis aus der Praxis: Platz für den Schlauch zum Aufblasen | Die Rumpfform endete hinten mit einem 18 mm kurzen, ovalen Auslauf. Jetzt runder 10-mm-Kanal, Form hinten 27 mm länger |
| 73 | Mutternplatte nachgemessen | Die Taschen für die M4-Gewindeeinsätze fehlten in der Druckdatei, der Schnitt ging ins Leere. Behoben, wer die Platte schon gedruckt hat, muss sie neu drucken |
