# Electronics Disassembly Dataset (for robotic disassembly)

This dataset tells a robot how to take electronics apart safely. Each device has one guide file, `disassembly.yaml`.
It covers 87 device classes, from laptops and phones to kitchen machines, scooters and toys. Each class has one example guide (section 6).
This README is a complete work instruction. An AI that reads only this file can use a guide or add a new device the same way the existing ones were made.

> **Any AI reading this, start here**
> - Asked to **use** a guide: read sections 2, 7 and 8.
> - Asked to **add or improve** a laptop: read everything, then do section 4 step by step. Do not skip a step because you think you know the laptop.
> - Asked for a phone, a monitor or any device that is not a laptop: read section 4, then section 6. Open the example of that class before you write.
> - **Never write from memory.** Every screw count, size, plug direction and position must come from a source you opened in this session. Not in a source: write `not_stated`.
> - Want to **copy or publish** something from here: read section 9 first.
> - No web access? Ask the user for the service manual as a PDF. No manual and no web: stop and say so.

## 1. The goal

A robot must be able to take the whole device apart **using only the guide**, without breaking anything and without a battery fire.

Order of importance:
1. Battery out safely.
2. Coin cell out, so no energy source is left.
3. Display and motherboard out.
4. Everything else, down to bare housings.

**A guide is finished when all of this is true:**
- It goes from closed laptop to bare base and bare lid, one step after the other, with no gap.
- The battery is unplugged directly after the cover comes off, before anything else inside is touched.
- There is also a path for a laptop that is dead or locked.
- Every screw has count, size, captive or not, and a position in mm. What could not be found says so.
- Every plug has a `method` and a `direction`.
- Every step has a check for success and says what to do when it fails.
- Two sources were compared, and every disagreement is written down.
- `check_guide.py` prints `OK`, and every remaining `TODO` is explained in `open_questions`.

Copy the quality of these: `laptops/lenovo/thinkpad_x390`, `laptops/lenovo/thinkpad_t480`, `laptops/lenovo/thinkpad_t470`, `laptops/lenovo/thinkpad_t14_gen_1`, `laptops/lenovo/thinkbook_14s_yoga_itl`, `laptops/dell/latitude_7400` and `laptops/hp/elitebook_840_g5`. Open one of them before you start. Older hand-made guides (schema `1.0`) are below this standard.

## 2. Find a guide

1. Search for the model in [DEVICES.md](DEVICES.md). Programs: use `index.json`. The column **Readiness** (`readiness` in `index.json`) says how far the guide goes:
   - "Full" means: all main parts (battery, main board, screen and the main units the device has) come out as far as possible without soldering or cutting. Parts that stay in are named in `open_questions`.
   - `full with positions`: all main parts, screw positions in mm.
   - `full without positions`: all main parts, but the robot must find the screws by camera from a description in words.
   - `partial`: the guide stops early. Read `open_questions` before you start.
2. Open `<folder>/disassembly.yaml`. Compare `device.identification` and `not_this_device` with the real device.
3. Follow `transitions` from top to bottom. `screw_map.svg` shows the positions, if the guide has them.
4. Not listed: there is no guide. Make one (section 4). Some folders (ThinkPads, two monitors) hold only `manuals/` and `sources.md`: the service manual is ready there, the guide is not made yet.

A guide is a **state machine**. The device is always in one state (`S03_base_cover_off`). A transition (`T04_unplug_battery`) moves it to the next.

## 3. Where things are

```
Dissasembly_guide/
├── README.md                 ← this file: how to find a guide and how to make one
├── DEVICES.md                ← list of every device that has a guide (generated)
├── SOURCES.md                ← master list of ALL sources searched, what was found, and what failed
├── index.json                ← same list for programs (generated)
├── _template/
│   ├── disassembly.yaml      ← copy this to start a new device
│   ├── sources.md            ← copy this too
│   ├── test_report.md        ← fill this in after a try on a real device (section 8.6)
│   └── measure_example.json  ← example job for measure_positions.py
├── tools/
│   ├── build_index.py        ← rebuilds DEVICES.md and index.json
│   ├── check_guide.py        ← checks a guide against the rules in this file, draws screw_map.svg. `--all` checks every guide
│   ├── test_check_guide.py   ← test of the checker itself
│   ├── measure_positions.py  ← photo or drawing pixels to millimetres
│   ├── ifixit_import.py      ← creates raw DRAFT guides from iFixit (work material only)
│   └── attach_manuals.py     ← downloads official manuals into guide folders
├── laptops/                  ← <type>
│   ├── dell/                 ← <manufacturer> (lowercase)
│   │   └── latitude_7400/    ← <model> (lowercase, spaces → _)
│   │       ├── disassembly.yaml   ← the machine-readable state machine (THE guide)
│   │       ├── sources.md         ← sources for this device, with IDs used in the yaml
│   │       ├── screw_map.svg      ← drawing of all positions (generated by check_guide.py)
│   │       ├── manuals/           ← full official manuals (PDF/extract) + sources.md (file → URL, links to blocked downloads)
│   │       └── images/            ← step photos / manual page captures + sources.md (file → URL)
│   ├── hp/  └── lenovo/
├── screens/                  ← computer monitors (dell/173fpb, acer/x191, hp/zr24w)
├── phones/
│   ├── apple/  (iphone_*)  ├── samsung/  (galaxy_*)  └── google/  (pixel_*)
└── tablets/, desktops/, tvs/, drones/ ...  ← one folder per device class, full list in section 6
```

Naming rules:
- type folders: plural, lowercase, one word or underscores. Use a class from the table in section 6. Make a new class only if none fits
- manufacturer: lowercase brand (`dell`, `lenovo`, `hp`, `apple`, `samsung`, `google`)
- model: lowercase, underscores, brand prefix dropped, include generation/size suffix (`thinkbook_14s_yoga_itl`, `iphone_13_pro_max`, `galaxy_s21`)
- image names: `<source>_<step>_<what>.jpg`, e.g. `ifixit_s2_battery_connector.jpg`, `hmm_p80_1080_builtin_battery_x390.jpg`, `ifixit_<guideid>_s<step>.jpg`, `apple_b03_lower_peel.jpg`

## 4. Add a laptop, step by step

Needed: Python 3 and `pip install pyyaml pymupdf numpy scipy pillow`. Run all commands from this folder. Replace `BRAND/MODEL` with the real folder.

### Step 1. Identify the model
- Find the exact name, generation, machine type and screen size. "ThinkPad X390" and "ThinkPad X390 Yoga" are different machines.
- If the user's wording fits more than one model, choose the closest, and say which one you chose.
- Look in `DEVICES.md` and in the folder tree. If the folder exists without a guide, use the manual in it.
- Otherwise create `laptops/BRAND/MODEL/` with `manuals/` and `images/`.

### Step 2. Find the sources
You need three things: the maker's **service manual**, the maker's **official outer size in mm**, and one **independent source with photos**.

1. Manufacturer service manual:
   - Lenovo HMM: `https://download.lenovo.com/pccbbs/mobiles_pdf/<model>_hmm_en.pdf` (ThinkPad) or `https://download.lenovo.com/consumer/mobiles_pub/<model>_hmm.pdf` (consumer). Try name variants with HEAD requests.
   - Dell: `https://www.dell.com/support/manuals/en-us/<product>/<model>_service_manual/` (HTML; dl.dell.com blocks scripts – read in a browser).
   - HP: Maintenance and Service Guide on support.hp.com (PDFs on `kaas.hpcloud.hp.com/pdf-public/...`), monitors: "Product End-of-Life Disassembly Instructions" (hp.com/go/recyclers).
   - Apple: Self Service Repair manuals (iPhone 12 and later, some Macs): `https://support.apple.com/self-service-repair` → Repair Manuals (HTML, e.g. iPhone 12 = https://support.apple.com/en-us/100464).
   - Samsung / Google: self-repair guides are published with iFixit (Samsung Self-Repair, Google Pixel parts program).
2. iFixit: device page `https://www.ifixit.com/Device/<Device_Name>`; API `https://www.ifixit.com/api/2.0/wikis/CATEGORY/<Device_Name>` (guide list) and `/api/2.0/guides/<id>` (steps + images).
3. A third independent source when 1 and 2 disagree or one is missing. LaptopMedia ("Inside <model> – disassembly and upgrade options") often has a sharp photo of the whole inside. Also manualslib, repair forums, teardown videos.

- Official size: the maker's user guide or "setup and specifications" page. Search the text for `mm`. Check which number is width and which is depth: Lenovo's X390 guide has the two labels swapped.
- Search results and AI summaries are only pointers. Open the document itself.
- Blocked (403, login, bot check, expired certificate)? Do not work around it. Read the page in a normal browser if you have one, one page at a time. Fast scripted reading got us blocked. Otherwise write the link in `manuals/sources.md` for the user.
- Write down every source as you go, also the ones that failed.

Get the text and the large photos of an iFixit guide:
```python
import json, urllib.request
g = json.load(urllib.request.urlopen('https://www.ifixit.com/api/2.0/guides/148346'))
for n, s in enumerate(g['steps'], 1):
    print(n, ' / '.join(l['text_raw'] for l in s['lines']))
    if s['media']['type'] == 'image':
        print('   ', [m.get('huge') or m['original'] for m in s['media']['data']])
```

### Step 3. Read the manual: text AND drawings
Save the PDF in `manuals/`. Then print the contents list, the text and the pictures of every removal chapter:
```python
import pymupdf
d = pymupdf.open('manual.pdf')
print([(p, t) for _, t, p in d.get_toc()])          # chapters with PDF page numbers
print(d[85].get_text())                             # text of PDF page 86 (counting starts at 0)
d[85].get_pixmap(dpi=110).save('p86.png')           # picture of the same page: LOOK at it
```
**Text alone is not enough.** In Lenovo manuals the text only has the screw table. The steps, the order and the pull directions exist only as numbered arrows in the drawing. For each part note:

| Look for | Where | Example |
|---|---|---|
| What must be removed first | list at the start of the chapter | "For access, remove these FRUs in order" |
| Order | black number boxes in the drawing | 1 plug, 2 screws, 3 lift |
| Screw count, size, colour, torque | table, then count them in the drawing | 4 x M2x4.5, black, 0.181 Nm |
| Captive or not | "loosen" means it stays in the part, "remove" means it comes out | base cover: loosen |
| **Which way a plug moves** | direction of the arrow | sideways along the board, or up |
| Latch type | small detail circle | flap to flip, metal bar to swing |
| Variants | notes, tables per model, "for models with..." | 3-cell or 4-cell battery, SSD length |

- One manual can cover two models. Take only the table and drawing under your model's name. The T490s has 5 battery screws, the X390 has 4, in the same manual.
- Read **all** chapters, also speakers, small boards, card readers, keyboard and lid.
- The printed page number is often different from the PDF page. Say in `sources.md` which one you use.

### Step 4. Compare with the second source
Go through the iFixit guide and look at its photos. Compare count, size, order and direction.
- Same in both: `confidence: verified`.
- Different: `confidence: conflict`. Use the maker's value, and write both values in `conflicts`.
- **Look at the photo before you believe a number.** iFixit wrote 11 motherboard screws for the X390. The photo showed that it had also circled empty holes and the four fan holes. The real number was 6, as Lenovo says.
- Circuit boards often have the screw size printed next to the hole (`M2x3`). That is good proof.
- iFixit often takes the battery screws out before unplugging. Always unplug first.

### Step 5. Choose the order
Use this order, and skip what the laptop does not have:

1. Power off, with firmware battery-disable if the maker has it (ThinkPad: F1 > Config > Power). Add the `T01b` path for a dead laptop.
2. Unplug everything, take out cards, trays and pen, turn it bottom side up. External battery out, if it has one.
3. Base cover.
4. **Battery plug.** A step of its own.
5. Battery. This is the primary goal.
6. Coin cell.
7. SSD, mobile-data card, Wi-Fi card, memory, small brackets.
8. Fan and heat sink, power socket, small side boards.
9. Display: cables first, hinge screws last, so the lid never hangs on a cable.
10. Keyboard, if it comes out from the top. If it is screwed on from inside, do it after the motherboard.
11. Motherboard. Before lifting it, add an `inspect` action that names every cable.
12. Speakers, trackpad, card readers, power-button board. Put them earlier if the manual needs it.
13. Lid: bezel, hinges, LCD panel, camera, cables, antennas.

The maker's "remove first" list always wins over this order. The only exception: the battery may come out earlier than the maker says, never later. If you change the maker's order, say so in `note`.

### Step 6. Write the guide
```
copy _template/disassembly.yaml  ->  laptops/BRAND/MODEL/disassembly.yaml
copy _template/sources.md        ->  laptops/BRAND/MODEL/sources.md
```
Fill in and continue to the last part. Section 8 explains every field. How to write so that a robot can act on it:
- **One movement per action.** Not "disconnect all cables" but one action per cable. If the source gives no number, write one action with `repeat_until`: "no plug left on the board".
- **Say what it looks like and where it is:** "fan plug, white, behind the copper pipe".
- **Say which way:** `direction: "-y"`. Sideways and up are different movements.
- **Say what must not happen:** "Do NOT lift it: lifting can break the socket".
- `verify` is something a camera can see: "Socket empty". Not "done correctly".
- `on_failure` is an action: "count the screws again", "STOP, human".
- Parts that may be missing get a `precondition`. Different versions get a `variant`.
- Never invent forces, pry depths or torque. `torque_nm` is the maker's value for tightening.

Example. Lenovo's drawing on page 80 shows arrow 1 pointing from the socket toward the battery. iFixit step 3 says "pulling on the cable". The photo shows a black plug at pixel (885, 530), which measures as (182, 118) mm. That becomes:
```yaml
- {op: disconnect_connector, target: "battery plug: black plug with black pull-tape, on the board at the rear edge of the battery",
   method: jst_pull, direction: "-y (flat along the board, toward the battery and front edge)",
   positions: [[182, 118]], tol_mm: 5,
   note: "SLIDE it out sideways. Do NOT lift it: lifting can break the socket or short a live battery"}
```

### Step 7. Measure the screw positions
Coordinate frame, always the same: lid closed, **bottom side up**, hinge edge away from you. Zero is the front-left corner. x goes right, y goes toward the hinge, in mm.

1. Choose a photo from above that shows all four corners and the screws. Take the `huge` size.
2. Read pixel positions with a grid. For each corner, and then for each screw:
   `python tools/measure_positions.py grid photo.jpg 300 310 60 corner.png`, then look at `corner.png`.
   Corners are round: extend the two straight edges in your mind and take the point where they would cross.
3. Copy `_template/measure_example.json`, fill in your numbers, and run:
   `python tools/measure_positions.py solve job.json`
   The example is the real X390 job. Run it once first: it prints the X390 fan positions.
4. `calibration error` must be under 6 px. Higher means a corner was read wrongly.
5. Photo shows only part of the laptop, or a hand hides a corner? Use `known` instead of `corners_px`: six or more points you have already measured in another photo.
   Best drawing to compare with: a flat view of the bottom with the screw holes, often on the label page at the end of the manual. It gives the cover screws directly.
6. **Check with a second source.** Measure the same screws in the manual's drawing (`"drawing": true` with `known`), or check that left and right screws are symmetric. The difference tells you `tol_mm`:

| How it was measured | `tol_mm` |
|---|---|
| Photo, confirmed by drawing or symmetry | 3 to 4 |
| Photo only | 5 to 6 |
| Drawing only | 8 to 12 |
| Not found | no `positions`; describe the place in `location` |

Two sources more than about 8 mm apart: look again. It may be a different hole. Still unclear: write both places in `conflicts`.

### Step 8. Check
```
python tools/check_guide.py laptops/BRAND/MODEL
```
- `FAIL`: fix it. Typical causes: a step starts in a state the laptop is not in, or the count does not match the positions.
- Typical causes in new guides: a tool that is not in `tools`, a screw without `location`, `count: not_stated` without `repeat_until`, a device with mains voltage that is not unplugged in the first step.
- `TODO`: go back to the sources and close it. If it cannot be closed, write it in `open_questions`.
- Open the new `screw_map.svg` and look at it. Are the screws where the photo shows them? Is anything mirrored?

Then **pretend to be the robot**. Read only your guide, step by step, and ask at each action: do I know what it looks like, where it is, which tool, which way, and when I am done? If you need the manual to answer, the guide is not finished. This test found most of the mistakes in section 5.

### Step 9. Finish the files
1. `sources.md`: ID, URL, what it gave, status. Also how the positions were made.
2. `manuals/sources.md` and `images/sources.md`: a table with file and URL.
3. `images/`: only pictures the guide uses.
4. [SOURCES.md](SOURCES.md): add the device with its sources, also failed searches.
5. `python tools/build_index.py`. The laptop now appears in `DEVICES.md`. Never edit that file by hand.

### Step 10. Report to the user
Say plainly: which model you chose, what is complete, what is missing or uncertain, where sources disagreed, and that the guide is **not tested on a real laptop**. Never call it tested, safe or finished because `check_guide.py` says `OK`. The tool checks the logic, not the truth.

## 5. Mistakes that were made here. Do not repeat them

| Mistake | What to do |
|---|---|
| iFixit photos titled "840 G5" seem to show the larger 850 G5: other battery, 4 screws instead of 5, all distances 11 % off | Compare battery name, capacity and screw count in the photo with the manual before you measure. Measure one distance in two photos: if they differ by more than 5 %, one photo shows another model |
| Battery plug written as "lift up" by guessing. The drawing showed "slide sideways". Could have shorted a live battery | Take the direction from the arrow. The Latitude 7400 plug lifts, the X390 plug slides |
| Only the text of the manual was read | Look at every drawing |
| Two steps started from the same state, so the robot could never reach the end | One line of states. Run `check_guide.py` |
| No path for a laptop that does not start | Always add `T01b` |
| Coin cell forgotten | It has its own chapter in the manual |
| "Follow the manual" written as a step | The robot has only the guide. Write the steps out |
| iFixit screw count trusted without looking | Look at the photo, compare with the maker |
| Values of a sister model used | Check the model name above every table and drawing |
| Position measured by simple scaling of a tilted photo | Use `measure_positions.py`, it removes the perspective |
| Guide called "reviewed" when nobody had tried it | Use `checked_against_documents` |

## 6. Other devices, and many at once

Every device class has one example guide. "Dangerous part first" is what the `primary` goal must remove or make safe.

| Class folder | Example | Dangerous part first | Example goes down to |
|---|---|---|---|
| `laptops` | `laptops/lenovo/thinkpad_x390` | Battery, then coin cell | bare housings |
| `phones` | `phones/apple/iphone_11` | Battery | all main parts |
| `tablets` | `tablets/apple/ipad_6_wi_fi` | Battery (glued, comes last; isolated early) | all main parts |
| `screens` | `screens/dell/173fpb` | Mains power board, mercury lamps kept whole | all main parts |
| `desktops` | `desktops/lenovo/thinkcentre_m710q` | Coin cell | all main parts |
| `all_in_ones` | `all_in_ones/apple/imac_21_5_4k_2017` | Mains power supply | all main parts |
| `game_consoles` | `game_consoles/sony/playstation_4` | Mains power supply | all main parts |
| `handheld_consoles` | `handheld_consoles/nintendo/switch` | Battery | all main parts |
| `game_controllers` | `game_controllers/sony/dualshock_4` | Battery | all main parts |
| `smartwatches` | `smartwatches/samsung/galaxy_watch_46mm` | Battery (under the main board) | all main parts |
| `earbuds` | `earbuds/samsung/galaxy_buds` | Battery | all main parts |
| `headphones` | `headphones/sony/wh_1000xm3` | Battery | all main parts |
| `speakers` | `speakers/jbl/flip_4` | Battery | all main parts |
| `music_players` | `music_players/apple/ipod_classic` | Battery | all main parts |
| `media_players` | `media_players/apple/apple_tv_4k` | Mains power supply | all main parts |
| `e_readers` | `e_readers/amazon/kindle_paperwhite_3` | Battery | all main parts |
| `cameras` | `cameras/canon/eos_rebel_t3i` | Battery, then flash capacitor | all main parts |
| `security_cameras` | `security_cameras/swann/wifi_indoor` | No energy source inside, only low-voltage input | all main parts |
| `drones` | `drones/dji/mavic_pro` | Battery | all main parts |
| `keyboards` | `keyboards/apple/magic_keyboard_2_a2450` | Battery | all main parts |
| `mice` | `mice/logitech/mx_master` | Battery | all main parts |
| `printers` | `printers/hp/laserjet_1320` | Mains, toner | all main parts |
| `projectors` | `projectors/benq/ht1075` | Mercury lamp | all main parts |
| `tvs` | `tvs/samsung/ln40c530f` | Mains power board | all main parts |
| `routers` | `routers/linksys/wrt54g` | No energy source inside, only low-voltage input | all main parts |
| `external_drives` | `external_drives/western_digital/elements_desktop` | The drive (personal data) | all main parts |
| `power_banks` | `power_banks/xiaomi/mi_power_bank_10400` | Battery block, soldered: a human finishes | all main parts |
| `robot_vacuums` | `robot_vacuums/irobot/roomba_980` | Battery | all main parts |
| `vacuum_cleaners` | `vacuum_cleaners/dyson/dc56` | Battery | all main parts |
| `power_tools` | `power_tools/ryobi/p202` | Battery | all main parts |
| `ups` | `ups/apc/back_ups_pro_1000_s` | Lead-acid battery, capacitors | all main parts |
| `calculators` | `calculators/texas_instruments/ti_84_plus` | AAA cells, then backup cell | all main parts |
| `thermostats` | `thermostats/nest/learning_thermostat_2nd_gen` | Wall wiring, then battery | all main parts |
| `vr_headsets` | `vr_headsets/valve/index` | No battery in the headset, only its power adapter | all main parts |
| **Computers and network** | | | |
| `graphics_cards` | `graphics_cards/msi/rtx_3080_suprim` | No energy source, only small capacitors | all main parts |
| `network_storage` | `network_storage/synology/ds218_plus` | Drives (personal data) | all main parts |
| `docking_stations` | `docking_stations/lenovo/thinkpad_ultra_dock_40aj` | No energy source inside, only low-voltage input | all main parts |
| `scanners` | `scanners/visioneer/onetouch_7400_usb` | No energy source inside, only low-voltage input | all main parts |
| `webcams` | `webcams/logitech/c920` | No energy source inside, only low-voltage input | all main parts |
| `network_switches` | `network_switches/netgear/gs105` | No energy source inside, only low-voltage input | all main parts |
| `mobile_hotspots` | `mobile_hotspots/verizon/jetpack_4g_lte` | Battery | all main parts |
| `smart_home_hubs` | `smart_home_hubs/philips/hue_bridge_pro` | No energy source inside, only low-voltage input | all main parts |
| **Sound, picture and music** | | | |
| `smart_speakers` | `smart_speakers/google/home_mini` | No energy source inside, only low-voltage input | all main parts |
| `smart_displays` | `smart_displays/amazon/echo_show_8_3rd_gen` | No energy source inside, only low-voltage input | all main parts |
| `soundbars` | `soundbars/polk/magnifi` | Mains power supply | all main parts |
| `boomboxes` | `boomboxes/sony/cfd_s05` | Batteries and mains | all main parts |
| `portable_radios` | `portable_radios/eton/frx3` | Battery | all main parts |
| `clock_radios` | `clock_radios/impuls/led_alarm_clock` | Mains | all main parts |
| `turntables` | `turntables/technics/sl_1900` | Mains | all main parts |
| `set_top_boxes` | `set_top_boxes/tivo/premiere_xl4` | Mains power supply, drive (personal data) | all main parts |
| `photo_frames` | `photo_frames/smartparts/sp800ws` | Coin cell | all main parts |
| `music_keyboards` | `music_keyboards/yamaha/ypg_225` | Batteries | all main parts |
| `camcorders` | `camcorders/canon/vixia_hf_r62` | Battery | all main parts |
| `racing_wheels` | `racing_wheels/logitech/g29` | No energy source inside, only low-voltage input | all main parts |
| **Home and security** | | | |
| `smart_locks` | `smart_locks/august/smart_lock_asl_02` | Batteries | all main parts |
| `video_doorbells` | `video_doorbells/ring/video_doorbell` | Wall wiring, then battery | all main parts |
| `baby_monitors` | `baby_monitors/vtech/vm3254` | Battery | all main parts |
| `air_purifiers` | `air_purifiers/fulminare/h13` | Mains, dust | all main parts |
| `fans` | `fans/holmes/box_fan` | Mains | all main parts |
| `cordless_phones` | `cordless_phones/ge/27990g3` | Battery (NiCd) | all main parts |
| `thermometers` | `thermometers/timex/tx5020` | Battery | all main parts |
| **Kitchen** | | | |
| `coffee_makers` | `coffee_makers/hamilton_beach/49980a` | Mains, heat | all main parts |
| `electric_kettles` | `electric_kettles/ovente/ks88` | Mains, heat | all main parts |
| `toasters` | `toasters/bella/kitchensmith_12082` | Mains, heat | all main parts |
| `rice_cookers` | `rice_cookers/oster/4722` | Mains, heat | all main parts |
| `blenders` | `blenders/oster/16_speed` | Mains, blades | all main parts |
| `food_processors` | `food_processors/hamilton_beach/70740` | Mains, blades | all main parts |
| `kitchen_scales` | `kitchen_scales/amazonbasics/ek3211` | Batteries | all main parts |
| **Personal care and health** | | | |
| `electric_toothbrushes` | `electric_toothbrushes/oral_b/pro_1000` | Battery, soldered: a human finishes | all main parts |
| `electric_shavers` | `electric_shavers/panasonic/es2207p` | Battery cell | all main parts |
| `hair_dryers` | `hair_dryers/braun/satin_hair_3` | Mains, heat | all main parts |
| `massage_guns` | `massage_guns/hy_impact/03110` | Battery | all main parts |
| `blood_pressure_monitors` | `blood_pressure_monitors/welch_allyn/spot_vital_signs_lxi` | Lead-acid battery, mains | all main parts |
| `fitness_trackers` | `fitness_trackers/fitbit/charge_2` | Battery, soldered: a human finishes | all main parts |
| **On the move** | | | |
| `electric_scooters` | `electric_scooters/segway/ninebot_max` | Large battery | all main parts |
| `electric_skateboards` | `electric_skateboards/razor/razorx_dlx` | Large battery | all main parts |
| `gps_navigators` | `gps_navigators/garmin/nuvi_255w` | Battery | all main parts |
| `dash_cams` | `dash_cams/garmin/dash_cam_20` | Battery | all main parts |
| `car_key_fobs` | `car_key_fobs/volkswagen/3g0_959_752` | Coin cell | all main parts |
| `item_trackers` | `item_trackers/apple/airtag` | Coin cell | all main parts |
| `solar_lanterns` | `solar_lanterns/d_light/s2` | Battery | all main parts |
| `flashlights` | `flashlights/panasonic/super_lite` | Batteries | all main parts |
| `walkie_talkies` | `walkie_talkies/kidzlane/walkie_talkie` | Batteries | all main parts |
| **Tools and toys** | | | |
| `soldering_irons` | `soldering_irons/ifixit/fixhub` | Heat | all main parts |
| `multimeters` | `multimeters/cen_tech/seven_function` | Battery | all main parts |
| `rc_cars` | `rc_cars/geardup/ford_mustang_gt` | Batteries | all main parts |
| `electronic_toys` | `electronic_toys/hasbro/furby_2012` | Batteries | all main parts |

Every guide in the dataset is full since 2026-12-26. Keep it that way: a device whose sources stop early does not get a guide. "all main parts" can still end with one soldered block (for example motor, board and battery): the robot hands that block to a human. `open_questions` in the guide names what stays joined.
The examples outside `laptops` are checked against documents only. Most have **one** source (iFixit, `community`) and **no positions in mm**: they say where each screw is in words. They show how a guide for that class is built. The laptop guides in section 1 show the full quality, with positions.

**Add a device of an existing class:** follow section 4, with these changes:
1. Open the example of the class. Copy its order of steps and its hazards, never its screw counts.
2. Replace the laptop order (step 5) with this one: remove outside power, wait if there are capacitors, open, disconnect the battery or take out the power supply, then display, boards and the rest.
3. Choose the orientation and write it in `coordinate_frame.description`. Every `flip` action must say which side is up afterwards.
4. No service manual: use iFixit and set `community`. General knowledge gets the source `GENERAL-PRACTICE` and `provisional`.
5. If the sources stop early, look for more sources first. Still not enough: choose another device of the same class that has a complete source. Do not invent the rest. If the user wants exactly that model, end the last state in `end_of_sources`, name the missing parts in `open_questions`, and tell the user the guide is `partial`.

**Add a new class:** make the folder, write one good example, add a row to the table above, add its dangers to section 7, and check `NO_BATTERY` in `tools/build_index.py`.

**Do not add:**
- Microwave ovens, tube (CRT) televisions and monitors, tube guitar amplifiers: their capacitors can kill after unplugging. A robot guide without a tested discharge step is not acceptable.
- Smoke detectors: many contain a radioactive source. They go back whole.
- Refrigerators, dehumidifiers, air conditioners: gas under pressure, only for certified people.
- Hard-wired cooking devices and anything with fuel, gas or oil inside.

**Phones and tablets:** rules 13 to 17. For Apple's official steps (iPhone 12 and later) see `phones/apple/iphone_12`. The outline to measure is the phone with its back up.

**Monitors:** rules 18 to 20. The goal is: mains unplugged, power board out, lamps with mercury kept whole, panel out.

**A raw draft from iFixit (work material only):**
1. `python tools/ifixit_import.py <iFixit category> <type folder> <manufacturer folder>`, for example `Google_Pixel phones google`.
2. `python tools/build_index.py`.

This gives `DRAFT` guides for battery removal only. Existing guides are never overwritten. Their screw counts are keyword guesses: never copy them. **Drafts do not belong in this dataset.** Finish the guide (section 4) and delete the line `auto_generated: true`, or delete the folder before you commit. 1,759 drafts were removed on 2026-12-26 for this reason.

## 7. Rules

**Using a guide**
1. Look the model up in `DEVICES.md` or `index.json`. If it is not listed, do not improvise from a similar model unless you mark every step `provisional`.
2. Confirm the exact model on the unit (label, Settings > About, machine type) against `device.identification`. Look-alikes listed in `not_this_device` are different devices.
3. A guide with `auto_generated: true` (status `DRAFT`) is a raw machine conversion. A robot must not use it.
4. `provisional` steps: inspect-first mode (camera check before every action). `conflict`: both values are listed; default to the official manual and have the robot detect the real value (e.g. count screws it can see).
5. Follow `requires` (dependency order). Do not skip a transition's `verify`. On `on_failure` conditions, stop.

**Safety (all devices)**
6. Device off and unplugged before anything else. Remove external power, cables, cards, trays.
7. Battery first: disconnect the battery connector **immediately** after opening, before any other connector, screw or part. Use the firmware battery-disable / ship mode when the device offers one (ThinkPad: F1 > Config > Power > Disable built-in battery). Some laptops have two batteries (ThinkPad T470/T480): take the external one out first.
8. Never puncture, bend, crush, heat directly, or pry on/against a battery. No metal or sharp tools on cells. Swollen, dented, hot, hissing or smoking battery → stop, hand over to a human, smother with dry sand / fire-safe bin. Smoke, sparks or sudden puffing: dump all the sand at once, leave the area for 30 min, ventilate, wait 30 min more before touching (Apple).
9. Keep a sand container (or Class-D/fire-safe bin) within reach whenever batteries are handled.
10. Put removed screws in per-step bins; account for every screw (loose screws can puncture cells or short boards).
11. ESD: ground the end-effector and work surface before touching boards.
12. If what the robot sees does not match the guide/images → stop (wrong variant).

**Phones and other glued devices**
13. Discharge before opening: Apple says fully (flashlight on until it turns off); iFixit says below 25 %. Use the lower value. If battery level is unknown, do not open.
14. Heat only to soften adhesive: controlled fixture or a moving low heat source, about 2–3 min per edge ("slightly too hot to touch"). Never heat the battery directly.
15. Opening picks: insert only 2–5 mm as the guide says (flex cables and clips sit under the edges). Do not tilt a display more than the guide allows (iPhone 12: 5°).
16. Battery adhesive: stretch-release pull-tabs → pull slowly, low angle, never against parts. Glued batteries → high-concentration (>90 %) isopropyl alcohol or adhesive remover and a plastic card; never bend the battery. If all pull-tabs break, stop (Apple).
17. Apple: never reuse removed screws on reassembly (thread adhesive); use the stated torque drivers.

**Monitors / screens**
18. Unplug mains and wait ≥ 5 min (power-supply capacitors). Do not touch primary side or inverter transformers.
19. CCFL backlights contain mercury: keep lamps and LCD module intact; send to WEEE mercury treatment. Never break LCD glass.
20. Separate selective-treatment parts (EU WEEE 2012/19/EU Annex VII): batteries, PCBs > 10 cm², LCD > 100 cm², mercury lamps, external cables.

**Adding or changing data**
21. Official manufacturer document first, then iFixit, then a third source if they disagree. Log **every** search (also failures) in `SOURCES.md` and in the device `sources.md`.
22. Store full manuals in `manuals/`; if download is blocked, put the URL in `manuals/sources.md`. Every `manuals/` and `images/` folder has a `sources.md` mapping files to URLs.
23. Never overwrite a hand-made guide with an auto-generated one (the import tool skips existing guides).
24. After any change run `python tools/check_guide.py <folder>` and then `python tools/build_index.py`.
25. No guide in this dataset has been tested on a real device. First run of any guide: human supervised.

**Other device classes** (rules 6 to 12 always apply)
26. Mains power supply inside (TV, all-in-one, console, printer, projector, media player): unplug, wait at least 5 minutes, hold the power button about 10 s if there is one. Hold the board by its edges and never touch the solder side. Waiting lowers the risk, it does not prove that a capacitor is empty.
27. Closed power supplies (game consoles) are taken out whole. Never open them.
28. UPS: the sockets stay live from the battery after the mains plug is out. Pull the battery tab first. Lead-acid: keep upright, never bridge the terminals.
29. Cameras with a flash: the flash capacitor can hold about 300 V. A human measures it before a metal tool comes near.
30. Projector lamps: let them cool, take them out whole. Broken lamp: everybody out, ventilate (mercury).
31. Laser printers: the fuser is hot, toner is a fine dust. Take the cartridge out level. No normal vacuum cleaner. Never power an open printer or disc drive (laser).
32. Wall-mounted devices (thermostats): a human switches the breaker off, locks it and measures before the robot touches a wire.
33. Soldered cells (power banks): the battery cannot be unplugged. Take the block out whole, put it in a fire-safe bin, and let a human separate the cells.
34. Round cells and earbuds: squeeze only until the seam opens. Too much force crushes the cell.
35. Speakers, headphones and drones have strong magnets. Keep loose screws away. Take propellers and drill bits off first.
36. Old cordless tools and robot vacuums can have NiMH or NiCd packs. Read the label and choose the right waste bin.
37. Reverse threads exist (drill chuck screw). If a screw gets tighter, stop and check the direction.
38. Drives, phones, printers and cameras hold personal data. Ask the owner before the part leaves the workplace.
39. Heating devices (kettle, toaster, coffee maker, hair dryer, rice cooker): cold and empty of water before opening. They need no battery step, but the mains plug must be out of the wall and in view.
40. Blenders and food processors: take jug, blades and discs off before anything else.
41. Springs: cover the part before you release it. Count the springs afterwards.
42. Soldered batteries (trackers, toothbrushes, some radios): the robot stops at the open device. It never cuts or melts a battery wire.
43. Large batteries (scooter, skateboard): unplug first, never open the pack, never let two contacts touch. Two grippers or a human for the weight.
44. Coin cells and small toy parts go into a closed container. They can kill a child who swallows them.
45. Locks, doorbells, keys and trackers: the owner must remove the device from the account, house or car first.
46. Medical devices and multimeters must not be used again after opening until a professional has checked them.
47. Unknown plug type (the guide says "look first"): stop in front of it, take a photo, look for a flap, clip or lever, then act.

## 8. File format (`disassembly.yaml`)

Top-level keys:

| key | meaning |
|---|---|
| `schema_version` | `"1.1"`. Older guides without positions have `"1.0"` |
| `auto_generated` | `true` if made by `tools/ifixit_import.py` (absent = hand-made) |
| `review_status` | `needs_human_review` for drafts, `checked_against_documents` for hand-made guides. Only a human who has done it on a real device may write `tested_on_device` |
| `device` | `category`, `manufacturer`, `model`, `aliases`, `machine_types`, `not_this_device` (look-alikes the guide does NOT apply to), `identification` (how to confirm the model), optional `source_caveat` |
| `coordinate_frame` | what x, y and zero mean, and the official size (section 8.4) |
| `goals` | `primary` and `bonus` target states, `final` = state after the last step |
| `tools` | list of `{id, description}`; steps reference tools by `id` |
| `hazards` | list of `{id, description, mitigation}` |
| `states` | list of `{id, description}` — every state the device can be in |
| `transitions` | the steps (see below) |
| `open_questions` | known gaps / conflicts a human must check |

Each **transition**:

```yaml
- id: T05_remove_battery
  from: S04_battery_unplugged      # the state the device is in now
  to: S05_battery_removed          # the state after success = "from" of the next step
  requires: [T04_unplug_battery]   # steps that must be done before
  goal_relevant: primary           # primary | bonus_display | bonus_motherboard | bonus_battery | bonus_hazard | prerequisite | optional
  actions:                         # done in this order
    - op: remove_screws            # section 8.1
      count: 4
      captive: false
      drive: phillips_0
      size: M2x4.5
      color: black
      torque_nm: 0.181
      positions: [[33, 92], [142, 101], [280, 76], [99, 10]]   # section 8.4
      tol_mm: 4
    - op: lift_remove
      target: battery, about 250 mm wide
      direction: up, slightly toward the hinge
      note: Not glued. Do not catch the speaker cable at the front edge
  verify: Battery out, 4 screws in the bin
  on_failure: "Does not lift with light force: count screws again. Swollen or stuck: STOP, human"
  images: [images/ifixit_s4_battery_screws_a.jpg]
  sources: ["LEN-X390-HMM#p80", "IFIXIT-145613#4-5"]   # ID from sources.md # page or step
  confidence: verified             # section 8.5
  conflicts: ["Screw length: Lenovo 4.5 mm, iFixit 5.2 mm. Count agrees."]
```

A plug action also needs `method` (section 8.2) and `direction`. See the example in section 4, step 6.

Auto-generated drafts also have `step` (source step number) and `note` (the source step text) on each action; the `note` is the authority, the `op` is a keyword guess.

### 8.1 Action vocabulary (`op`)
`power_off`, `unplug_ac`, `disconnect_peripherals`, `firmware_setting` (BIOS/UEFI/OS setting, e.g. disable battery, flashlight discharge), `eject_tray`, `remove_accessory` (pen, SIM, connector cover…), `flip` (turn device over), `place` (position/orientation/fixture), `heat` (soften adhesive; see rule 14), `loosen_screws` (captive screws, stay in part), `remove_screws` (screws come out — robot must store them), `pry` (plastic tool / pick / suction along a seam), `release_latch` / `release_clips`, `disconnect_connector`, `peel` (tape, mylar, film, adhesive strips, adhesive remover), `unroute_cable`, `lift_remove`, `slide_out`, `rotate` (hinge/lid/display/battery), `press_hold` (e.g. power button), `wait`, `inspect`.

`repeat_until` on an action: do it again, one plug or part at a time, until this text is true. Used where the source gives no number. A screw action with `count: not_stated` must have it.
`tool` is an ID from the `tools` list. `grip` is free text: how to hold the part (fingers, suction, wide gripper).
`drive` values that end in `_unsized`: the type of head is known (read from a photo), the size is not. Try the bit that fills the head.

### 8.2 Connector `method` vocabulary
`pull_tab` (pull tag/loop straight out), `fingernail_lever` (lever plug out with fingernail, never pull wire), `zif_flip` (flip locking flap, then slide ribbon out), `lift_vertical` (press-fit board-to-board / phone flex, lift straight up), `coax_snap` (antenna U.FL, lift straight up with tweezers/spudger), `jst_pull` (grip housing sides, pull parallel to board), `bail_latch` (swing the metal bar up, then slide the plug out parallel to the board), `not_stated` (the source does not say: camera first, look for a flap, bar or clip).

Never guess the method: a plug pulled the wrong way breaks. Take the direction from the arrow in the manual figure and write it in `direction` (`+x`, `-y`, `+z`...).

### 8.3 Screw fields
`count`, `captive` (true/false/not_stated), `drive` (`phillips_0`, `phillips_00`, `phillips_000`, `phillips_1`, `phillips_2`, `torx_t3`, `torx_t5`, `torx_t6`, `torx_t8`, `torx_t10`, `torx_security`, `torx_security_t8`, `jis_00`, `tri_point_y00`, `nut_5mm`, `spanner_4`, `triangle_2`, `hex_4mm`, `torx_security_t15`, `pentalobe_p2`, `tri_point_y000`, `trilobe`, `jcis`, `super_screw`, `standoff`, `hex_5mm`…), `size` (ISO style `M2x4` or length `4 mm`, use `not_stated` if unknown), `color`, `torque_nm` (for reassembly; only if the source states it), `location`.

### 8.4 Positions (schema 1.1)
- `coordinate_frame`: laptop with **bottom side up**, hinge edge away from the viewer, origin at the front-left corner, x right, y toward the hinge, z up, in mm. `when_flipped` gives the mirrored x.
- `positions: [[x, y], ...]` on screw and connector actions, always with `tol_mm`. Number of positions + `unlocated` must equal `count`.
- `variant` on an action: do it only for that variant. `alternative_to` on a transition: use it instead of the named one. `precondition`: check first. `goals.final`: state after the last step.
- How to measure: section 4, step 7.
- The robot moves to the position and then finds the screw head by camera inside `tol_mm`. It never drives a screw from coordinates alone.

### 8.5 Confidence levels
- `verified` — official manufacturer document AND an independent source agree.
- `official` — official manufacturer document only.
- `community` — iFixit/forum/video only.
- `provisional` — taken from a sibling/related model or general practice. A robot must run these steps in **inspect-first** mode (camera check before acting).
- `conflict` — sources disagree; both values are written in `conflicts`. Default: trust the official manual.

### 8.6 Test reports
After a try on a real device, copy `_template/test_report.md` to the model folder as `test_report.md` and fill it in. Then correct the guide:
- A value measured on the real device beats every document. Add the source `TEST-REPORT` to the step and to `sources.md`, and write the old value in `conflicts`.
- The whole guide worked from start to end: a human may set `review_status: tested_on_device`.
- It stopped early: leave `review_status` as it is, and write in `open_questions` what stopped it.

## 9. Licence and credits

This is a private, non-commercial research project. It is not made, checked or approved by any of the companies named here. All product names and trademarks belong to their owners.

**There is no single licence for the whole repository.** Each part has its own owner:

| Part | Owner | What you may do |
|---|---|---|
| Photos `images/ifixit_*` | [iFixit](https://www.ifixit.com) and its guide authors | [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/): credit iFixit, no commercial use, share changed versions under the same licence |
| Guides `disassembly.yaml` that cite an `IFIXIT-...` source (almost all) | Adapted from iFixit guides: shortened, reordered, turned into steps for a robot, and combined with other sources | The same: CC BY-NC-SA 3.0, credit iFixit |
| Manuals and manual pages from Lenovo (`manuals/*.pdf`, `images/hmm_*`) | © Lenovo | No permission from the owner. Stored for reference only. Do not republish |
| Manuals and manual pages from HP (`manuals/*.pdf`, `images/msg_*`) | © HP | As above |
| Extract and pictures from Apple (`images/apple_*`, `manuals/apple_*`) | © Apple | As above |
| Extract and page captures from Dell (`images/userguide_*`, `manuals/dell_*`) | © Dell | As above |
| Everything else: this README, the scripts in `tools/`, `_template/` | The author of this repository | No licence chosen yet. Ask first |

**Where the credit is:** `sources.md` in each device folder links every guide that was used. `images/sources.md` links every photo to its page. The authors of an iFixit guide are named on that page. `SOURCES.md` lists all sources.

**When you add something:** write the owner and the licence in `images/sources.md` or `manuals/sources.md` on the same day. Not sure that a file may be shared? Store the link, not the file.

**Do you own something here and want it removed or credited differently?** Open an issue in this repository.

**No warranty.** The guides are checked against documents only and can be wrong. Batteries, mains voltage and capacitors can injure or kill. You use the guides at your own risk.
