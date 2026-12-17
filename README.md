# Electronics Disassembly Dataset (for robotic disassembly)

This dataset describes how to take apart consumer electronics so a robot (or an AI planning for a robot) can do it **safely**.
Every device is described as a **state machine**: the device moves from state to state (e.g. `intact → base_cover_off → battery_removed`) through **transitions** (steps). Each transition lists exactly which fasteners, connectors, clips and tools are involved, how to verify success, and which source the information came from.

> **Instructions for any AI reading this file:** Read this whole README before reading or adding a device. Follow the schema in section 4 exactly. Never invent a screw count, size or order: if no source states it, write `not_stated` and lower the confidence. Always cite sources by ID.

---

## 1. Priorities (in this order)

1. **Remove the battery safely** (lithium-ion pack first; then coin cell / CMOS battery if possible). This is the primary goal of every laptop/phone guide.
2. **Never puncture, bend, crush or pry on a battery.** Disconnect the battery connector *before* touching anything else inside.
3. **Bonus goal A:** remove the system board (motherboard).
4. **Bonus goal B:** remove the display (screen) assembly.
5. Screens/monitors have **no battery**; their primary goal is: unplug from mains, separate the mains power board, and isolate hazardous parts (CCFL backlight lamps contain **mercury**; LCD panels > 100 cm² and PCBs > 10 cm² need selective treatment under EU WEEE 2012/19/EU).

## 2. Folder architecture

```
dataset/
├── README.md                 ← this file (schema + rules)
├── SOURCES.md                ← master list of ALL sources searched, what was found, and what failed
├── _template/
│   └── disassembly.yaml      ← copy this to start a new device
├── laptops/                  ← <type>
│   ├── dell/                 ← <manufacturer> (lowercase)
│   │   └── latitude_7400/    ← <model> (lowercase, spaces → _)
│   │       ├── disassembly.yaml   ← the machine-readable state machine (THE guide)
│   │       ├── sources.md         ← sources for this device, with IDs used in the yaml
│   │       ├── manuals/           ← full official manuals (PDF) + sources.md (file → URL, and links to blocked downloads)
│   │       └── images/            ← step photos / manual page captures + sources.md (file → URL)
│   └── lenovo/
│       ├── thinkpad_x390/
│       └── thinkbook_14s_yoga_itl/
├── screens/
│   ├── hp/zr2440w/
│   └── dell/u2311h/
└── phones/                   ← empty, ready for expansion
```

Naming rules:
- type folders: `laptops`, `screens`, `phones`, `tablets`, `desktops`, … (plural, lowercase)
- manufacturer: lowercase brand (`dell`, `lenovo`, `hp`, `apple`, `samsung`)
- model: lowercase, underscores, include generation suffix when one exists (`thinkbook_14s_yoga_itl`, not `thinkbook`)
- image names: `<source>_<step>_<what>.jpg` e.g. `ifixit_s2_battery_connector.jpg`, `hmm_p80_1080_builtin_battery_x390.jpg`

## 3. Device status (current content)

| Device | Path | Battery removal | Display | Motherboard | Confidence |
|---|---|---|---|---|---|
| Dell Latitude 7400 (clamshell) | `laptops/dell/latitude_7400` | yes | yes | yes (2 prerequisites not fully extracted) | verified (Dell service manual + iFixit) |
| Lenovo ThinkPad X390 (20Q0/20Q1) | `laptops/lenovo/thinkpad_x390` | yes (+ UEFI battery disable) | yes | yes | verified (Lenovo HMM + iFixit) |
| Lenovo ThinkPad T480 (20L5/20L6) | `laptops/lenovo/thinkpad_t480` | yes (removable + built-in, UEFI disable) | yes | yes | verified (Lenovo HMM + iFixit) |
| Lenovo ThinkPad T470 (20HD/20HE/20JM/20JN) | `laptops/lenovo/thinkpad_t470` | yes (removable + built-in, UEFI disable) | yes | yes | verified; battery screw count conflict |
| Lenovo ThinkPad T14 Gen 1 (20S0/20S1/20UD/20UE) | `laptops/lenovo/thinkpad_t14_gen1` | yes (UEFI disable) | yes | yes | verified (Lenovo HMM + iFixit) |
| HP EliteBook 840 G5 | `laptops/hp/elitebook_840_g5` | yes | yes | yes | official (Healthcare Edition MSG) + iFixit; Torx T8/T9 conflict |
| Lenovo ThinkBook 14s Yoga ITL (20WE) | `laptops/lenovo/thinkbook_14s_yoga_itl` | yes | yes | yes | official (Lenovo HMM; no second source found) |
| HP ZR2440w (24" LED monitor) | `screens/hp/zr2440w` | n/a | n/a | boards | provisional (sibling-model HP EOL docs) |
| Dell U2311H / U2311Hb (23" CCFL monitor) | `screens/dell/u2311h` | n/a | n/a | boards | provisional (official teardown does not exist) |

## 4. The schema (`disassembly.yaml`)

Top-level keys:

| key | meaning |
|---|---|
| `schema_version` | currently `"1.0"` |
| `device` | `category`, `manufacturer`, `model`, `aliases`, `machine_types`, `not_this_device` (look-alike models the guide does NOT apply to), `identification` (how to confirm the model on the unit) |
| `goals` | `primary` and `bonus` target states |
| `tools` | list of `{id, description}`; steps reference tools by `id` |
| `hazards` | list of `{id, description, mitigation}` |
| `states` | list of `{id, description}` — every state the device can be in |
| `transitions` | the steps (see below) |
| `open_questions` | known gaps / conflicts a human must check |

Each **transition**:

```yaml
- id: T02_remove_battery
  from: S2_base_cover_off          # state required before
  to: S3_battery_removed           # state after success
  requires: [T01_remove_base_cover]  # other transitions that must be done first (DAG)
  goal_relevant: primary           # primary | bonus_display | bonus_motherboard | prerequisite | optional
  actions:                         # executed in order
    - op: disconnect_connector
      target: battery cable at system board
      method: pull_tab              # see vocabulary below
      tool: fingers
      note: do this FIRST, before any screw
    - op: loosen_screws
      count: 2
      captive: true
      drive: phillips_0
      size: not_stated
      location: battery top edge
  verify: battery lifted free; no cable attached
  on_failure: battery stuck/swollen -> STOP, do not pry, flag for human
  images: [images/ifixit_s2_battery_connector.jpg]
  sources: [DELL-SM#removing-the-battery, IFIXIT-198636#2]
  confidence: verified
  conflicts: []                    # list disagreements between sources here
```

### 4.1 Action vocabulary (`op`)
`power_off`, `unplug_ac`, `disconnect_peripherals`, `firmware_setting` (BIOS/UEFI), `eject_tray`, `remove_accessory` (pen, SIM tray…), `flip` (turn device over), `place` (position/orientation), `loosen_screws` (captive screws, stay in part), `remove_screws` (screws come out — robot must store them), `pry` (plastic tool along a seam), `release_latch` / `release_clips`, `disconnect_connector`, `peel` (tape/mylar), `unroute_cable`, `lift_remove`, `slide_out`, `rotate` (hinge/lid), `press_hold` (e.g. power button), `wait`, `inspect`.

### 4.2 Connector `method` vocabulary
`pull_tab` (pull tag/loop straight out), `fingernail_lever` (lever plug out with fingernail, never pull wire), `zif_flip` (flip locking flap, then slide ribbon out), `lift_vertical` (press-fit board-to-board, lift straight up), `coax_snap` (antenna U.FL, lift straight up with tweezers/spudger), `jst_pull` (grip housing sides, pull parallel to board).

### 4.3 Screw fields
`count`, `captive` (true/false/not_stated), `drive` (`phillips_0`, `phillips_00`, `phillips_000`, `phillips_1`, `phillips_2`, `torx_t5`, `hex_5mm`…), `size` (ISO style `M2x4`, use `not_stated` if unknown), `color`, `torque_nm` (for reassembly; only if the source states it), `location`.

### 4.4 Confidence levels
- `verified` — official manufacturer document AND an independent source agree.
- `official` — official manufacturer document only.
- `community` — iFixit/forum/video only.
- `provisional` — taken from a sibling/related model or general practice. A robot must run these steps in **inspect-first** mode (camera check before acting).
- `conflict` — sources disagree; both values are written in `conflicts`. Default: trust the official manual.

## 5. Safety rules every robot plan must enforce

1. Device off and AC/mains unplugged before any other transition (`S0 → S1`).
2. Laptops: battery connector is disconnected **immediately** after the bottom cover is off, before any other connector, screw or part. If the manufacturer offers a firmware "disable built-in battery"/ship mode (e.g. ThinkPad), do it first when the device still boots.
3. Never use metal tools near battery cells. Never pry on/against the battery. If a battery is swollen, stuck, hot, or damaged → **stop and hand over to a human**; place in a fire-safe bin.
4. Keep removed screws in per-step bins (loose screws can puncture cells / short boards).
5. ESD: ground the robot end-effector / work surface before touching boards.
6. Monitors: unplug mains and wait (power-supply capacitors). Handle CCFL lamps (U2311H) without breaking them — mercury. Never break the LCD glass.
7. When the observed device does not match the images/description → stop (wrong variant).

## 6. How to add a new device (for any AI)

1. Identify the exact model + machine type / regulatory model. Note look-alikes in `not_this_device` (e.g. Latitude 7400 vs Latitude 7400 2-in-1 are different machines).
2. Search, in this order, and log **every** search in `SOURCES.md`, including failures:
   1. Manufacturer service manual / Hardware Maintenance Manual (Dell: dell.com/support/manuals …; Lenovo: `download.lenovo.com/pccbbs/mobiles_pdf/<model>_hmm_en.pdf` or `download.lenovo.com/consumer/mobiles_pub/<model>_hmm.pdf`; HP: Maintenance & Service Guide and "Product End-of-Life Disassembly Instructions" at hp.com/go/recyclers).
   2. iFixit device page `ifixit.com/Device/<Brand>_<Model>` (battery, motherboard, display guides).
   3. A third independent source when 1 and 2 disagree or one is missing (manualslib, repair forums such as badcaps.net, teardown videos).
3. Download the full manuals into `manuals/` (if a site blocks automated download, list the URLs in `manuals/sources.md` so a human can fetch them).
4. Save step images into `images/` with the naming rule above, and reference them from the yaml.
5. Copy `_template/disassembly.yaml`, fill it in, cite every action with a source ID, set `confidence`.
6. Write `sources.md` for the device (ID → URL → what it contained → date accessed).
7. Add a row to the table in section 3 and add all sources to `SOURCES.md`.

## 7. Known limitations of the current data

- Dell's servers (dl.dell.com) refuse non-browser downloads, so the Dell PDFs and Dell figure images are listed as links in `manuals/sources.md` instead of being stored. Open them in a normal browser and save them into the folder.
- No official teardown exists for the Dell U2311H (Dell only publishes monitor teardowns for models shipped from 2018). The U2311H guide is provisional.
- The HP ZR2440w end-of-life document itself could not be retrieved (HP's recycler site had an expired TLS certificate; mirrors blocked automated access). The guide is built from two sibling HP documents (ZR24w, ZR2040w) and must be verified on a real unit.
