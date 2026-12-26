# Sources – Lenovo ThinkPad T470

IDs are used in `disassembly.yaml`. Accessed 2026-12-17 and 2026-12-26. HMM printed page = PDF page − 6.

| ID | URL | What it gave | Status |
|---|---|---|---|
| LEN-T470-HMM | https://download.lenovo.com/pccbbs/mobiles_pdf/t470_hmm_en.pdf | Official HMM. Disable built-in battery (p.72); removable battery (p.72-73); base cover 6 captive screws + release order (p.74-75); 1120 built-in battery: table says 3x M2x3, figure shows 2 (p.89-90); fan (p.92-93); 1160 system board 6x M2x3 (p.94-96); 1200 LCD unit 5x M2.5x4, 0.293 Nm (p.99-100) | stored |
| LEN-T470-UG | https://download.lenovo.com/pccbbs/mobiles_pdf/t470_ug_en.pdf | User guide | stored |
| IFIXIT-140359 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Bottom+Cover+Replacement/140359 | 6 captive screws, Phillips #1, release battery-bay clips first | agrees |
| IFIXIT-141262 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Internal+Battery+Replacement/141262 | 2x 5 mm battery screws | conflicts with HMM table (3) |
| IFIXIT-141430 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Display+Assembly+Replacement/141430 | display assembly | listed |
| IFIXIT-141261 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Motherboard+Replacement/141261 | motherboard | listed |
| IFIXIT-140858 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Coin+Cell+Battery+Replacement/140858 | coin cell | listed |
| IFIXIT-141431 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+TrackPad+Replacement/141431 | trackpad: 4 screws 4 mm, taken out through the top | ok |
| IFIXIT-141428 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Power+Button+Board+Replacement/141428 | power-button card photo | ok |
| IFIXIT-141288 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Fingerprint+Reader+Replacement/141288 | fingerprint reader photo | ok |
| GENERAL-PRACTICE | (no document) | Holding the power button about 10 s to force a laptop off. Only used in step T01b | not from a manual |

## How the screw positions were made (2026-12-26)

High-resolution iFixit photos were corrected for camera perspective with `tools/measure_positions.py` and the official outer size (336.6 x 232.5 mm, user guide PDF p.29). Photos used: iFixit images 6HAC32Qsg6aKhlkG, IMQKns5rIi2mIjQg and raBnBJANgpmYoREp. The smart-card reader was not visible, so its two screws are the T480 values.

They are measurements from pictures, not manufacturer data. Always confirm with a camera inside `tol_mm`. `tools/check_guide.py` draws them in `screw_map.svg`.
