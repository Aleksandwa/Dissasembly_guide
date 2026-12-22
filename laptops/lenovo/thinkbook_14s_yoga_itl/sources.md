# Sources – Lenovo ThinkBook 14s Yoga ITL (20WE/20WF)

Model interpretation: the user's "lenovo yoga 14s think book" is taken to mean the ThinkBook 14s Yoga ITL (first generation, 11th-gen Intel). Check the bottom label; for G2/G3 a different HMM is needed.
IDs are used in `disassembly.yaml`. Accessed 2026-12-17 and 2026-12-22. HMM printed page = PDF page − 6.

| ID | URL | What it gave | Status |
|---|---|---|---|
| LEN-TB14SY-HMM | https://download.lenovo.com/consumer/mobiles_pub/thinkbook_14s_yoga_hmm.pdf | Official HMM (1st ed., Oct 2020). Tools (PH1, PH0, T5, pry, tweezers) p.27; lower case 6 captive + 4x M2.0xL3.5+4.5 p.28-29; battery: fingernail-disconnect, 3x M2xL4.0 p.29-30; SSD, Wi-Fi, heat sink, fan, memory, left I/O bracket p.31-35; system board p.41-43; LCD unit 4x M2.5xL5.5 p.43-44 | stored in `manuals/` |
| LEN-TB14SY-UG | https://download.lenovo.com/consumer/mobiles_pub/thinkbook_14s_yoga_ug_en.pdf | User Guide. Outer size 320 x 216 x 16.9 mm, 60 Wh 4-cell battery (PDF p.12) | stored in `manuals/` |
| MANUALSLIB-2472490 | https://manualslib.com/manual/2472490/Lenovo-Thinkbook-14s-Yoga.html | Mirror of the same HMM (confirms it is the same document) | ok |
| IFIXIT | https://www.ifixit.com/Search?query=ThinkBook%2014s%20Yoga | No guide for this model found | none |
| LAPTOPMEDIA-744806 | https://laptopmedia.com/highlights/inside-lenovo-thinkbook-14s-yoga-disassembly-and-upgrade-options/ | Second source, first generation (i5-1135G7). 10 Torx cover screws, 60 Wh battery, two SSD slots, one memory slot, sharp photo of the whole inside used for the positions. Photos are copyrighted, so linked and not stored | ok |
| GENERAL-PRACTICE | (no document) | Holding the power button about 10 s to force a laptop off. Only used in step T01b | not from a manual |

## How the screw positions were made (2026-12-22)

1. Photo `internals-9.jpg` from LaptopMedia, corrected with the official outer size (calibration error 1.0 px).
2. Cover screws come from Lenovo's flat drawing of the bottom (HMM p.53, true to scale).
3. Check: the 8 cover-screw holes visible in the photo were compared with that drawing. Median difference 1.8 mm, worst 2.7 mm.
4. Only the fingerprint screws were read from an angled drawing.

They are measurements from pictures, not manufacturer data. Always confirm with a camera inside `tol_mm`.
