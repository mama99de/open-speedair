# Bauanleitung v2

> Diese Anleitung ist am Rechner entstanden und noch nicht erprobt. Bitte melde jede Stelle, an der sie nicht aufgeht. Du solltest schon einmal eine Tragfläche in Formen laminiert haben oder jemanden dabeihaben, der das kann.

**Achsen:** `y = 0` liegt auf der Holmachse. Negative Werte zeigen zur Nase, positive zum Leitwerk.

## 1. Erst ein Probestück

Drucke `leitwerk_A.stl` und laminiere ein Reststück darin. So prüfst du Drucker, Füller, Trennmittel und Harz, bevor mehrere Kilogramm Filament verbraucht sind.

## 2. Formen drucken

- Alle Dateien in `stl/formen` liegen schon richtig: Das Segment steht hochkant, die Formfläche verläuft senkrecht. So liegen die Schichtlinien quer zur Spannweite und es braucht in der Formfläche keine Stützen.
- PETG oder ASA, 3 bis 4 Wände, 10 % Füllung, Schichthöhe höchstens 0,16 mm, Rand (Brim) 8 mm.
- PLA nur, wenn das Harz kühl aushärtet. Es wird ab etwa 55 °C weich.
- Nach dem Druck prüfen: Kippelt das Segment auf einer Glasplatte, neu drucken.

| Bauteil | Dateien |
|---|---|
| Flügel Oberseite | `fluegel_oben_1` bis `_7` |
| Flügel Unterseite | `fluegel_unten_1` bis `_7` |
| Rumpf rechts und links | `rumpf_rechts_1` bis `_4`, `rumpf_links_1` bis `_4` |
| V-Leitwerk, beide Hälften | `leitwerk_A`, `leitwerk_B` |
| Rumpf 2 für 21700, nur vorn, statt `_1` und `_2` | `rumpf21_rechts_1`, `_2`, `rumpf21_links_1`, `_2` |
| Leitwerksverbinder | `verbinderform_unten`, `verbinderform_stempel` |

## 3. Formen zusammensetzen und glätten

1. Segmente mit 8-mm-Stiften ausrichten, auf eine ebene Platte legen und mit M5 verschrauben. Stöße mit wenig eingedicktem Harz verkleben.
2. Mit gespachteltem Füller und langem Schleifklotz glätten. **Hier steckt das Tempo:** Wellen bis 0,1 mm Höhe kosten höchstens etwa 11 % Profilwiderstand, 0,2 mm bei 15 mm Abstand verdoppeln ihn fast.
3. Mit dünnem Harz versiegeln, bis 2000er Körnung schleifen, polieren.
4. Mindestens fünf Lagen Trennwachs, dann PVA-Trennlack.
5. Gedruckte Formen sind selten luftdicht. Für Vakuum die ganze Form in einen Schlauchbeutel stecken.

## 4. Laminieren

Lagen, Zuschnitte und Mengen stehen im [Belegungsplan](belegungsplan.pdf). Die wichtigsten Punkte:

- Handschuhe und gute Lüftung beim Harz, Atemschutz P3 und Absaugung beim Schleifen von Kohle.
- **Flügel:** 80 g Spread Tow, dann Biax 200 g bis 600 mm, außen Spread Tow 100 g, in der Mitte zusätzlich Biax. Danach die Rovings für den Holm.
- **Rumpf:** vorn Glas bis `y = -70`, dahinter Kohle. Funk geht nicht durch Kohle, Empfänger und Antennen gehören in die Glasnase.
- Harz mindestens 24 Stunden aushärten lassen, dann erst entformen. Nachtempern nur außerhalb der gedruckten Form.

## 5. Flügel schließen

1. **Hauptstege** `steg_0` in die Mitte, `steg_1` bis `steg_4` je einmal pro Seite, auf den unteren Holmgurt kleben.
2. **Hilfsstege** `hv1` bis `hv3` (vorn) und `hh1` bis `hh3` (hinten) je einmal pro Seite. Sie müssen auf ganzer Länge mit **beiden** Schalen verklebt sein. Ohne sie beult die Schale beim harten Abfangen ein.
3. **Ruderabschlüsse** `rs1` bis `rs4` mit einer Lage Spread Tow 80 g unter 45° ummanteln und vor der Ruderlinie einkleben.
4. **Schraubbuchsen** bei `x = ±11 mm, y = 58 mm`, **Servowangen** innen auf die **Oberschale** kleben, je zwei Stück links und rechts neben jedes Flügelservo. Servomitte bei `x = ±110 mm` (Wölbklappe, `y` 9 bis 26 mm) und `x = ±356 mm` (Querruder, `y` 7 bis 24 mm).
5. Trocken zusammensetzen, Klebespalt mit Knete prüfen (Soll 0,1 bis 0,5 mm), dann mit Harz und Baumwollflocken verkleben und die Formen verschrauben.
6. **Servoöffnungen** in der Unterschale ausschneiden, 24 × 17 mm und 21 × 17 mm, Ecken gerundet, Rand innen mit einem Streifen Gewebe verstärken. Die Servos liegen flach und parallel zur Unterschale, darüber ein höchstens 0,3 mm dicker Deckel. Nach oben bleiben nur etwa 0,2 mm Luft: vor dem Verkleben mit einem Servo-Dummy prüfen.
7. Ruder entlang der Ruderlinie freischneiden. Trennung zwischen Wölbklappe und Querruder bei 337 bis 340 mm. Scharnier auf der Unterseite, Spalt oben mit Spaltband abdecken. **Ein offener Spalt kostet rechnerisch bis zu 17 km/h.**

## 6. Rumpf, Leitwerk und Einbau

![Befestigung von Flügel und Leitwerk im Schnitt](../bilder/befestigung_skizze.png)

![Befestigung in 3D](../bilder/befestigung_3d.jpg)

1. **Motorspant einlegen, bevor die Rumpfform geschlossen wird.** Er ist eine 3 mm dicke GFK-Platte, gefräst nach `cad/motorspant.dxf`. Anschleifen, entfetten und mit eingedicktem Harz satt auf die nasse Stirnfläche der Nase drücken. Vier gewachste Schrauben M3×25 stecken von außen durch die Löcher in der Stirnwand der Form und halten ihn genau in Lage. Ihre Enden innen mit Wachs oder Knete rund abdecken, sonst stechen sie den Schlauch an. Die vier Fenster und das Mittelloch mit Knete füllen, nach dem Entformen die Haut darüber von außen aufschleifen.
2. **Rumpf aufblasen:** Beide Formhälften nass auslegen, an der Naht auf einer Seite 8 bis 10 mm Gewebe überstehen lassen. Dünnen Folienschlauch einlegen und hinten durch den runden **10-mm-Kanal** der Form herausführen. Der Kanal beginnt 8 mm hinter dem Rumpfende und ist rund 37 mm lang. Dort das Schlauchende auf ein Stück Rohr binden und den Druckminderer anschließen. Das Laminat nur etwa 10 mm über das Rumpfende hinaus legen, damit der Kanal frei bleibt. Form schließen, der Überstand legt sich innen über die Naht. Langsam auf höchstens 0,3 bar aufblasen, mit Druckminderer, und bis zum Aushärten halten. **Vorher ohne Laminat mit Schutzbrille probieren:** Wie viel Druck die gedruckten Formen aushalten, ist nicht erprobt. Schlauch danach nach hinten herausziehen, Rohrende bei `y = 640 mm` absägen.

   ![Hinteres Formteil mit dem Kanal für den Schlauch](../bilder/schlauchkanal.jpg)

3. Flügelausschnitt nach dem 3D-Modell anzeichnen und lieber zu klein schneiden. Vorn bleibt eine 8 mm lange **Lippe** stehen.
4. **Lippe bauen. Sie hält den Flügel, also hier nicht sparen.** Rund zehn Lagen Kohlegewebe 200 g/m² (0/90°), 40 mm breit, innen unter die Rumpfhaut laminieren. Die Lagen laufen gestaffelt 15 bis 40 mm weit nach vorn in den Rumpf. Dann sofort den in Trennfolie gewickelten Flügel einsetzen und hinten verschrauben: Die Lippe formt sich genau an der Nase ab. Fertig mindestens 2 mm dick. Kohleschnipsel in Harz reichen dafür **nicht**. **Rahmen um die Flügelöffnung, Pflicht:** Drei Lagen Kohlegewebe 200 g/m² (0/90°), 14 mm breit, innen rund um die Öffnung laminieren, von der Lippe bis hinter die Schrauben (`y` −78 bis 69 mm). An den Ecken der Lippe durchlaufen lassen, nicht dort stoßen. Ohne ihn kann die Rumpfhaut neben der Lippe reißen.
5. **Zentrierkeile** unter den Flügel kleben, **Mutternplatte** mit M4-Einsätzen von innen in den Rumpf harzen. Die Einsätze **von unten** in die Platte einschmelzen, sonst ziehen die Schrauben sie heraus. Als Schrauben **M4×12** verwenden: Sie enden bündig mit der Platte. Längere ragen dem Akku entgegen. Vor dem Einkleben prüfen, dass sie ganz im Einsatz greifen.
6. **V-Leitwerk:** mit durchgehendem Verbinder, siehe [Abschnitt 6a](#6a-leitwerksverbinder).
7. **Servobrett** mit beiden Leitwerksservos bei `y = 162 mm` durch die Flügelöffnung einsetzen.
8. **Motor direkt an den Rumpf schrauben:** Drohnenmotoren werden am Boden verschraubt, vorn dreht die Glocke. Der Motorboden liegt flach an der Stirn des Rumpfs, die Glocke bleibt frei im Luftstrom. Vier Schrauben **M3×8 mit 0,5-mm-Scheibe von innen**, etwa 4 mm Gewinde greifen in den Motor. Prüfen, dass keine Schraube die Wicklung berührt und die Glocke sich frei dreht, Schraubensicherung verwenden.
   Dafür braucht man einen Kugelkopf-Inbus 2,5 mm mit rund 150 mm langem Schaft und höchstens 16 mm dickem Griff: Der Schaft reicht durch den Rumpf nach vorn, der Griff liegt in der Flügelöffnung. Akku, vorderer Akkuanschlag und Regler sind dabei draußen. Die drei Motorkabel gehen durch eines der vier Fenster nach hinten.
   Durch die Fenster strömt die Kühlluft in den Rumpf. **Höchstens ein Fenster mit Kabeln belegen, die anderen freihalten.**
9. **Propeller:** Mittelstück auf die Welle bis an die Glocke schieben und mit M5-Stoppmutter festziehen. Die Mutter muss voll im Gewinde sitzen. Ein Mittelstück nur auf der Wellenspitze zu klemmen ist lebensgefährlich: An jedem Blatt ziehen bei voller Drehzahl rund 1.100 N, so viel wie 110 kg.
10. **Regler:** Die Motorkabel sind 300 mm lang und reichen bis aus der Flügelöffnung. Dort anlöten oder mit 4-mm-Steckern verbinden, isolieren, dann den Regler nach vorn hinter den Motor schieben (Mitte bei `y = -152 mm`) und mit Klettband sichern. Seitliche Einlässe gibt es nicht mehr. Auslass unten hinter dem Flügel 29 × 7 mm nach dem Entformen ausschneiden.
11. **Akku** aus zwei Dreierblöcken mit biegsamer Verbindung, damit er durch die Flügelöffnung passt. Jede Zelle bekommt einen Isolierring am Pluspol, der Pack GFK-Platten an den Enden und Schrumpfschlauch rundum. Schacht zusätzlich mit Glasgewebe auskleiden: Kohle leitet, ein durchgescheuerter Akku brennt. Temperaturfühler zwischen die Zellen legen.
12. **Akkuanschläge** vorn und hinten einharzen, sobald die richtige Lage feststeht, und den Akku mit Klettband sichern. Rutscht er 40 mm nach hinten, beim 21700-Akku schon 31 mm, ist die ganze Stabilitätsreserve weg. Die Anschläge liegen ringsum an der Rumpfwand an und werden dort mit eingedicktem Harz verklebt, vorher anschleifen. **Vorn ist der Anschlag herausnehmbar**, sonst kommt man nicht mehr an Regler und Motorschrauben: Verklebt wird nur der `haltering`, und zwar vor dem Bau der Lippe, hochkant eingeführt und drinnen gedreht. Der Anschlag sitzt dahinter und wird mit zwei Schrauben M3×6 in zwei M3-Einsätze im Ring geschraubt. Beim Aufprall drückt der Akku ihn gegen den Ring, nicht gegen die Schrauben. Vor dem Bau der Lippe ausprobieren, ob er sich noch ausbauen lässt. Hinten 1 mm Moosgummi zwischen Akku und Anschlag. Zum Schluss mit 25 kg gegen jeden Anschlag drücken. Dateien: `haltering`, `akkuanschlag_vorn`, `akkuanschlag_hinten`, für Rumpf 2 mit der Endung `_21700`.

    ![Nase, Motor und Akkuhalterung](../bilder/nase_schnitt.png)
13. Akku verschieben, bis der **Schwerpunkt** stimmt: 38 mm hinter der Flügelnase in Rumpfmitte (`y = -8 mm`, Akkumitte dann bei `y = -48 mm`, beim 21700-Rumpf bei `y = -36 mm`). Rechnerisch passt das ohne Blei, eingezeichnet ist der Akku 1 bis 2 mm weiter vorn. Nie weiter hinten beginnen.

### Einstellwerte für den Anfang

| Ruder | Normal | Schnellflug | Landung |
|---|---|---|---|
| Querruder | ±10° | ±4° | ±10° |
| V-Leitwerk | ±12° | ±4° | ±12° |
| Wölbklappe / Querruder nach unten | 0° / 0° | 0° / 0° | **+10° / +4°** |

Mit der Landestellung reißt die Strömung rechnerisch zuerst innen ab. Ohne Klappen passiert das fast überall gleichzeitig, dann kippt der Flieger leicht über einen Flügel. 

**Strombegrenzung des Reglers auf 55 A Akkustrom einstellen, bevor der Motor zum ersten Mal läuft.** Beim Beschleunigen um 200 bis 240 km/h würde der Antrieb sonst rechnerisch 75 bis 90 A ziehen. Das ist mehr, als Zellen (60 A) und Motor (70 A für 30 s) vertragen. Achtung: Bei Teilgas fließt im Motor mehr Strom als im Akku. Mit 55 A am Akku sind es bis 69 A im Motor, deshalb nicht höher stellen. Zusätzlich im Sender eine Gasstufe für höchstens 45 A anlegen, das ist der Dauerbetrieb. Unterspannungsabschaltung auf 2,8 V je Zelle stellen.

## 6a. Leitwerksverbinder

![Verbinder einschieben, ausrichten und verkleben](../bilder/leitwerksverbinder.png)

Der Verbinder kommt in den **fertigen** Rumpf.

1. **Verbinder pressen:** `verbinderform_unten` und `verbinderform_stempel` gut wachsen. Außen zwei Lagen Spread Tow 80 g unter 45° als Hülle, darin rund 21 Rovings 16k, 11 cm lang, durchgehend über den Knick. Stempel mit vier Schrauben M5 bis zum Anschlag anziehen, das ergibt 10 × 3 mm. Der Knick ist die schwächste Stelle: Keine Lufteinschlüsse, keine Welligkeit. Einen zweiten Verbinder mitlaminieren und bis zum Bruch belasten.
2. **Schlitze feilen:** links und rechts mitten in den Profilansatz, 10,5 mm lang (`y = 580,8 bis 591,2 mm`) und außen 4,4 mm hoch. Innen nach oben auf rund 4,6 mm abschrägen, sonst lässt sich der Verbinder nicht mitdrehen. Bohrungen 2,7 mm für die Passstifte bei `y = 600 mm`.
3. **Gestängerohre und Stopfen:** Links und rechts je ein schräges Loch 2,6 mm bei etwa `y = 585 mm` auf Höhe `z = 10 mm` bohren, unter dem Schlitz und 12° nach hinten außen geneigt. Zwei Führungsrohre (außen 2,5 mm) durch `stopfen` stecken, von hinten einschieben und die Enden durch die Löcher nach außen führen. Der Stopfen endet bei `y = 575 mm`, also 6 mm vor den Schlitzen. Rohre nach dem Verkleben außen bündig abschneiden. **Die Führungsrohre müssen im Rumpfrohr alle 80 bis 100 mm festgeklebt sein.** Ohne diese Stützen knickt der 1,2-mm-Draht rechnerisch schon bei 1,5 N aus, im Test aus Abschnitt 7 wirken 3,7 N. Mit Stützen sind es rund 20 N.
4. **Trocken einsetzen:** Verbinder waagrecht durch den ersten Schlitz schieben, am Knick mitdrehen, mittig stellen. Je Seite einen Passstift (CFK 2,5 mm, 16,5 mm lang) einschieben. Alles wieder heraus, Klebeflächen anschleifen und entfetten.
5. **Ausrichten:** Verbinder und Stifte einsetzen, Rumpf in `verbinder_klebehilfe` legen, mit Gummis durch die Schlitze der Klebehilfe sichern. Klebehilfe vorher wachsen.
6. **Verkleben:** Heck nach oben. Rund 3 ml Mumpe (Harz mit Baumwollflocken, so steif wie Zahnpasta) mit einer Spritze von hinten einfüllen. Die Spitze zuerst bis zum Stopfen schieben und beim Füllen zurückziehen, bis die Stifte ganz umschlossen sind. Austretende Mumpe an den Schlitzen abwischen.
7. **Aushärten:** Klebehilfe flach auf den Tisch stellen, Flügel montieren, beide Flügelspitzen auf gleiche Höhe bringen. 24 Stunden liegen lassen.
8. **Flossen anpassen:** In jede Flosse beim Verkleben der Schalen einen `flossenkern` einsetzen. Seine Rinne ist absichtlich etwas größer als der Verbinder. Wenn der Verbinder im Rumpf fest ist, Arme und Stifte dünn mit Trennfolie umwickeln, auch den Profilansatz abdecken, möglichst ohne Wachs. Rinne mit Mumpe füllen, Flossen aufschieben, bündig an den Profilansatz drücken und aushärten lassen. Danach abziehen und die Folie entfernen. So sitzen die Flossen spielfrei, die Last trägt die Passung und nicht der Klebstoff.
9. **Flossen sichern:** Der Klebstoff ist das Einzige, was die Flosse gegen Herausrutschen hält, und auf Wachs hält er nicht. Deshalb Fuge, Arme und Stifte vorher gründlich entwachsen, anschleifen und entfetten. Flossen aufstecken, an der Trennfuge mit wenig Klebstoff sichern, aushärten lassen. Dann an jeder Flosse mit 3 kg nach außen ziehen. Vor jedem Flugtag prüfen, ob beide fest sitzen und nichts wackelt.

## 6b. Ruderanlenkung am Leitwerk

![Ruderhorn, Gabelkopf und Austritt des Gestänges](../bilder/anlenkung.png)

1. **Scharnier auf der Oberseite**, also auf der Innenseite des V. Unten einen Keil freischneiden, damit das Ruder ±12° ausschlagen kann. Nur so ergibt sich der volle Hebel von 9,5 mm.
2. **Ruderhörner** nach `cad/ruderhorn.dxf` aus 1,5 mm GFK sägen. Schlitz 2 mm neben der Ruderwurzel, um 9° nach hinten außen gedreht, damit das Horn in Richtung des Gestänges steht. Mit eingedicktem Harz einkleben, das Loch liegt genau unter der Scharnierlinie.
3. **Draht** 1,2 mm Federstahl, hinten auf 12° vorgebogen. Innen im Führungsrohr höchstens 0,2 mm Luft, sonst entsteht Spiel und damit Flattergefahr.
4. **Gabelköpfe M2** aus Stahl, hart angelötet oder mit Lötmuffe, immer mit Sicherungsring. Zum Abziehen der Flosse nur aushängen.
5. **Servohebel** 4 bis 5 mm, das innerste Loch. Dann nutzt das Servo rund 25° Weg und sein Spiel wirkt nur halb.
6. Danach den Test aus Abschnitt 7 machen.

## 7. Prüfen vor dem Erstflug

Diese Punkte sind nicht freiwillig. Fällt einer durch, wird nicht geflogen.

**Anlenkung (gegen Flattern).** Servos einschalten, Ruder in Mittelstellung, Gewicht hinter dem Scharnier anhängen, Ausschlag an der Hinterkante messen:

| Ruder | Gewicht | Abstand vom Scharnier | Hinterkante darf nachgeben |
|---|---|---|---|
| Querruder | 300 g | 20 mm | höchstens 0,3 mm |
| Wölbklappe | 500 g | 25 mm | höchstens 0,4 mm |
| V-Leitwerk | 300 g | 12 mm | höchstens 0,3 mm |

**Leitwerksflossen.** Ruder festsetzen, 300 g auf die Scharnierlinie nahe am Rumpf hängen: Die Flosse darf dort höchstens 0,3 mm nachgeben und kein Spiel haben. **Eine lockere Flosse kann rechnerisch schon ab 212 km/h flattern, damit wird nie geflogen.**

Dazu darf an keinem Ruder Spiel fühlbar sein. Hilft bei zu viel Nachgeben: kurzer Servohebel (4 bis 5 mm), langes Ruderhorn (8 bis 10 mm), dickeres Gestänge, am Leitwerk zuerst die Führungsrohre im Rumpf besser abstützen. Gibt ein Ruder bis zum Doppelten nach, gelten höchstens **250 km/h**. Gibt es noch mehr nach oder ist Spiel fühlbar, wird nicht geflogen.

**Flügel mit Rumpf belasten.** Flügel fertig verschraubt, Flieger auf den Rücken legen, Rumpf vor und hinter dem Flügel unterstützen. So werden Lippe und Schrauben mitgeprüft. Sandsäcke gleichmäßig verteilen, innen mehr als außen, langsam steigern:

| Stufe | Gesamtgewicht | Danach erlaubt |
|---|---|---|
| 1 | 45 kg | bis 250 km/h, sanfte Kurven |
| 2 | 90 kg (volle Grenzlast) | bis 360 km/h |

Mit dem 21700-Rumpf bleibt die Prüflast gleich, erlaubt sind dann höchstens 68 g statt 80 g.

Es darf weder knacken noch etwas bleibend verformt sein, die Lippe danach auf weiße Stellen und Risse prüfen. Schutzbrille tragen, niemand steht unter oder neben dem Flügel.

**Weitere Punkte**
- Schwerpunkt, Ruderrichtungen und Failsafe (Motor aus) prüfen
- Reichweitentest mit eingebautem Akku
- **Es gibt keinen Scharfschaltstecker: Sobald der Akku steckt, kann der Motor anlaufen.** Bei allen Arbeiten am Boden Propellerblätter abnehmen oder Akku abstecken, keine losen Ärmel oder Bänder in der Nähe der Nase
- Standlauf 10 s Vollgas, nie in der Propellerebene stehen: Strom höchstens 55 A, Motor, Regler und Akku danach höchstens handwarm
- Alle Schrauben mit Sicherungslack
- Im Sender einen eigenen Schalter „Motor aus“ anlegen und prüfen, dass Regler und Failsafe bei fehlendem Signal nicht anlaufen
- Reihenfolge üben: Sender an, Schalter auf „Motor aus“, ein Helfer hält den Rumpf hinter dem Flügel, niemand in oder vor der Propellerebene. Dann Akku anstecken, Flügel einschieben und verschrauben. Erst am Start freigeben. Nach der Landung zuerst „Motor aus“, dann Flügel lösen und Akku abstecken

## 8. Erstflug und Herantasten

1. Erste Flüge mit höchstens halbem Gas, hoch und weit weg. Tempo und Akkutemperatur per Telemetrie ansagen lassen. Erst Strömungsabriss in sicherer Höhe erfliegen.
2. Tempo in Stufen von rund 30 km/h steigern, nach jeder Stufe landen und Anlenkungen, Klebestellen und Schrauben kontrollieren.
3. **Nie schneller als 250 km/h, auch nicht im Sturzflug**, solange Stufe 2 der Belastung und der Anlenkungstest nicht bestanden sind. Danach höchstens 360 km/h. Aus dem Sturzflug nur sanft abfangen.
4. Bei Brummen oder Flattern sofort Gas weg und sanft ziehen, landen, nicht weiterfliegen.
5. **Vollgas höchstens 30 Sekunden**, danach mindestens eine Minute mit wenig Gas. Bei 55 A erwärmen sich die Zellen rechnerisch um rund 12 °C in 30 Sekunden, die Motorwicklung auf grob 90 bis 120 °C. Ab 60 °C Akkutemperatur landen.

## 9. Akku laden und lagern

Nur mit Balancer und Lithium-Ionen-Programm bis 4,2 V je Zelle laden, höchstens 3 A, außerhalb des Fliegers, auf feuerfester Unterlage und nie unbeaufsichtigt. Nach einem Absturz den Pack draußen beobachten und nicht wieder verwenden, wenn eine Zelle verformt ist.
