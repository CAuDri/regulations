# CAuDri traffic signs and road markings

The official SVG files of the traffic signs, road surface markings and landmarks used in the CAuDri regulations and at the CAuDri-Challenge.

| Folder | Content |
|---|---|
| `signs/` | traffic signs |
| `markings/` | road surface markings and single digits of the markings in `markings/numbers/` |
| `landmarks/` | landmark signs |

## Sizes

Every file has its real size: `width` and `height` are given in mm. Print at **100 %** (no "fit to page" or similar) to get the correct size.
The signs use a `viewBox` in pixels at 400 dpi (15.748 px/mm) and the markings and landmarks use a `viewBox` in mm.

| Files | Size (mm) |
|---|---|
| `signs/speed_limit_*_beginning`, `signs/speed_limit_*_end`, `signs/crosswalk`, `signs/parking`, `signs/expressway_*`, `signs/stop`, `landmarks/landmark_*` | 150 x 150 |
| `signs/yield`, `signs/uphill_grade_10`, `signs/downhill_grade_10` | 150 x 131.668 |
| `signs/barred_area`, `signs/priority`, `signs/turn_left`, `signs/turn_right`, `signs/no_passing_*`, `signs/sharp_turn_left`, `signs/sharp_turn_right` | 100 x 100 |
| `signs/sharp_turn_left_long`, `signs/sharp_turn_right_long` | 300 x 100 |
| `markings/speed_limit_*_beginning_marking` | 150 x 400 |
| `markings/speed_limit_*_end_marking` | 200 x 500 |
| `markings/turn_left_marking`, `markings/turn_right_marking` | 70 x 500 |
| `markings/numbers/number_0_marking` ... `number_9_marking` | 60 x 400 |

## Sources

The files originate from the sources below, but **may be slightly altered** (e.g. resized to the sizes above, cleaned up, mirrored, etc.).

### Traffic signs (`signs/`)

Official German traffic signs (StVO) from
[Wikimedia Commons, Category: SVG traffic signs of Germany](https://commons.wikimedia.org/wiki/Category:SVG_traffic_signs_of_Germany).
Official German traffic signs are official works under § 5 UrhG and are in the public domain.

| File | StVO sign (Wikimedia Commons) |
|---|---|
| `barred_area` | Zeichen 208 - Dem Gegenverkehr Vorrang gewähren! |
| `crosswalk` | Zeichen 350-10 - Fußgängerüberweg (rechts) |
| `downhill_grade_10` | Zeichen 108-10 - Gefälle |
| `uphill_grade_10` | Zeichen 110-10 - Steigung |
| `expressway_beginning` | Zeichen 331.1 - Kraftfahrstraße |
| `expressway_end` | Zeichen 331.2 - Ende der Kraftfahrstraße |
| `no_passing_beginning` | Zeichen 276 - Überholverbot für Kraftfahrzeuge aller Art |
| `no_passing_end` | Zeichen 280 - Ende des Überholverbotes für Kraftfahrzeuge aller Art |
| `parking` | Zeichen 314 - Parken |
| `priority` | Zeichen 306 - Vorfahrtstraße |
| `stop` | Zeichen 206 - Halt! Vorfahrt gewähren! |
| `yield` | Zeichen 205 - Vorfahrt gewähren! |
| `turn_left`, `turn_right` | Zeichen 209-10 / 209-20 - Vorgeschriebene Fahrtrichtung |
| `sharp_turn_left`, `sharp_turn_right` | Zeichen 625-10 / 625-20 - Richtungstafel in Kurven, 500x500 |
| `sharp_turn_left_long`, `sharp_turn_right_long` | Zeichen 625-11 / 625-21 - Richtungstafel in Kurven, 500x1500 |
| `speed_limit_*_beginning` | Zeichen 274.1 - Beginn einer Tempo 30-Zone |
| `speed_limit_*_end` | Zeichen 274.2 - Ende einer Tempo 30-Zone |

All speed limit signs (10-90 km/h) use the `Zeichen 274.1` and `Zeichen 274.2` sign as template. All digits are set in the open-source font *Alte DIN 1451 Mittelschrift* (SIL Open Font License).

### Road markings (`markings/`)

There is no free official source for German road markings (they are defined in the RMS, Richtlinien für die Markierung von Straßen, FGSV). The digits and the turn arrow follow the original files from the Carolo-Cup regulations (TU Braunschweig, appendix A.1.9 "Road Markings", e.g. [Master-Cup_Regulations_211221.pdf](https://www.tu-braunschweig.de/fileadmin/Redaktionsgruppen/Institute_Fakultaet_5/Carolo-Cup/Master-Cup_Regulations_211221.pdf), p. 34). These are close to the official road markings but do not follow them precisely.

### Landmarks (`landmarks/`)

The landmarks use the frame of the CAuDri speed limit signs (`signs/speed_limit_*`) with a QR code that encodes the landmark number.
