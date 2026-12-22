# Sources – Lenovo ThinkPad X390

IDs are used in `disassembly.yaml`. Accessed 2026-12-17 and 2026-12-22. HMM printed page = PDF page − 6.

| ID | URL | What it gave | Status |
|---|---|---|---|
| LEN-X390-HMM | https://download.lenovo.com/pccbbs/mobiles_pdf/tp_t490s_x390_hmm_en.pdf | Official Hardware Maintenance Manual "T490s and X390" (2nd ed., Apr 2020). Disable built-in battery in UEFI (p.69-70); 1020 base cover 5 captive screws (p.72); 1060 fan (p.76-77); 1080 battery: connector, 4x M2x4.5 black nylon-coated, 0.181 Nm (p.79-80); 1170 system board X390: prereqs, 15 connectors, 4x M2x3 + 2x M2x2.2 (p.91-94); 1190 LCD unit: 6x M2.5x4.5, 0.294 Nm (p.96-97) | stored in `manuals/` |
| LEN-X390-UG | https://download.lenovo.com/pccbbs/mobiles_pdf/t490s_x390_ug_v2_en.pdf | User Guide. Outer size 312 x 217.2 mm (PDF p.15), used to scale the screw positions | stored in `manuals/` |
| IFIXIT-145613 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Battery+Replacement/145613 | 5 captive Phillips #0 base-cover screws, 4x 5.2 mm battery screws (length conflicts with HMM), photos | ok |
| IFIXIT-148344 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Display+Replacement/148344 | LCD panel removal photos | ok |
| IFIXIT-148346 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Motherboard+Replacement/148346 | motherboard: text says 11 screws, but its photo also circles empty holes and the 4 fan holes. High-resolution photos used for positions | ok |
| IFIXIT-145642 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Fan+Replacement/145642 | fan: unplug, 4 screws, lift | ok |
| IFIXIT-148345 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+SSD+Replacement/148345 | SSD | listed |
| IFIXIT-145649 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Speaker+Replacement/145649 | speaker | listed |
| PCSUPPORT | https://pcsupport.lenovo.com/ (X390 product page) | — | blocked to scripts |
| GENERAL-PRACTICE | (no document) | Holding the power button about 10 s to force a laptop off. Only used in step T01b | not from a manual |

## How the screw positions were made (2026-12-22)

1. High-resolution iFixit photos (guides listed above) were corrected for camera perspective with the official outer dimensions.
2. They were compared with the vector drawings in the Lenovo HMM (true isometric). 16 screws: median difference 2.7 mm.
3. `tools/check_guide.py` draws them in `screw_map.svg`.

They are measurements from pictures, not manufacturer data. Always confirm with a camera inside `tol_mm`.
