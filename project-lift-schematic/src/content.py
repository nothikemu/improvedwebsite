"""Words for the schematic set: sheet headings, notes, the requirement
table and the list of values still to confirm.

Facts come from the team's Nov 16, 2026 project check unless a line says
"proposed" (a value chosen for the drawings that the team should confirm)
or names a datasheet.
"""

PROJECT = "Project L.I.F.T."
PROGRAM = "NASA HUNCH · LLASO Project 2 (LLASO-P2-XPORT-2026)"
REV = "Rev B · 2026-12-15"
SOURCE = "Source: Nov 16, 2026 project check"
TEAM = "Viraj Maheshwari (lead design) · Lohitaksh (mechanics) · Nikhilesh (electronics) · advisor Mr. Berry"
CREDIT = "Drawings generated with Claude from the team's Nov 16 design data. Schematic, not CAD; no test results shown."

SUMMARY = ("A 1:12 rocker-bogie rover drives between the cargo module's legs, lifts it about 1 in on a saddle, "
           "carries it over rocks and a 10° slope, and backs it into a sealed habitat port.")

FIGURES = [
    ("3.74 kg", "rover with electronics, CG 9.5 in from the rear"),
    ("1.0 in", "clearance each side: 15.7 in rover, legs ≥ 17.7 in apart"),
    ("27°", "worst tip angle with the module on the saddle"),
    ("19 N", "drive force against ≈ 6 N needed on loose sand"),
    ("24.4 Wh", "3S LiPo, ≈ 35 min of driving"),
    ("13 of 22", "HUNCH requirements covered by a design feature"),
]

# (sheet number, heading that states the point, notes as HTML paragraphs)
NOTES = {
    0: ("Six missions, one route: pad to cargo to habitat port",
        ["The course follows the six HUNCH missions: leave the landing zone, find the cargo, pick it up, "
         "carry it over rocks and a 10° slope, place it at the receiving zone, and log the whole cycle.",
         "Sheets S1 to S6 are the electronics, S7 to S11 the mechanics and physics, S12 the software, "
         "S13 the requirement check and S14 what still needs a decision."]),
    1: ("Two computers split the work: the Pi 5 plans, the Pico 2 moves",
        ["The <b>Pi 5</b> runs the mission steps, lidar, cameras, LoRa and the habitat web page, and sends "
         "targets to the Pico 2 over USB serial.",
         "The <b>Pico 2</b> does everything that needs exact timing: encoder counting, motor and servo output "
         "through two PCA9685 boards, switches, tilt and current.",
         "One battery feeds a 12 V bus, a 6 V 20 A converter for the servos and a 5 V converter for the Pi.",
         "All four motor drivers share one standby line (GP20), so one pin stops every motor."]),
    2: ("Every amp passes one fuse, one current sensor and one kill switch",
        ["3S LiPo (11.1 V nominal, 12.6 V full, 24.4 Wh) behind a 3S BMS. The 10 W panel charges it through "
         "the CN3722 MPPT charger (input 7.5 to 28 V, charge voltage set by a resistor divider).",
         "12.6 V full charge stays under the TB6612's 13.5 V supply limit.",
         "<b>INA226 at 0x45</b> (A0 and A1 to VS). Its full scale is ±81.92 mV, so a 5 mΩ shunt reads up to "
         "≈ 16.4 A. The usual 0.1 Ω breakout shunt would clip at 0.82 A: swap it or use an external shunt.",
         "R1/R2 scale 12.6 V to 2.68 V for GP26, under the Pico's 3.3 V ADC limit.",
         "Run times count 80 % of 24.4 Wh as usable (19.5 Wh)."]),
    3: ("23 of the Pico 2's 26 GPIO pins are used, with 3 spare",
        ["GP0 to GP11: six encoders, two pins each, counted by PIO so no counts are missed. "
         "Encoders run on 3.3 V so their outputs never exceed the Pico's inputs.",
         "GP12 to GP15 and GP18/19: switches close to ground with the internal pull-ups on. "
         "This sidesteps the RP2350-E9 erratum, which affects inputs that rely on the internal pull-downs.",
         "GP16/17: one I2C bus for both PCA9685s (0x40, 0x41), the BNO085 (0x4A) and the INA226 (0x45).",
         "GP20 standby, GP26 battery volts, GP27 L16 position. Spare: GP21 (UART1 RX, ready for the BNO085's "
         "UART-RVC mode at 115200 baud), GP22, GP28."]),
    4: ("Four TB6612 drivers run six wheels and the saddle lift",
        ["PCA9685 #2 (0x41, ≈ 1 kHz) makes the seven speed signals. Direction pins come from spare channels "
         "on both boards, set fully on or off.",
         "TB6612 per channel: 1.2 A average, 3.2 A peak; supply 2.5 to 13.5 V.",
         "Wheels M1 to M3 on the left and M4 to M6 on the right, front to rear. 12 V, 105 rpm gearmotors with encoders.",
         "DRV4 drives the 12 V Actuonix L16 on channel A; its pot reads back on GP27.",
         "A 10 kΩ pull-down on STBY keeps every driver off while the Pico boots or resets."]),
    5: ("Eight servos share one 6 V, 20 A rail; all stalled at once they draw ≈ 16.6 A",
        ["PCA9685 #1 (0x40) runs at 50 Hz for the servos on CH0 to CH7.",
         "The turret sits on a lazy Susan bearing so the arm's tipping load doesn't bend the servo shaft. "
         "The Pi camera rides on the turret.",
         "Clamps S5 and S6 hold the module on the saddle. Their switches (GP13, GP14) must read closed before "
         "the rover drives off.",
         "C2 (1000 µF) on the rail absorbs servo start-up surges.",
         "S7 drives the trim slide on S10. It needs an MG996R (the old rack's MG90S is too weak); check one is "
         "free. Even on top of the 16.6 A, its 2.5 A stall keeps the rail under 20 A."]),
    6: ("The Pi 5 uses all four USB ports, so setup and override run over Wi-Fi",
        ["USB: Pico 2, RPLIDAR C1 (UART at 460800 baud through its USB adapter; 5 V, 230 mA), stereo camera, "
         "LoRa radio. Together ≈ 0.6 A of the Pi's 1.6 A.",
         "The Pi camera (CSI) on the turret watches the claw.",
         "Powered from a 5 V, 5 A converter. Fed through the GPIO 5 V pins, the Pi limits USB to 0.6 A unless "
         "<code>usb_max_current_enable=1</code> is set in config.txt.",
         "At the habitat, a laptop browser shows the camera, live data and STOP over the Pi's Wi-Fi hotspot. "
         "A second LoRa radio sends PORT READY and backup commands."]),
    7: ("The rover fits between the module's legs with 1 in to spare on each side",
        ["Width over wheels 15.7 in; the landing legs stand at least 17.7 in apart: (17.7 − 15.7) ÷ 2 = 1.0 in a side.",
         "The saddle rises ≈ 1 in on the L16 so the feet leave the ground. The stowed arm must clear the module's belly.",
         "The module is 24.0 in long with its docking ring, so it fits the 24 in cube.",
         "Lengths, wheel size, mass and CG come from the check. Heights, module diameter and the turret, mast and "
         "panel positions are drawn schematically: confirm them in CAD."]),
    8: ("Lifting from underneath keeps the worst tip angle at 27°, well above the 10° course slope",
        ["<b>Proposed fix.</b> The check recommends it; the decision was due Nov 18 and isn't recorded here.",
         "With the turret at the front, the arm can't move the module onto the saddle: held in front it tips the "
         "rover at 3.7°, and the heavy module held beside it tips at 5.4°.",
         "Lifting from underneath keeps the module over the middle of the rover. The L16 moves from the boom to "
         "the saddle, so it costs nothing extra; the arm stays for the small cargo pods and the camera.",
         "Other options: a side crane (works, but needs fold-out legs and is the hardest to build) or a front "
         "crane (shoulder up ≈ 7 in plus a wrist servo; not recommended)."]),
    9: ("Tipping depends on the mass ratio, not on gravity, so the heavy module is the honest test",
        ["<b>A.</b> On a side slope the rover tips when the vertical through its CG passes the downhill wheel: "
         "tan θ = d ÷ h. Every row of the tip table implies a CG 200 to 245 mm high, so the numbers agree.",
         "<b>B.</b> Both weights scale with g. Full size on the Moon the rover and module weigh 10,530 N and "
         "9,720 N; the 7 lb 11 oz test module keeps that ratio at 1:12.",
         "<b>C.</b> Needed force ≈ 6 N rolling plus W sin θ, with W = 42.3 N for the rover and light module on "
         "Earth. It meets the 19 N available near 18°, which is why the check calls 15° borderline.",
         "<b>D.</b> Worked numbers behind the speed, torque, run time and recharge figures."]),
    10: ("The trim slide moves the module itself, the only mass on board heavy enough to shift the balance",
         ["<b>Proposed.</b> It replaces the battery balance rack. The saddle rides on a printed rack and pinion "
          "with ±1.5 in of travel, driven by servo S7 (PCA9685 #1, CH7), so it needs no new wiring or pins.",
          "CG shift = mass moved × distance ÷ total mass. Sliding the 7 lb 11 oz module 1.5 in moves the CG "
          "18 mm, about 44 % of what a 10° slope does. A 1 kg weight slid as far moves it less than 5 mm and "
          "makes every climb harder.",
          "A port straddle carrier needs no counterweight because the container hangs between its wheels. "
          "Lifting from underneath works the same way, upside down.",
          "Uses: centre the saddle under the module at pickup (the rover can stop up to 1.5 in off), even out "
          "the wheel loads on the flat with a kitchen scale under each wheel, and shift uphill before the slope.",
          "The light module already tips only past 36°, so the slide matters most in the heavy-module tests."]),
    11: ("The hatch opens only after the seated switch proves the seal is closed",
         ["The rover backs the module's collar into a flat wall port. Magnets in the flange pull it in and the "
          "foam ring squeezes shut.",
          "3.5 in hatch (1.06 m full size) in a plywood wall with a 3.6 in hole.",
          "The seated switch (GP15) must close before the rover sends SEATED and the hatch opens. "
          "Closing the hatch if SEATED drops is proposed.",
          "Proof at CDR: switch log during docking, and sand poured around the seal with the inside checked.",
          "Agree with the Project 3 team which way the module enters the port."]),
    12: ("Every step can be taken over by hand, and any fault drops STBY to stop the motors",
         ["The mission runs as a chain of states, one per HUNCH mission. Loading and docking have their own "
          "checked sub-steps.",
          "Override from the habitat page (Wi-Fi) or by LoRa; resuming returns to the same step.",
          "Safe stop is handled by the Pico, so it works even if the Pi hangs. The 15° tilt limit and 0.5 s "
          "heartbeat are proposed.",
          "Status on Nov 16: only the stereo hazard check was written (14 tests pass). The rest is still to write."]),
    13: ("13 of 22 HUNCH requirements are covered; self-parking is the only gap",
         ["Covered means a part of the design answers the requirement. It is not yet tested.",
          "Seven of the eight partly-covered rows wait on the loading fix or the current sensor."]),
    14: ("Values marked proposed need a team decision before CDR",
         []),
}

# From the prompt, our design, how we prove it at CDR, coverage
REQS = [
    ("Handle the module's mass at 1/6 g (scaled)", "1:12 module: 3.47 kg real mass, 1 lb 4 oz Moon weight",
     "Lift the light module; tip tests with the heavy one", "Partly"),
    ("Unprepared regolith", "Rocker-bogie, 3.9 in grouser wheels, stereo hazard check, lidar",
     "Sand and gravel course with rocks and a 10° slope", "Covered"),
    ("Dust-sealed coupling, 1 to 2 m opening", "Foam-sealed port, 3.5 in hatch (1.06 m full size)",
     "Pour sand around the seal and check inside", "Covered"),
    ("Autonomous with human override", "Pre-mapped route, markers, lidar; override over Wi-Fi and LoRa",
     "One full hands-off run, then a takeover", "Covered"),
    ("Solar plus battery", "10 W panel, CN3722 charger, 3S LiPo, BMS",
     "Measured recharge time and power model", "Partly"),
    ("No spacewalks", "Nothing needs a person on the course", "Same full run", "Covered"),
    ("Seals and joints handle dust", "Electronics sealed in the body; port seal",
     "Wheel motors sit outside the body: show the knuckles are covered or explain", "Partly"),
    ("Dock seals before the hatch opens", "Collar presses the foam; seated switch before hatch open",
     "Switch log during docking", "Covered"),
    ("Push against a straight surface (airlock)", "Rover backs the module into a flat wall port",
     "Docking run, seated switch", "Covered"),
    ("Gripper or holder for a round load", "Saddle and clamps, plus the claw", "Depends on the loading fix", "Partly"),
    ("Mission 1: leave the landing zone", "Drive, turn, avoid the lander", "Course run", "Covered"),
    ("Mission 2: find and line up with the cargo", "Markers on the module, lidar", "Course run", "Covered"),
    ("Mission 3: pick up and secure", "Lift and clamps", "Depends on the loading fix", "Partly"),
    ("Mission 4: carry over rocks and slopes", "Rocker-bogie", "Course run with the module on board", "Covered"),
    ("Mission 5: place in the receiving zone", "Dock, or set down on stands", "Docking run", "Partly"),
    ("Mission 6: full cycle with time, distance, energy, accuracy", "Encoders, markers, timer",
     "Needs the current sensor for energy", "Partly"),
    ("Excellence: full autonomous route from pad to dock", "Mission steps on the Pi", "Hands-off run on video", "Covered"),
    ("Excellence: dust seal tested with a regolith substitute", "Foam seal", "Sand test", "Covered"),
    ("Excellence: power model with solar recharge time", "Spreadsheet plus measured data",
     "Needs the current sensor", "Partly"),
    ("Innovation: self-parks in a garage", "Not planned yet", "One extra marker and a few lines of code", "Gap"),
    ("Innovation: camera feed on a habitat display", "Pi web page with the camera and live data",
     "Show it on a laptop during the run", "Covered"),
    ("High school: module fits a 24 in cube", "24.0 in long with the docking ring", "Measure it", "Covered"),
]

# Values the drawings needed that the check does not give
CONFIRM = [
    ("Loading fix", "Drawn as lift from underneath, the check's recommendation. Record the team's decision.", "S7, S8"),
    ("Fuse and main wiring", "F1 15 A, 14 AWG from the battery to the bus", "S2"),
    ("Current shunt", "5 mΩ for the INA226 (≈ 16.4 A full scale)", "S2"),
    ("Battery sense", "100 kΩ / 27 kΩ divider with 100 nF to GP26", "S2"),
    ("Bulk capacitors", "C1 470 µF at the drivers, C2 1000 µF on the servo rail", "S2, S5"),
    ("Pi supply", "U8: 5 V, 5 A converter from the 12 V bus", "S2, S6"),
    ("STBY pull-down", "10 kΩ to ground", "S4"),
    ("Motor PWM", "PCA9685 #2 at ≈ 1 kHz; channel order and wheel-to-driver mapping as drawn", "S4"),
    ("Wheel motor current", "Check stall current against the TB6612's 1.2 A per channel", "S4"),
    ("L16 wiring", "Wire colours differ between sources: wire by the datasheet. Pot powered from 3.3 V", "S4"),
    ("Servo roles", "S0 turret, S1 shoulder, S2 elbow, S3 wrist, S4 claw, S5/S6 clamps, S7 trim slide", "S5"),
    ("Trim slide", "±1.5 in travel; 24-tooth module-2 pinion (Ø 48 mm) on an MG996R; printed rails. Force figures "
     "assume a 0.3 kg carriage and friction μ ≤ 0.3. Check the stowed arm clears the saddle's path", "S10"),
    ("Pi and Pico messages", "20 per second each way; 0.5 s heartbeat timeout", "S6, S12"),
    ("Safe stop limits", "15° tilt; hatch closes if SEATED drops", "S11, S12"),
    ("Geometry", "Rover length ≈ 20 in; heights, module diameter, turret, mast and panel positions", "S7"),
]

SOURCES = [
    ("Project L.I.F.T. full project check and CDR plan, Nov 16, 2026 (team document)", None),
    ("Toshiba TB6612FNG datasheet", "https://toshiba.semicon-storage.com/info/docget.jsp?did=10660"),
    ("TI INA226 datasheet", "https://www.ti.com/lit/gpn/ina226"),
    ("Actuonix L16 datasheet", "https://cdn.robotshop.com/media/F/Fir/RB-Fir-111/pdf/ActuonixL16Datasheet.pdf"),
    ("Raspberry Pi 5 USB power delivery white paper",
     "https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf"),
    ("RPLIDAR C1 wiki (Waveshare)", "https://waveshare.com/wiki/RPLIDAR_C1"),
    ("Adafruit BNO085 guide", "https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085"),
    ("CN3722 datasheet", "https://www.mikrocontroller.net/attachment/563792/CN3722-CONSONANCE.pdf"),
    ("Wheel gearmotor, 12 V 105 rpm with encoder (RobotShop)",
     "https://robotshop.com/products/e-s-motor-12v-micro-metal-gearmotor-w-encoder-cable-105rpm"),
    ("RP2350-E9 erratum overview (Hackaday)",
     "https://hackaday.com/2024/09/04/the-worsening-raspberry-pi-rp2350-e9-erratum-situation/"),
]

NOT_SEEN = ("Not consulted: the CAD files, the parts spreadsheets, the project website and the HUNCH project page "
            "were not reachable when these drawings were made.")
