"""Electrical sheets S1-S6 of the Project L.I.F.T. drawing set."""
from kit import Svg, block, pins, tw
from parts import front_view, bar

ELEC_KEY = [("pwr", "12 V battery bus"), ("6v", "6 V servo rail"), ("5v", "5 V"),
            ("3v", "3.3 V logic"), ("gnd", "ground"), ("sig", "signal / PWM"),
            ("i2c", "I2C"), ("usb", "USB"), ("mot", "motor leads"), ("rf", "radio link"),
            ("dash", "proposed, not in check")]


# ---------------------------------------------------------------- S1
def s1():
    s = Svg(1000, 670, "s1", "System block diagram")
    PX, PW = 20, 190
    block(s, PX, 30, PW, 50, "Solar panel · 10 W", "stands upright")
    block(s, PX, 104, PW, 50, "CN3722 MPPT charger", "set to 12.6 V (3S)")
    block(s, PX, 178, PW, 64, "3S LiPo + 3S BMS", sub_rows=["11.1 V nominal, 12.6 V full", "24.4 Wh"])
    block(s, PX, 266, PW, 64, "Fuse · INA226 shunt", sub_rows=["kill switch", "every amp is measured"])
    for y1, y2 in ((80, 104), (154, 178), (242, 266)):
        s.arrow([(115, y1), (115, y2)], "pwr")
    # 12 V bus
    s.wire([(210, 298), (232, 298)], "pwr")
    s.wire([(232, 124), (232, 616)], "pwr")
    s.dot(232, 298, "pwr")
    s.text(224, 470, "12 V bus · 9.0–12.6 V", "ts tc-pwr tb", "middle", -90)
    block(s, 255, 98, 170, 52, "5 V · 5 A buck", "for the Pi 5", cls="boxa")
    s.arrow([(232, 124), (255, 124)], "pwr")
    s.arrow([(425, 124), (470, 124)], "5v")
    block(s, 255, 590, 170, 52, "6 V · 20 A buck", "servo rail")
    s.arrow([(232, 616), (255, 616)], "pwr")
    s.arrow([(425, 616), (760, 616)], "6v")
    s.arrow([(232, 548), (470, 548)], "pwr")
    s.dot(232, 548, "pwr")
    # computers
    block(s, 470, 40, 230, 120, "Raspberry Pi 5", sub_rows=[
        "mission steps, marker reader", "stereo hazard check, lidar", "LoRa, habitat web page", "data log"])
    block(s, 470, 300, 230, 110, "Raspberry Pi Pico 2", sub_rows=[
        "encoders counted by PIO", "motor + servo commands", "switches, tilt, current", "STBY stop line"])
    s.arrow([(585, 160), (585, 300)], "usb", both=True)
    s.lines(597, 222, ["USB serial", "commands down,", "sensor data up"], "ts tc-usb")
    block(s, 255, 300, 180, 110, "Into the Pico", cls="boxt", sub_rows=[
        "6 wheel encoders (A/B)", "4 limit switches", "2 nose bump switches", "battery V, L16 position"])
    s.arrow([(435, 355), (470, 355)], "sig")
    # I2C devices
    for i, (t, sub) in enumerate([("BNO085 IMU", "0x4A"), ("INA226 current", "0x45"),
                                  ("PCA9685 #2", "0x41"), ("PCA9685 #1", "0x40")]):
        y = 290 + i * 40
        s.rect(760, y, 220, 34, "box")
        s.text(770, y + 22, t, "tb")
        s.text(970, y + 22, sub, "ts tc-i2c tb", "end")
        s.wire([(730, y + 17), (760, y + 17)], "i2c")
        s.dot(730, y + 17, "i2c")
    s.wire([(700, 355), (730, 355)], "i2c")
    s.wire([(730, 307), (730, 427)], "i2c")
    s.text(705, 348, "I2C", "ts tc-i2c tb")
    # Pi peripherals
    s.rect(760, 30, 220, 30, "box"); s.text(770, 50, "Pi camera · CSI · turret", "tb")
    s.wire([(700, 45), (760, 45)], "sig")
    for i, t in enumerate(["Stereo camera · USB", "RPLIDAR C1 · USB", "LoRa radio #1 · USB"]):
        y = 68 + i * 38
        s.rect(760, y, 220, 30, "box"); s.text(770, y + 20, t, "tb")
        s.wire([(730, y + 15), (760, y + 15)], "usb")
        s.dot(730, y + 15, "usb")
    s.wire([(700, 120), (730, 120)], "usb")
    s.wire([(730, 83), (730, 159)], "usb")
    block(s, 760, 196, 220, 64, "Habitat station", sub_rows=["laptop: live view + override", "LoRa radio #2"])
    s.wire([(870, 174), (870, 196)], "rf")
    s.text(878, 190, "LoRa", "ts tc-usb")
    s.wire([(700, 150), (715, 150), (715, 228), (760, 228)], "rf")
    s.text(719, 220, "Wi-Fi", "ts tc-usb")
    # actuators
    block(s, 470, 520, 230, 56, "4 × TB6612 drivers", "12 V motor supply")
    s.wire([(520, 410), (520, 520)], "sig")
    s.text(526, 470, "STBY", "ts tc-sig tb")
    s.wire([(870, 444), (870, 470), (630, 470)], "sig")
    s.arrow([(630, 470), (630, 520)], "sig")
    s.text(640, 492, "speed + direction", "ts tc-sig")
    s.rect(760, 490, 220, 34, "box"); s.text(770, 512, "6 wheel motors + encoders", "tb")
    s.rect(760, 534, 220, 34, "box"); s.text(770, 556, "Actuonix L16 · saddle lift", "tb")
    s.wire([(700, 535), (730, 535), (730, 507)], "mot")
    s.arrow([(730, 507), (760, 507)], "mot")
    s.wire([(730, 535), (730, 551)], "mot")
    s.arrow([(730, 551), (760, 551)], "mot")
    block(s, 760, 596, 220, 52, "8 servos", "arm, claw, clamps")
    s.wire([(980, 427), (992, 427), (992, 622)], "sig")
    s.arrow([(992, 622), (980, 622)], "sig")
    s.legend(20, 372, ELEC_KEY, "Line key")
    return s


# ---------------------------------------------------------------- S2
def s2():
    s = Svg(1000, 700, "s2", "Power distribution schematic")
    # solar panel and charger
    s.rect(30, 62, 80, 56, "f-paper", 2)
    for i in (1, 2):
        s.line(30 + i * 80 / 3, 62, 30 + i * 80 / 3, 118, "w w-thin")
    s.line(30, 90, 110, 90, "w w-thin")
    s.rect(30, 62, 80, 56, "w w-ink", 2)
    s.text(70, 50, "PV1 · solar panel 10 W", "ts tb", "middle")
    block(s, 170, 52, 150, 98, "U6 · CN3722", "MPPT charger")
    s.text(170 + 75, 168, "charge voltage set to 12.6 V (3S)", "ts", "middle")
    pins(s, 170, 110, ["VIN+", "VIN−"], "left", 25)
    pins(s, 320, 110, ["BAT+", "BAT−"], "right", 25)
    s.wire([(110, 80), (140, 80), (140, 110), (170, 110)], "pwr")
    s.wire([(110, 105), (128, 105), (128, 135), (170, 135)], "gnd")
    s.wire([(320, 135), (340, 135)], "gnd")
    s.gnd(340, 135, 6)
    s.wire([(320, 110), (560, 110), (560, 255)], "pwr")
    s.dot(560, 255, "pwr")
    # battery and BMS
    yb = s.cells(75, 285, 3)
    s.wire([(75, 285), (75, 275), (150, 275)], "pwr")
    s.wire([(75, yb), (75, 325), (150, 325)], "gnd")
    s.text(70, 352, "BT1 · 3S LiPo", "ts tb", "middle")
    s.lines(70, 367, ["11.1 V nom, 12.6 V full", "24.4 Wh"], "ts", "middle", 15)
    block(s, 150, 235, 120, 110, "3S BMS")
    pins(s, 150, 275, ["B+", "", "B−"], "left", 25)
    pins(s, 270, 275, ["P+", "", "P−"], "right", 25)
    s.wire([(270, 325), (290, 325)], "gnd")
    s.gnd(290, 325, 8)
    s.text(300, 362, "star ground at BMS P−", "ts")
    # main path
    s.wire([(270, 275), (279, 275), (279, 255), (288, 255)], "pwr")
    s.rect(288, 248, 12, 14, "box", 1); s.rect(302, 248, 12, 14, "box", 1)
    s.text(301, 238, "J1 XT60", "ts", "middle")
    s.wire([(314, 255), (335, 255)], "pwr")
    s.fuse(335, 255, 56, "F1 15 A")
    s.tag(292, 304, "fuse + 14 AWG: proposed")
    s.wire([(391, 255), (420, 255)], "pwr")
    s.resistor(420, 255, 70, vertical=False, net="pwr")
    s.text(455, 278, "Rs 5 mΩ shunt", "ts", "middle")
    s.wire([(490, 255), (560, 255)], "pwr")
    s.dot(430, 255, "pwr"); s.dot(480, 255, "pwr")
    block(s, 380, 150, 130, 62, "U5 · INA226", "0x45")
    s.wire([(430, 255), (430, 212)], "sig"); s.wire([(480, 255), (480, 212)], "sig")
    s.text(430, 206, "IN+", "ts", "middle"); s.text(480, 206, "IN−", "ts", "middle")
    s.wire([(400, 150), (400, 132)], "3v"); s.netlabel(400, 132, "+3V3", "right", "3v")
    s.wire([(455, 150), (455, 132)], "i2c"); s.netlabel(455, 132, "I2C → S3", "right", "i2c")
    s.wire([(510, 181), (528, 181)], "gnd"); s.gnd(528, 181, 4)
    # kill switch to bus
    s.switch(580, 255, 70, "SW1 kill switch", "pwr", lab_dy=-14)
    s.wire([(560, 255), (580, 255)], "pwr")
    s.wire([(650, 255), (680, 255), (680, 430)], "pwr")
    s.wire([(60, 430), (960, 430)], "pwr")
    s.dot(680, 430, "pwr")
    s.text(700, 422, "VBAT_SW bus · 9.0–12.6 V", "ts tc-pwr tb")
    # load 1: battery divider
    s.dot(90, 430, "pwr")
    s.resistor(90, 430, 60, label="R1 100 kΩ", lab_side="left")
    s.resistor(90, 490, 60, label="R2 27 kΩ", lab_side="left")
    s.gnd(90, 550, 6)
    s.dot(90, 490, "sig")
    s.wire([(90, 490), (180, 490)], "sig")
    s.dot(140, 490, "sig")
    s.cap(140, 490, None, "sig", polar=False)
    s.text(140, 545, "C3 100 nF", "ts", "middle")
    s.netlabel(180, 490, "VBAT_SENSE → GP26", "right", "sig")
    s.text(186, 520, "12.6 V → 2.68 V at the pin", "ts")
    # load 2: drivers
    s.dot(360, 430, "pwr")
    s.cap(360, 430, "C1 470 µF", "pwr")
    s.dot(440, 430, "pwr")
    s.wire([(440, 430), (440, 500)], "pwr")
    s.netlabel(440, 500, "VM → S4", "right", "pwr")
    # load 3: 6 V buck
    s.dot(600, 430, "pwr")
    s.wire([(600, 430), (600, 470)], "pwr")
    block(s, 560, 470, 130, 60, "U7 · 6 V buck", "20 A")
    s.wire([(625, 530), (625, 540)], "gnd"); s.gnd(625, 540, 4)
    s.wire([(690, 500), (750, 500), (750, 600)], "6v")
    s.dot(712, 500, "6v")
    s.cap(712, 500, None, "6v")
    s.lines(712, 548, ["C2", "1000 µF"], "ts", "middle", 14)
    s.netlabel(750, 600, "+6V_SERVO → S5", "left", "6v")
    # load 4: 5 V buck
    s.dot(830, 430, "pwr")
    s.wire([(830, 430), (830, 470)], "pwr")
    block(s, 790, 470, 130, 60, "U8 · 5 V buck", "5 A", cls="boxa")
    s.wire([(850, 530), (850, 540)], "gnd"); s.gnd(850, 540, 4)
    s.wire([(920, 500), (960, 500), (960, 600)], "5v")
    s.netlabel(960, 600, "+5V_PI → S6", "left", "5v")
    # 3.3 V chain
    s.rect(40, 612, 130, 44, "box"); s.text(50, 632, "Pi 5 USB port", "tb"); s.text(50, 648, "5 V, S6", "ts")
    s.arrow([(170, 634), (205, 634)], "5v")
    s.rect(205, 612, 150, 44, "box"); s.text(215, 632, "Pico 2 VBUS", "tb"); s.text(215, 648, "pin 40, on-board 3.3 V", "ts")
    s.arrow([(355, 634), (390, 634)], "3v")
    s.rect(390, 604, 250, 60, "boxt")
    s.text(400, 624, "+3V3 logic · Pico pin 36", "tb tc-3v")
    s.text(400, 640, "PCA9685 ×2, DRV1–4 VCC, BNO085,", "ts")
    s.text(400, 655, "INA226, 6 encoders, L16 pot · ≈100 mA", "ts")
    # power budget chart
    s.text(610, 50, "Power budget (Nov 16 estimates)", "tb")
    rows = [("Parked, Pi on", 12, "12 W · 1.5 h", "f-bar"), ("Driving", 32, "32 W · 35 min", "f-bar"),
            ("Driving + lifting", 45, "45 W · 25 min", "f-bar"), ("Solar charging", 5, "+5 W · 4 h to full", "f-ok")]
    for i, (lab, w, val, cls) in enumerate(rows):
        y = 70 + i * 30
        s.text(610, y + 14, lab, "ts")
        s.rect(735, y + 2, w * 3.3, 16, cls, 2)
        s.text(741 + w * 3.3, y + 14, val, "ts tb")
    s.text(610, 196, "80 % of 24.4 Wh counted as usable", "ts")
    return s


# ---------------------------------------------------------------- S3
PICO_L = ["GP0", "GP1", "GND", "GP2", "GP3", "GP4", "GP5", "GND", "GP6", "GP7",
          "GP8", "GP9", "GND", "GP10", "GP11", "GP12", "GP13", "GND", "GP14", "GP15"]
PICO_R = ["VBUS", "VSYS", "GND", "3V3_EN", "3V3 OUT", "ADC_VREF", "GP28", "AGND", "GP27", "GP26",
          "RUN", "GP22", "GND", "GP21", "GP20", "GP19", "GP18", "GND", "GP17", "GP16"]


def s3():
    s = Svg(1000, 720, "s3", "Pico 2 controller pin map")
    top, pitch = 100, 28
    s.text(500, 24, "U1 · Raspberry Pi Pico 2 (RP2350)", "th", "middle")
    s.text(500, 44, "USB: serial link + 5 V from the Pi 5 (S6)", "ts tc-usb", "middle")
    s.rect(475, 56, 50, 20, "f-metal", 2)
    s.rect(420, 70, 160, 590, "box", 6)
    s.add('<rect x="420" y="70" width="160" height="590" rx="6" fill="none" stroke="#14181f" stroke-width="2.2"/>')
    for i in range(20):
        y = top + i * pitch
        s.rect(410, y - 5, 10, 10, "f-metal", 1)
        s.rect(580, y - 5, 10, 10, "f-metal", 1)
        s.text(428, y + 4, str(i + 1), "ts")
        s.text(448, y + 4, PICO_L[i], "ts tb")
        s.text(572, y + 4, str(40 - i), "ts", "end")
        s.text(548, y + 4, PICO_R[i], "ts tb", "end")
        if PICO_L[i] == "GND":
            s.wire([(410, y), (396, y)], "gnd")
        if PICO_R[i] in ("GND",):
            s.wire([(590, y), (604, y)], "gnd")
    # encoders
    s.rect(30, 86, 200, 420, "boxt")
    s.text(40, 108, "Wheel encoders", "tb")
    s.lines(40, 126, ["2 Hall pins per motor", "power 3.3 V, not 5 V", "counted by PIO", "(6 of 12 state machines)"], "ts", dy=15)
    enc_pins = [i for i, n in enumerate(PICO_L[:15]) if n != "GND"]
    for k, i in enumerate(enc_pins):
        y = top + i * pitch
        s.wire([(410, y), (230, y)], "sig")
        s.text(330, y - 5, f"M{k // 2 + 1} {'AB'[k % 2]}", "ts tc-sig", "middle")
    for m in range(6):
        ya, yb = top + enc_pins[2 * m] * pitch, top + enc_pins[2 * m + 1] * pitch
        s.rect(196, ya - 9, 34, yb - ya + 18, "box", 2)
        s.text(213, (ya + yb) / 2 + 4, f"M{m + 1}", "ts tb", "middle")
    # limit switches
    labels = {15: "claw closed", 16: "clamp 1 closed", 18: "clamp 2 closed", 19: "module seated"}
    s.wire([(250, top + 15 * pitch), (250, top + 19 * pitch + 6)], "gnd")
    s.gnd(250, top + 19 * pitch + 6, 4)
    for i, lab in labels.items():
        y = top + i * pitch
        s.wire([(250, y), (270, y)], "gnd")
        s.switch(270, y, 60, None, "sig")
        s.wire([(330, y), (410, y)], "sig")
        s.text(240, y + 4, lab, "ts", "end")
        s.dot(250, y, "gnd") if i != 19 else None
    s.lines(30, 684, ["Switches close to GND with the Pico's internal pull-ups on:",
                      "a closed switch reads 0. This avoids the RP2350-E9 pull-down erratum."], "ts", dy=15)
    # right side
    R = lambda i: top + i * pitch
    s.wire([(590, R(0)), (640, R(0))], "5v"); s.netlabel(640, R(0), "USB 5 V ← Pi 5", "right", "5v")
    s.wire([(590, R(4)), (780, R(4))], "3v"); s.netlabel(780, R(4), "+3V3 → S2", "right", "3v")
    s.text(600, R(4) - 6, "3.3 V out · ≈100 mA of 300 mA", "ts tc-3v")
    s.text(600, R(6) + 4, "spare", "ts")
    s.wire([(590, R(7)), (690, R(7))], "gnd")
    s.dot(690, R(4), "3v")
    s.resistor(690, R(4), R(7) - R(4), net="sig")
    s.wire([(740, (R(4) + R(7)) / 2), (740, R(8)), (590, R(8))], "sig")
    s.arrow([(740, (R(4) + R(7)) / 2), (699, (R(4) + R(7)) / 2)], "sig")
    s.text(750, (R(4) + R(7)) / 2 + 4, "L16 position pot", "ts")
    s.text(600, R(8) - 6, "ADC1 ← L16 wiper", "ts tc-sig")
    s.wire([(590, R(9)), (660, R(9))], "sig"); s.netlabel(660, R(9), "VBAT_SENSE ← S2", "right", "sig")
    s.text(600, R(9) - 6, "ADC0", "ts tc-sig")
    s.text(600, R(11) + 4, "spare", "ts")
    s.text(600, R(13) + 4, "spare (UART1 RX)", "ts")
    s.wire([(590, R(14)), (650, R(14))], "sig"); s.netlabel(650, R(14), "STBY → S4", "right", "sig")
    for i, lab in ((15, "nose bump R"), (16, "nose bump L")):
        y = R(i)
        s.wire([(590, y), (680, y)], "sig")
        s.switch(680, y, 60, None, "sig")
        s.wire([(740, y), (760, y)], "gnd")
        s.text(598, y - 6, lab, "ts")
    s.wire([(760, R(15)), (760, R(16) + 4)], "gnd"); s.gnd(760, R(16) + 4, 4)
    s.dot(760, R(15), "gnd")
    # I2C bus
    s.wire([(590, R(18)), (805, R(18))], "i2c")
    s.wire([(590, R(19)), (815, R(19))], "i2c")
    s.text(600, R(18) - 6, "I2C0 SCL · 400 kHz", "ts tc-i2c")
    s.text(600, R(19) - 6, "I2C0 SDA", "ts tc-i2c")
    devs = [("PCA9685 #1", "0x40 · servos, S5"), ("PCA9685 #2", "0x41 · A0 bridged, S4"),
            ("BNO085 IMU", "0x4A · tilt"), ("INA226", "0x45 · A0, A1 to VS, S2")]
    ys = [440, 505, 570, 635]
    for (t, sub), y in zip(devs, ys):
        s.rect(840, y, 150, 52, "box")
        s.text(850, y + 20, t, "tb")
        s.text(850, y + 37, sub, "ts")
        s.wire([(805, y + 18), (840, y + 18)], "i2c"); s.dot(805, y + 18, "i2c")
        s.wire([(815, y + 34), (840, y + 34)], "i2c"); s.dot(815, y + 34, "i2c")
    s.wire([(805, ys[0] + 18), (805, R(18))], "i2c")
    s.wire([(805, R(18)), (805, ys[-1] + 18)], "i2c")
    s.dot(805, R(18), "i2c")
    s.wire([(815, ys[0] + 34), (815, ys[-1] + 34)], "i2c")
    s.dot(815, R(19), "i2c")
    s.text(990, 706, "pull-ups on the breakout boards", "ts", "end")
    return s


# ---------------------------------------------------------------- S4
DRV = [("DRV1", "M1", "M2"), ("DRV2", "M3", "M4"), ("DRV3", "M5", "M6"), ("DRV4", "L16", None)]
WHEEL_NAME = {"M1": "left front", "M2": "left middle", "M3": "left rear",
              "M4": "right front", "M5": "right middle", "M6": "right rear"}
ENC = {"M1": "GP0/1", "M2": "GP2/3", "M3": "GP4/5", "M4": "GP6/7", "M5": "GP8/9", "M6": "GP10/11"}


def s4():
    s = Svg(1000, 710, "s4", "Motor drive schematic")
    # PCA9685 #2
    block(s, 30, 30, 170, 400, "U3 · PCA9685 #2", sub_rows=["0x41 · ≈1 kHz", "I2C + 3.3 V from S3"])
    ch2 = ["M1_PWM", "M2_PWM", "M3_PWM", "M4_PWM", "M5_PWM", "M6_PWM", "L16_PWM", "M5_IN1",
           "M5_IN2", "M6_IN1", "M6_IN2", "L16_IN1", "L16_IN2", None, None, None]
    for i, n in enumerate(ch2):
        y = 96 + i * 20
        s.text(194, y + 4, f"CH{i}", "ts", "end")
        s.rect(200, y - 3, 6, 6, "f-ink", 0)
        if n:
            s.wire([(200, y), (222, y)], "sig")
            s.netlabel(222, y, n, "right", "sig")
        else:
            s.text(214, y + 4, "spare", "ts")
    s.tag(40, 418, "PWM frequency: proposed")
    # PCA9685 #1
    block(s, 30, 460, 170, 240, "U2 · PCA9685 #1", sub_rows=["0x40 · 50 Hz", "CH0–7 servos (S5)", "CH8–15 fully on/off"])
    ch1 = ["M1_IN1", "M1_IN2", "M2_IN1", "M2_IN2", "M3_IN1", "M3_IN2", "M4_IN1", "M4_IN2"]
    for i, n in enumerate(ch1):
        y = 545 + i * 20
        s.text(194, y + 4, f"CH{i + 8}", "ts", "end")
        s.rect(200, y - 3, 6, 6, "f-ink", 0)
        s.wire([(200, y), (222, y)], "sig")
        s.netlabel(222, y, n, "right", "sig")
    # drivers
    for k, (name, a, b) in enumerate(DRV):
        y0 = 20 + k * 170
        s.rect(420, y0, 140, 160, "box")
        s.text(430, y0 + 19, f"{name} · TB6612", "tb")
        left = ["AIN1", "AIN2", "PWMA", "BIN1", "BIN2", "PWMB", "STBY"]
        nets = [f"{a}_IN1", f"{a}_IN2", f"{a}_PWM"] + ([f"{b}_IN1", f"{b}_IN2", f"{b}_PWM"] if b else [None] * 3) + ["STBY"]
        for j, (p, n) in enumerate(zip(left, nets)):
            y = y0 + 40 + j * 16
            s.text(426, y + 4, p, "ts")
            if n:
                s.wire([(420, y), (402, y)], "sig")
                s.netlabel(402, y, n, "left", "sig")
        right = [("AO1", 40), ("AO2", 56), ("BO1", 82), ("BO2", 98), ("VM", 118), ("VCC", 134), ("GND", 150)]
        for p, dy in right:
            s.text(554, y0 + dy + 4, p, "ts", "end")
        s.wire([(560, y0 + 118), (590, y0 + 118)], "pwr"); s.netlabel(590, y0 + 118, "VBAT_SW", "right", "pwr")
        s.wire([(560, y0 + 134), (590, y0 + 134)], "3v"); s.netlabel(590, y0 + 134, "+3V3", "right", "3v")
        s.wire([(560, y0 + 150), (574, y0 + 150)], "gnd"); s.gnd(574, y0 + 150, 3)
        # outputs
        for motor, (d1, d2) in ((a, (40, 56)), (b, (82, 98))):
            cy = y0 + (d1 + d2) / 2
            if motor is None:
                s.text(568, cy + 4, "spare", "ts")
                continue
            if motor == "L16":
                s.wire([(560, y0 + d1), (620, y0 + d1)], "mot")
                s.wire([(560, y0 + d2), (620, y0 + d2)], "mot")
                s.rect(620, cy - 16, 110, 32, "f-body", 3)
                s.rect(730, cy - 4, 30, 8, "f-metal", 2)
                s.text(675, cy + 5, "L16 · 12 V", "tb", "middle")
                s.text(620, cy + 34, "saddle lift · pot → GP27 (S3)", "ts")
                continue
            s.wire([(560, y0 + d1), (635, y0 + d1)], "mot")
            s.wire([(560, y0 + d2), (635, y0 + d2)], "mot")
            s.motor(650, cy, "M", 15)
            s.text(673, cy - 2, f"{motor} · {WHEEL_NAME[motor]}", "tb")
            s.text(673, cy + 14, f"enc → {ENC[motor]}", "ts")
    # wheel map
    s.text(820, 30, "Wheel numbers (top view)", "ts tb")
    s.rect(856, 60, 100, 170, "f-body", 8)
    for i, (l, r) in enumerate((("M1", "M4"), ("M2", "M5"), ("M3", "M6"))):
        y = 72 + i * 62
        s.rect(840, y, 14, 32, "f-wheel", 3)
        s.rect(958, y, 14, 32, "f-wheel", 3)
        s.text(862, y + 21, l, "ts tb")
        s.text(950, y + 21, r, "ts tb", "end")
    s.arrowhead(906, 46, -90, "ink", 9)
    s.line(906, 58, 906, 46, "w w-ink")
    s.text(914, 52, "front", "ts")
    # STBY pull-down
    s.text(820, 278, "STBY net (GP20 → DRV1–4)", "ts tb")
    s.wire([(830, 300), (980, 300)], "sig")
    s.dot(900, 300, "sig")
    s.resistor(900, 300, 56, label="10 kΩ")
    s.gnd(900, 356, 4)
    s.tag(830, 392, "pull-down: proposed")
    s.lines(820, 414, ["holds every driver off while", "the Pico boots or resets"], "ts", dy=15)
    # truth table
    tx = [825, 860, 897, 940]
    s.text(820, 476, "TB6612, per channel", "ts tb")
    for x, h in zip(tx, ["IN1", "IN2", "PWM", "Out"]):
        s.text(x, 498, h, "ts tb")
    s.line(820, 504, 992, 504, "w w-thin")
    rows = [("H", "L", "PWM", "forward"), ("L", "H", "PWM", "reverse"), ("H", "H", "any", "brake"),
            ("L", "L", "H", "coast"), ("STBY", "low", "", "all off")]
    for r, row in enumerate(rows):
        for x, v in zip(tx, row):
            s.text(x, 522 + r * 19, v, "ts")
    s.lines(820, 630, ["PWM low between pulses", "= brief brake (datasheet)"], "ts", dy=15)
    return s


# ---------------------------------------------------------------- S5
SERVOS = [("S0", "turret (base)", "on lazy Susan bearing"), ("S1", "shoulder", ""), ("S2", "elbow", ""),
          ("S3", "wrist", ""), ("S4", "claw", "closed switch → GP12"), ("S5", "clamp 1", "closed switch → GP13"),
          ("S6", "clamp 2", "closed switch → GP14"), ("S7", "trim slide", "MG996R, see S10")]


def s5():
    s = Svg(1000, 690, "s5", "Servo schematic")
    block(s, 40, 40, 200, 470, "U2 · PCA9685 #1", sub_rows=["0x40 · 50 Hz", "SDA, SCL ← S3", "VCC ← +3V3", "OE → GND (on)"])
    s.text(50, 490, "CH8–15 → S4", "ts tc-sig tb")
    yc = [110 + i * 52 for i in range(8)]
    for i, y in enumerate(yc):
        ys = y - 10
        s.text(234, ys + 4, f"CH{i}", "ts", "end")
        s.rect(240, ys - 3, 6, 6, "f-ink", 0)
        s.wire([(240, ys), (530, ys)], "sig")
        s.wire([(480, y), (530, y)], "6v"); s.dot(480, y, "6v")
        s.wire([(495, y + 10), (530, y + 10)], "gnd"); s.dot(495, y + 10, "gnd")
        s.rect(530, y - 20, 70, 40, "f-body", 4)
        s.circle(588, y, 7, "f-metal")
        bar(s, [(588, y), (588, y - 17)], 4)
        s.text(552, y + 4, SERVOS[i][0], "tb", "middle")
        s.text(615, y + (-2 if SERVOS[i][2] else 4), f"{SERVOS[i][0]} · {SERVOS[i][1]}", "tb")
        if SERVOS[i][2]:
            s.text(615, y + 14, SERVOS[i][2], "ts")
    s.text(470, 74, "+6 V", "ts tc-6v tb", "end")
    s.text(500, 74, "GND", "ts tb")
    s.wire([(480, yc[0]), (480, 620), (470, 620)], "6v")
    s.wire([(495, yc[0] + 10), (495, 652), (470, 652)], "gnd")
    s.gnd(495, 652, 6)
    s.wire([(480, 560), (440, 560)], "6v"); s.dot(480, 560, "6v")
    s.cap(440, 560, None, "6v")
    s.text(434, 572, "C2 1000 µF", "ts", "end")
    block(s, 290, 598, 180, 70, "U7 · 6 V buck", sub_rows=["20 A · 14 AWG out"])
    s.wire([(290, 633), (270, 633)], "pwr")
    s.netlabel(270, 633, "VBAT_SW", "left", "pwr")
    s.tag(540, 544, "servo roles: proposed, match firmware")
    # arm sketch
    s.text(790, 40, "Arm joints (schematic)", "ts tb")
    s.rect(800, 250, 90, 14, "f-ply", 2)
    s.rect(815, 236, 60, 14, "f-metal", 3)
    s.text(895, 248, "lazy Susan", "ts")
    s.text(895, 262, "bearing", "ts")
    joints = [(845, 222), (845, 160), (925, 120), (965, 160)]
    bar(s, [(845, 236), (845, 222)], 8)
    bar(s, [joints[0], joints[1], joints[2], joints[3]], 7, "#c9d0d9")
    bar(s, [joints[0], joints[1], joints[2], joints[3]], 1.4)
    for (x, y), lab in zip(joints, ["S0", "S1", "S2", "S3"]):
        s.circle(x, y, 8, "box")
    s.text(830, 226, "S0", "ts tb", "end")
    s.text(830, 164, "S1", "ts tb", "end")
    s.text(925, 104, "S2", "ts tb", "middle")
    s.text(980, 152, "S3", "ts tb")
    bar(s, [(965, 168), (958, 196)], 3, "#e8710a")
    bar(s, [(965, 168), (976, 194)], 3, "#e8710a")
    s.text(978, 210, "S4", "ts tb")
    s.text(790, 300, "camera rides on the turret", "ts")
    # saddle and clamps
    s.text(790, 340, "Saddle clamps (front view)", "ts tb")
    front_view(s, 885, 560, 7.5, "lifted", clamps=True)
    s.leader(925, 452, 960, 420, "S6", cls="ts tb")
    s.leader(845, 452, 812, 420, "S5", "end", cls="ts tb")
    s.rect(780, 590, 210, 84, "boxt")
    s.text(790, 612, "Worst case: all 8 stalled", "ts tb")
    s.lines(790, 628, ["≈ 16.6 A, under the 20 A", "converter (Nov 16 check)"], "ts", dy=16)
    return s


# ---------------------------------------------------------------- S6
def s6():
    s = Svg(1000, 640, "s6", "Pi 5, cameras and radios")
    s.oy = 100
    # board
    s.rect(330, 120, 300, 240, "f-body", 10)
    s.text(348, 146, "U9 · Raspberry Pi 5", "tb")
    s.text(348, 163, "Raspberry Pi OS 64-bit, SSH", "ts")
    for i in range(20):
        for j in range(2):
            s.circle(400 + i * 10, 182 + j * 9, 2.2, "f-ink")
    s.text(400, 210, "GPIO header (unused)", "ts")
    ports = [("USB 2", 216), ("USB 2", 256), ("USB 3", 296), ("USB 3", 336)]
    s.rect(606, 128, 36, 30, "f-metal", 2); s.text(600, 148, "Eth", "ts", "end")
    for (lab, y) in ports:
        s.rect(606, y - 13, 40, 26, "f-metal" if lab == "USB 2" else "f-bar", 2)
        s.text(600, y + 4, lab, "ts", "end")
    s.rect(355, 352, 30, 14, "f-metal", 3); s.text(350, 382, "USB-C", "ts", "end")
    s.rect(470, 340, 34, 10, "f-ink", 1); s.text(487, 334, "CAM 0", "ts", "middle")
    s.rect(520, 340, 34, 10, "f-ink", 1); s.text(537, 334, "CAM 1", "ts", "middle")
    # peripherals
    per = [("Pico 2 (S3)", "serial link, powers the Pico"),
           ("RPLIDAR C1 + USB adapter", "UART 460800 baud · 5 V, 230 mA"),
           ("Stereo camera", "hazard check, 14 tests pass"),
           ("LoRa radio #1 (Waveshare)", "PORT READY, backup override")]
    for (t, sub), (lab, y) in zip(per, ports):
        s.wire([(646, y), (700, y)], "usb")
        s.rect(700, y - 18, 290, 36, "box")
        s.text(710, y - 3, t, "tb")
        s.text(710, y + 12, sub, "ts")
    s.text(700, 396, "USB devices ≈ 0.6 A of the Pi's 1.6 A", "ts")
    # camera
    s.wire([(487, 350), (487, 420), (300, 420)], "sig")
    s.rect(60, 400, 240, 40, "box")
    s.text(70, 418, "Pi camera (CSI)", "tb")
    s.text(70, 433, "on the turret, sees the claw", "ts")
    # power
    s.wire([(370, 366), (370, 470)], "5v")
    s.netlabel(370, 470, "+5V_PI ← S2", "left", "5v")
    s.lines(60, 505, ["5 V at 5 A. If fed through the GPIO 5 V pins,", "set usb_max_current_enable=1 in config.txt",
                      "or the USB ports stay limited to 0.6 A."], "ts", dy=16)
    # link protocol
    s.rect(30, 120, 270, 236, "boxt")
    s.text(42, 142, "Pi ↔ Pico messages", "tb")
    s.tag(180, 142, "proposed")
    for y, head, rows in ((166, "Pi → Pico, 20 times a second:", ["wheel speeds, servo angles,", "L16 target, heartbeat"]),
                          (234, "Pico → Pi, 20 times a second:", ["encoder counts, switches,", "tilt, current, battery volts"]),
                          (302, "No heartbeat for 0.5 s:", ["Pico pulls STBY low, all stop"])):
        s.text(42, y, head, "ts tb")
        s.lines(42, y + 17, rows, "ts", dy=17)
    # habitat station
    s.rect(680, 440, 310, 190, "zone", 6)
    s.text(692, 462, "Habitat station (airlock side)", "tb")
    s.rect(700, 478, 140, 86, "f-ink", 4)
    s.rect(706, 484, 128, 74, "f-paper", 2)
    s.rect(712, 490, 70, 44, "f-barq", 1)
    s.text(747, 516, "camera", "ts", "middle")
    for i in range(4):
        s.rect(788, 492 + i * 11, 40, 5, "f-dim", 1)
    s.rect(714, 540, 50, 12, "f-gap", 2); s.text(739, 550, "STOP", "ts tw tb", "middle")
    s.poly([(690, 564), (850, 564), (862, 576), (678, 576)], "f-metal", closed=True)
    s.rect(880, 500, 96, 40, "box"); s.text(890, 518, "LoRa #2", "tb"); s.text(890, 533, "USB", "ts")
    s.wire([(850, 520), (880, 520)], "usb")
    s.lines(692, 596, ["browser: camera, live data, override", "sends PORT READY; hatch after SEATED"], "ts", dy=16)
    s.wire([(928, 354), (928, 500)], "rf")
    s.text(936, 436, "LoRa", "ts tc-usb tb")
    s.wire([(560, 366), (560, 460), (680, 460)], "rf")
    s.text(566, 452, "Wi-Fi hotspot", "ts tc-usb tb")
    return s
