# Sources – HP EliteBook 840 G5

IDs are used in `disassembly.yaml`. Accessed 2026-12-17 and 2026-12-26. MSG page numbers = PDF page.

| ID | URL | What it gave | Status |
|---|---|---|---|
| HP-840G5HC-MSG | https://kaas.hpcloud.hp.com/pdf-public/pdf_13037776_en-US-1.pdf | Official HP Maintenance and Service Guide, EliteBook 840 G5 / 846 G5 **Healthcare Edition**. Bottom cover 5 + 2 inset captive (p.42-43); SSD, memory, WLAN, WWAN (p.44-50); keyboard (p.51-53); battery: cable first, 5x Torx T8 2.0x4.0, rotate out (p.55-56); heat sink (p.57-59); RTC (p.60); fan (p.71-72); system board 3 + 4x M2.5x3.0 (p.73-76); display 5x M2.5x5.0 (p.77-82) | stored |
| HP-SUPPORT-840G5 | https://support.hp.com/ie-en/product/setup-user-guides/hp-elitebook-840-g5-notebook-pc/model/2100227884 | Lists the standard 840 G5 MSG (9.28 MB) | page loaded, guide list did not (403s) |
| HP-OLD-LINK | https://h10032.www1.hp.com/ctg/Manual/c05922740.pdf | Old link to the standard MSG (from HP community) | 404 |
| MANUALMACHINE | https://manualmachine.com/hp/elitebook846g5/21245026-maintenance-and-service-manual | Third-party copy of standard MSG | not used |
| IFIXIT-109893 | https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Back+Cover+Replacement/109893 | 5 screws (3x 10 mm + 2x 7 mm) + 3 captive bottom, Phillips #1, pry from hinge side | count differs from HP |
| IFIXIT-109791 | https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Battery+Replacement/109791 | battery 4 mm screws with **T9** Torx, then connector | driver conflicts (HP: T8) |
| IFIXIT-123530 | https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Keyboard+Replacement/123530 | keyboard: 2 screws marked KB, clips, ribbons. Its overview photo shows a 50 Wh battery that matches the HP guide and was used for the positions | ok |
| IFIXIT-132519 | https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Fan+Replacement/132519 | fan: 4 screws from the top, 2 from below, plug | count differs from HP (5 + 2) |
| IFIXIT-109792 | https://www.ifixit.com/Guide/HP+EliteBook+840+G5+RAM+Replacement/109792 | memory modules | ok |
| GENERAL-PRACTICE | (no document) | Holding the power button about 10 s to force a laptop off. Only used in step T01b | not from a manual |

## iFixit photos that seem to show another laptop

The iFixit guides are titled 840 G5, but the photos in the battery, memory and SSD guides show a 56 Wh TT03XL battery with 4 screws. HP lists only a 50 Wh battery with 5 screws for the 840 G5. When those photos are scaled to 326 x 234 mm, distances between the same parts on the board come out 11 % too small. Scaled to about 371 x 252 mm, the size of the 15.6-inch 850 G5 (from memory, not from a stored document), they agree within 1 %. So that laptop is probably an 850 G5. This also explains the different cover screws and the Torx T9.

## How the screw positions were made (2026-12-26)

The overview photo from IFIXIT-123530 was corrected for camera perspective with `tools/measure_positions.py` and the official outer size (326.0 x 234.0 mm, HP guide PDF p.103). Calibration error 3.0 px. The cover screws were checked against HP's drawing on p.43. The board screws with `tol_mm: 12` come from HP's drawings on p.74-75 alone.

They are measurements from pictures, not manufacturer data. Always confirm with a camera inside `tol_mm`. `tools/check_guide.py` draws them in `screw_map.svg`.
