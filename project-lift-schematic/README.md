# Project L.I.F.T. schematic set

Drawings and notes for the 1:12 cargo transport rover (NASA HUNCH, LLASO Project 2), built from the team's
Nov 16, 2026 project check.

| File | What it is |
|---|---|
| `Project-LIFT-Schematic.pdf` | 15 pages, 11 × 8.5 in: cover plus sheets S1 to S14, each with notes and a title block |
| `index.html` | The same set as one web page (works in light and dark mode) |
| `images/*.png` | Every drawing at 2x, ready for slides or a doc |
| `figures/*.svg` | Every drawing as a vector file |
| `src/` | Python that draws everything (`kit.py`, `parts.py`, `sheets_*.py`), the words (`content.py`) and `build.py` |

## Sheets

| Sheet | Drawing |
|---|---|
| Cover | Mission route from the landing pad to the habitat port |
| S1 | System block diagram |
| S2 | Power distribution and power budget |
| S3 | Pico 2 pin map |
| S4 | Motor drives (four TB6612s, PCA9685 #2) |
| S5 | Servos, arm joints and saddle clamps |
| S6 | Pi 5, cameras, radios and the habitat station |
| S7 | Mechanical arrangement: top, side and front views |
| S8 | Loading from underneath, with the tip-angle chart |
| S9 | Stability and drive physics |
| S10 | Weight-shift trim slide: the saddle and module slide on a rack and pinion |
| S11 | Docking port section and interlock |
| S12 | Mission states, override, safe stop and where the code runs |
| S13 | The 22 HUNCH requirements and how each is covered |
| S14 | Values to confirm and sources |

## What comes from where

- **From the Nov 16 check:** masses, CG, dimensions, the tip table, the pin plan, the parts and I2C addresses,
  the power budget and the requirement table.
- **From datasheets:** TB6612 limits, INA226 shunt range and address pins, the L16 being a 12 V part,
  the Pi 5 USB current setting, RPLIDAR C1 and BNO085 interface details, the RP2350-E9 erratum.
  Links are on sheet S14.
- **Proposed (not in the check):** anything in a dashed box or with an orange "proposed" tag, listed on S14.
  The biggest one is the loading fix: the drawings show lift from underneath, the check's recommendation,
  because the team's decision isn't recorded in the check. The trim slide on S10 (added in Rev B) is also
  proposed: its masses come from the check, but the travel, pinion and servo are chosen values.

The drawings are schematic. They are not CAD exports or photos, and they show no test results. Heights,
the module diameter and the turret, mast and panel positions are drawn to look right, not measured.

## Rebuild

```sh
python3 project-lift-schematic/src/build.py          # needs Python 3, Pillow and Chrome or Chromium
python3 project-lift-schematic/src/build.py --no-png # skip the PNG exports
```

Edit numbers or wording in `src/content.py` (notes, requirement table, items to confirm) or the drawing
code in `src/sheets_elec.py` and `src/sheets_mech.py`, then rebuild.

To add real CAD renders or photos, put them in `images/` and add them next to the matching sheet in your report.
They are the best proof that the drawings match the build.

## Credit

Drawings generated with Claude from the team's Nov 16 design data. Team: Viraj Maheshwari (lead design),
Lohitaksh (mechanics), Nikhilesh (electronics); advisor Mr. Berry.
