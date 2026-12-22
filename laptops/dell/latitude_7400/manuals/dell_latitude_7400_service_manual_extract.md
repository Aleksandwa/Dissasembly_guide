# Dell Latitude 7400 Service Manual – extracted procedures

Source: Dell Latitude 7400 Service Manual (official HTML), https://www.dell.com/support/manuals/en-us/latitude-14-7400-laptop/lat7400_service_manual/
Extracted 2026-12-17 in a browser. Steps are condensed; numbers in [ ] match the callouts in Dell's figures.

## Before working inside your computer
1. Save and close files; shut down.
2. Disconnect the computer and all devices from mains.
3. Disconnect network devices and peripherals (network cable: computer end first).
4. Remove media cards / optical discs.

## Safety precautions (standby power)
- Turn off system and peripherals; disconnect from AC; disconnect network/telecom lines.
- Use an ESD field service kit; put removed parts on an anti-static mat.
- Systems with standby power must be unplugged before opening. Unplugging, then pressing and holding the power button for 20 seconds, discharges residual power in the system board. Remove the battery.
- Bond the wrist strap to bare metal.

## Lithium-ion battery precautions
- Discharge the battery completely before removing (run on battery until it no longer turns on).
- Do not crush, drop, mutilate or penetrate; no high temperature; do not disassemble packs/cells.
- No pressure on the battery surface; do not bend; no tools to pry on or against the battery.
- Do not lose screws (puncture risk).
- If the battery is stuck because of swelling, do not try to release it; contact Dell support.

## Removing the base cover
1. Loosen the eight captive screws.
2. Use a plastic scribe to pry the base cover at the indents near the left and right hinges [1]; work along the edges [2].
3. Lift the base cover off.

## Removing the battery
1. Remove the base cover.
2. Pull the tag to disconnect the battery cable from the system board [1].
3. Loosen the two captive screws [2] (4-cell battery; a 3-cell battery has a single captive screw).
4. Lift the battery out [3].

## Removing the coin cell
1. Base cover, battery removed.
2. Disconnect the LED daughterboard cable [1]; peel it back from over the coin cell [2].
3. Disconnect the coin-cell cable [1]; remove the coin cell [2].

## Removing the memory
1. Base cover, battery removed.
2. Pry the securing clips until the module pops up [1]; lift it from the connector [2].

## Removing the heatsink fan assembly
1. Base cover, battery, WWAN card removed. (Heatsink and fan are separate parts.)
2. Disconnect the fan cable [1].
3. Remove 2x M2x3 on the fan case (order 2 > 1) and 4x M2x3 on the heatsink (order 4 > 3 > 2 > 1) [2].
4. Lift the assembly out [3]; one screw secures the fan to the heatsink.

## Removing the display assembly (read in an earlier pass)
1. Base cover, battery removed.
2. Remove 1x M2x4 from the display-cable bracket; remove the bracket.
3. Disconnect the display cable from the system board; unroute it.
4. Open the display to 180°, lay flat.
5. Remove 6x M2.5x4 hinge screws; separate the display assembly from the palmrest.

## Removing the system board (read in an earlier pass)
Prerequisites: base cover, battery, memory, SSD, WLAN, heatsink-fan (optional – board can come out with heatsink), power adapter port, display assembly.
1. Remove 1x M2x4 display-cable bracket; disconnect the display cable.
2. Remove 1x M2x4 WWAN antenna bracket; disconnect the power-button/fingerprint cable and WWAN antenna cables.
3. Remove 2x M2x4 USB Type-C bracket.
4. Disconnect coin-cell, speaker, LED-board, USH-board and touchpad cables.
5. Remove 2x M2x2.5 DDR ESD bracket.
6. Remove 2x M2x4 board screws (3x M2x3 on models with fingerprint reader / WWAN).
7. Lift the system board from the palmrest.

## After working inside your computer
Replace all screws (no loose screws inside), reconnect devices, power on.

---

# Second reading, 2026-12-22 (pages that were blocked before). Condensed.

Every procedure starts with: before working inside your computer, base cover off, battery out.

- **SSD (M.2 2280 shown; 2230 has its own bracket and plate):** loosen 3 captive screws; remove plate; lift slightly and pull out.
- **WLAN card:** 1x M2x3; bracket; 2 antenna cables; lift slightly and slide out.
- **WWAN card:** 1x M2x3; bracket; antenna cables; remove card.
- **Power adapter port:** 1x M2x3; bracket; unplug cable; lift port out.
- **Speakers:** unplug; unroute cable near the coin cell; peel tape at the touchpad button board; 4x M2x3; lift out.
- **LED daughterboard:** unplug ribbon; 1x M2x3; lift.
- **Touchpad button board (speakers out first):** unplug at touchpad module; 2x M2x2.5; remove.
- **Smart card reader (SSD and speakers out first):** unplug at USH board; unplug touchpad button cable; 4x M2x2.5; remove.
- **Hinge cap (display assembly off):** open hinges to 90 degrees; slide cap toward the right hinge and lift.
- **Hinges:** unroute antenna and display cables; 4x M2.5x5; lift.
- **Display bezel:** pry at the indents beside the hinges, then along the outer edges.
- **Display panel:** 4x M2x2.5; flip the panel over. Do not pull the stretch-release tapes; do not separate the brackets from the panel. Peel tape, open latch, unplug the eDP cable.
- **Camera / microphone module:** unplug; pry off with a plastic scribe.
- **Display cable:** peel the tape at the camera module; peel the cable out of its channel.
- **Power-button board (system board and speakers out first):** 2x M2x2.5; remove. With fingerprint reader it also has a cable to the system board.
- **Keyboard (system board, coin cell, power-button board out first):** unplug keyboard and backlight ribbons at the touchpad module; 19x M1.6x2 (carbon fibre) or 21x M1.6x2 (aluminium); separate from palmrest; 5x M2x2 to split keyboard from support plate.

# Specifications (Setup and Specifications manual)

- Width 321.35 mm, depth 214.08 mm. Height aluminium 16.75 front / 18.20 rear; carbon fibre 17.82 / 18.96 mm.
- Battery 3-cell 42 Wh: 200.5 x 95.9 x 5.7 mm, 192.5 g. 4-cell 60 Wh: 238 x 95.9 x 5.7 mm, 270 g. Coin cell CR2032.
