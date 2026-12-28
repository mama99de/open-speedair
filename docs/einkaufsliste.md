# Einkaufsliste

![Teileübersicht mit Einbauorten](../bilder/teile.png)

Preise sind Anhaltswerte vom Dezember 2026, ohne Versand. „geschätzt“ heißt: nicht in einem Shop nachgesehen.

## Antrieb

| Teil | Menge | Preis ca. | Worauf achten |
|---|---|---|---|
| Hobbywing XRotor 3115, **1050 KV** | 1 | 22 € | 126 g, 37,2 × 32 mm, 4–6S, 70 A für höchstens 30 s. Nicht die 900-KV-Version |
| Sequre 28120 **mit ESCape32 und 10-A-BEC** | 1 | 62 € | Gibt es auch mit AM32 oder nur 4-A-BEC. BEC auf 8,2 V stellen, vor dem Anstecken der Servos nachmessen |
| Zellen EVE INR18650-**30PL** | 6 (+1 Reserve) | 4–6 € je Stück, geschätzt | **Nicht mit der 30P verwechseln, die kann nur 30 A.** Gebraucht werden 55 A für 30 Sekunden und 45 A dauernd. Kapazität und Innenwiderstand vor dem Schweißen messen |
| Nur für Rumpf 2, statt der 30PL: **EVE INR21700-40PL**, keine andere 21700-Zelle | 6 | Preis prüfen | Viele 21700-Zellen vertragen 55 A nicht und können Feuer fangen. Nur Originalware vom Fachhändler |
| Klappblätter 7×12,5 Zoll (Speed, z. B. LP2) | 1 Paar | 43 € | **Vor dem Kauf** Drehzahlfreigabe beim Hersteller erfragen: gerechnet sind rund 20.000 U/min, mit vollem Akku bis 22.000. Ohne Freigabe nicht verwenden |
| Spinner 38 mm mit Mittelstück, 5-mm-Bohrung, höchstens 10 mm breit | 1 | 25 €, geschätzt | Das Mittelstück wird wie ein Drohnenpropeller zwischen Motorglocke und M5-Stoppmutter geklemmt. **Freie Wellenlänge am Motor nachmessen, bevor du bestellst** |
| Temperaturfühler am Akku, mit Telemetrie | 1 | 10 €, geschätzt | Pflichtteil |
| Tempomesser mit Telemetrie (Staurohr oder GPS) | 1 | 15–30 €, geschätzt | Pflichtteil, sonst lässt sich keine Tempogrenze einhalten |
| Hochlastkabel, Stecker (mind. 60 A), Nickel/Kupfer für den Akku, Balancerkabel 6S | 1 Satz | 20 €, geschätzt | Zellen von einem Fachbetrieb schweißen lassen, wenn du es nicht sicher kannst |

## Fernsteuerung

| Teil | Menge | Preis ca. | Drehmoment nötig (Sicherheit 2,5) | Servo kann |
|---|---|---|---|---|
| Wölbklappe: **KST X08 Plus V6** | 2 | 43–52 € | 12,9 Ncm | 53 Ncm bei 8,4 V |
| Querruder: **KST X06 V6** | 2 | 40–43 € | 16,1 Ncm | 18 Ncm bei 8,4 V |
| V-Leitwerk: **KST X08 V6** | 2 | 45–49 € | 4,8 Ncm | 28 Ncm bei 8,4 V |
| ExpressLRS-Empfänger mit 6 PWM-Ausgängen | 1 | 20 €, geschätzt | | Versorgung 8,2 V freigegeben? Sonst Spannungsregler vorsehen |

Alle Servos müssen für 8,4 V freigegeben sein. Spielfreiheit ist hier wichtiger als Kraft: Jedes Zehntelgrad Spiel senkt die Flattergrenze. Am Querruder passt nur ein 7 mm hohes Servo. Die Reserve ist dort knapp, deshalb kein schwächeres nehmen.

## Faser und Harz

| Material | Bedarf mit 25 % Reserve |
|---|---|
| Spread Tow 80 g/m² | 1,0 m² |
| Biaxgelege Kohle 200 g/m², ±45° | 0,8 m² |
| Spread Tow 100 g/m² | 0,12 m² |
| UD-Kohle 150 g/m² | 0,1 m² |
| Kohlegewebe 200 g/m², 0/90°, für Lippe und Rahmen der Flügelöffnung | 0,07 m² |
| Kohleroving 16k (oder passende Menge 12k/24k) | 60 m |
| Glasgewebe 100 g/m² und 160 g/m² | je 0,1 m² |
| Laminierharz mit Härter, Topfzeit mind. 45 min | 400 g |
| Dazu | Trennwachs, PVA-Trennlack, Abreißgewebe, Vlies, Vakuumfolie, Baumwollflocken, Kohleschnipsel |

Zusammen grob 150 bis 200 € (geschätzt).

## Drucken

| Material | Bedarf ca. | Wofür |
|---|---|---|
| PETG oder ASA | 6 bis 7 kg | Formen, 3 Wände, 10 % Füllung |
| ASA | 100 g | Stege, Hilfsstege, Halter, Keile |
| GFK-Platte 3 mm | 40 × 40 mm | Motorspant, fräsen nach `cad/motorspant.dxf` |

## Kleinteile

- Formen verschrauben: M5×65 (56 Stück, Flügel), M5×90 (32 Stück, Rumpf), M5×50 (8 Stück, Leitwerk), dazu M5×35 (36 Stück, Segmentstöße), alle mit Mutter und zwei Scheiben. Längen nach dem Probedruck prüfen
- Stahlstifte 6×20 mm (24 Stück, zwischen den Formhälften) und 8×40 mm (36 Stück, zwischen den Segmenten)
- 2 Senkschrauben M4×12 (ISO 10642) und 2 Gewindeeinsätze M4 für die Flügelbefestigung
- 4 Zylinderschrauben M3×8 mit 0,5-mm-Scheiben für den Motor (Gewinde im Motorboden, Lochkreis 19 mm). Sie dürfen höchstens 4 mm in den Motor ragen und keine Wicklung berühren. Dazu ein Kugelkopf-Inbus 2,5 mm mit rund 150 mm Schaft
- 4 Schrauben M3×25 zum Halten des Motorspants beim Laminieren
- CFK-Rundstab 2,5 mm für 2 Passstifte am Leitwerk, 2 Führungsrohre (PTFE oder Nylon) außen 2,5 mm, innen 1,3 bis 1,4 mm, je 45 cm, Federstahldraht 1,2 mm (2 × 50 cm), 4 Gabelköpfe M2 aus Stahl mit Lötmuffe und Sicherungsring, GFK-Platte 1,5 mm für die Ruderhörner, Spritze 10 ml mit etwa 60 mm langer Spitze, höchstens 6 mm dick
- 4 Schrauben M5×65 mit Muttern für die Verbinderform
- 2 Schrauben M3×6 und 2 Einschmelzeinsätze M3 für den vorderen Akkuanschlag
- Moosgummi 1 mm, Klettband 16 mm für den Akku, Schrumpfschlauch und 0,2-mm-GFK-Platten zum Isolieren
- Gestänge M2 oder 1,5-mm-Stahldraht mit spielfreien Köpfen, Ruderhörner aus GFK
- Elastisches Scharnier: Abreißgewebe oder Aramid in der Unterschale, dazu Spaltabdeckband
- Füller zum Glätten der Formen, Nassschleifpapier 240 bis 2000

**Summe:** Antrieb und Fernsteuerung rund 530 €, mit Faser, Harz und Filament rund 800 bis 850 €.
