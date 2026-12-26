# Sources – Lenovo ThinkPad T14 Gen 1

IDs are used in `disassembly.yaml`. Accessed 2026-12-17 and 2026-12-26. HMM printed page = PDF page − 6.

| ID | URL | What it gave | Status |
|---|---|---|---|
| LEN-T14G1-HMM | https://download.lenovo.com/pccbbs/mobiles_pdf/t14_gen1_p14s_gen1_hmm_en.pdf | Official HMM "T14 Gen 1 and P14s Gen 1". Disable built-in battery (p.74); keyboard (p.74-76); base cover: 6 captive screws, hook order 2a-2k (p.76-77); SSD, memory, WWAN, WLAN (p.78-83); 1090 battery: connector, 4x M2x4 silver, 0.181 Nm (p.84-85); fan (p.85-86); 1200 system board: 4x M2x4 + 1x M2x2.5 + 3x M2x3 (p.99-104); 1220 LCD unit 4x M2.5x4 silver, 0.294 Nm (p.105-109) | stored |
| IFIXIT-200043 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Battery+Replacement/200043 | 6 captive screws (2x 6.8 mm + 4x 5.8 mm, Phillips #1), 4x 4.6 mm battery screws (Phillips #00) | count agrees, length differs |
| IFIXIT-217784 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Battery+Disconnection/217784 | battery disconnection | listed |
| IFIXIT-201085 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Screen+Replacement/201085 | screen | listed |
| IFIXIT-208138 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+CMOS+Battery+Replacement/208138 | coin cell | listed |
| LEN-T14G1-UG | https://download.lenovo.com/pccbbs/mobiles_pdf/t14_t15_p14s_p15s_ug_en.pdf | User guide for T14, T15, P14s and P15s Gen 1. Outer size 329 x 227 x 17.9 mm (PDF p.17) | stored |
| IFIXIT-198858 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+SSD+Replacement/198858 | SSD: 1 screw 3.3 mm | ok |
| IFIXIT-200223 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Touchpad+Replacement/200223 | trackpad: 4 screws, ribbon | ok |
| IFIXIT-200882 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+RAM+Replacement/200882 | memory module | ok |
| IFIXIT-208109 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Fan+and+Heat+Sink+Assembly+Replacement/208109 | fan: plug and 5 screws | ok |
| IFIXIT-208141 | https://www.ifixit.com/Guide/Replacing+Lenovo+ThinkPad+T14+Gen+1+Ethernet+Port/208141 | Ethernet board | ok |
| IFIXIT-208147 | https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Speaker+Replacement/208147 | speaker bar, best photo of the bare board | ok |
| GENERAL-PRACTICE | (no document) | Holding the power button about 10 s to force a laptop off. Only used in step T01b | not from a manual |

## How the screw positions were made (2026-12-26)

High-resolution iFixit photos were corrected for camera perspective with `tools/measure_positions.py` and the official outer size (329 x 227 mm, user guide PDF p.17). Photos used: iFixit images sJlraL3iwM1KueUT, vKPDDWDu1IpVVhhZ and ruTGqrxlwP1oNCxs. The cover screws come from the flat drawing in the HMM; the fingerprint screw is an estimate.

They are measurements from pictures, not manufacturer data. Always confirm with a camera inside `tol_mm`. `tools/check_guide.py` draws them in `screw_map.svg`.
