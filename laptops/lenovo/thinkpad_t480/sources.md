# Sources – Lenovo ThinkPad T480

IDs are used in `disassembly.yaml`. Accessed 2026-12-17 and 2026-12-26. HMM printed page = PDF page − 6.

| ID | URL | What it gave | Status |
|---|---|---|---|
| LEN-T480-HMM | https://download.lenovo.com/pccbbs/mobiles_pdf/t480_hmm_en.pdf | Official HMM. Disable built-in battery (p.70); removable battery latches (p.70-71); base cover: connector cover, loosen captive screws, release hooks (p.72-73); 1120 built-in battery: connector, 2x M2x3, 0.181 Nm (p.85-86); fan, I/O bracket (p.88-89); 1170 system board prereqs + 6x M2x3 (p.91-93); 1210 LCD unit 4x M2.5x4, 0.293 Nm (p.96-97) | stored |
| LEN-T480-UG | https://download.lenovo.com/pccbbs/mobiles_pdf/t480_ug_en.pdf | User guide | stored |
| IFIXIT-139940 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Back+Cover+Replacement/139940 | 6 captive screws, Phillips #1, pry clips | agrees |
| IFIXIT-139942 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Internal+Battery+Replacement/139942 | 2x 4.6 mm battery screws (length conflicts with HMM), connector slides parallel to board | count agrees |
| IFIXIT-139938 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+External+Battery+Replacement/139938 | removable battery | listed |
| IFIXIT-139963 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+CMOS+Battery+Replacement/139963 | coin cell | listed |
| IFIXIT-140579 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+LCD+Assembly+Replacement/140579 | LCD assembly | listed |
| IFIXIT-140250 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Motherboard+Replacement/140250 | motherboard | listed |
| IFIXIT-API | https://www.ifixit.com/api/2.0/wikis/CATEGORY/Lenovo_ThinkPad_T480 | guide list (used to find the guides above) | ok |
| IFIXIT-140277 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Trackpad+Replacement/140277 | trackpad: 4 screws 3.1 mm, falls out of the top | ok |
| IFIXIT-140283 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Fingerprint+Reader+Replacement/140283 | fingerprint reader photo | ok |
| IFIXIT-140589 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+LCD+Screen+Replacement/140589 | lid panel screw photo | ok |
| GENERAL-PRACTICE | (no document) | Holding the power button about 10 s to force a laptop off. Only used in step T01b | not from a manual |

## How the screw positions were made (2026-12-26)

High-resolution iFixit photos were corrected for camera perspective with `tools/measure_positions.py` and the official outer size (336.6 x 232.5 mm, user guide PDF p.31). Photos used: iFixit images Dp4ruFSV1XShvJHA, yLYpnoF2u2hFcwq5 and KJpyBZAgiD3nTQYh. They were compared with the drawings in the HMM.

They are measurements from pictures, not manufacturer data. Always confirm with a camera inside `tol_mm`. `tools/check_guide.py` draws them in `screw_map.svg`.
