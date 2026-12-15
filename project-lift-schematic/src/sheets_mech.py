"""Cover route map and sheets S7-S13 of the Project L.I.F.T. drawing set.

Function names keep the Rev A numbers (s10 docking, s11 software, s12 tally);
build.py maps them to the Rev B sheet numbers."""
import math
from kit import Svg, block, tw, f
from parts import (rover_side, rover_top, module_top, module_alone, front_view, bar, cg_mark,
                   HALF_W, LEG_GAP, MOD_R)


def ellipse(s, cx, cy, rx, ry, cls):
    s.add(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" class="{cls}"/>')


# ---------------------------------------------------------------- cover
def s0():
    s = Svg(1000, 470, "s0", "Mission route from landing pad to habitat")
    s.oy = 95
    yg = 380
    rise = 60 * math.tan(math.radians(10))
    prof = [(0, yg), (590, yg), (650, yg - rise), (770, yg - rise), (830, yg), (1000, yg)]
    s.poly(prof + [(1000, 470), (0, 470)], "f-ground", closed=True)
    s.poly(prof, "w w-ink")
    for x, rx, ry in ((548, 9, 6), (562, 6, 4), (575, 11, 8), (592, 7, 5)):
        ellipse(s, x, yg - ry * 0.55, rx, ry, "f-rock")
    # landing pad and lander
    s.rect(20, yg - 6, 180, 9, "f-paper", 1)
    s.rect(20, yg - 6, 180, 9, "w w-ink", 1)
    lx = 110
    for g in (-1, 1):
        bar(s, [(lx + g * 26, 300), (lx + g * 56, yg - 7)], 3)
        s.rect(lx + g * 56 - 9, yg - 9, 18, 4, "f-metal", 1)
    s.rect(lx - 36, 250, 72, 52, "f-metal", 4)
    s.path(f"M{lx-30},250 Q{lx},222 {lx+30},250 Z", "f-metal")
    s.poly([(lx - 12, 302), (lx + 12, 302), (lx + 19, 322), (lx - 19, 322)], "f-metal", closed=True)
    s.text(lx, 214, "Lander", "ts tb", "middle")
    # rover start, cargo, hero, habitat
    rover_side(s, 225, yg, 5)
    module_alone(s, 415, yg, 5)
    rover_side(s, 660, yg - rise, 5, state="lifted")
    hx = 862
    s.rect(hx, 250, 128, 130, "f-body", 3)
    s.poly([(hx - 6, 250), (hx + 64, 214), (hx + 134, 250)], "f-metal", closed=True)
    s.rect(hx - 8, 292, 8, 44, "f-metal", 1)
    s.rect(hx - 2, 304, 4, 20, "f-ink", 0)
    s.line(950, 214, 950, 186, "w w-ink")
    s.circle(950, 184, 3, "f-ink")
    for r in (10, 18):
        s.path(f"M{950-r},{184-r*0.4} A{r},{r} 0 0 1 {950+r},{184-r*0.4}", "w w-rf")
    s.text(964, 190, "LoRa", "ts tc-usb tb")
    for i in range(3):
        s.rect(hx + 20 + i * 36, 274, 22, 16, "f-paper", 2)
    # labels on the ground
    for x, t in ((110, "Landing pad"), (275, "Rover starts"), (455, "Cargo module (1:12)"),
                 (645, "Rocks and 10° slope"), (926, "Habitat supply building")):
        s.text(x, yg + 22, t, "ts tb", "middle")
    # route and mission markers
    ry = 236
    s.wire([(250, ry), (850, ry)], "route")
    s.arrowhead(858, ry, 0, "sig", 10)
    stations = [(275, 1, "Leave landing zone", "drive, turn, avoid lander", 0),
                (385, 2, "Find the cargo", "markers + lidar", 1),
                (455, 3, "Pick up, secure", "lift from underneath", 0),
                (645, 4, "Carry it over", "rocks and a 10° slope", 1),
                (840, 5, "Back into the port", "seal, then hatch opens", 0)]
    for x, n, t1, t2, row in stations:
        s.line(x, ry, x, ry + 24, "w w-sig")
        s.circle(x, ry, 11, "f-sig")
        s.text(x, ry + 4.5, str(n), "ts tw tb", "middle")
        ty = 196 if row == 0 else 150
        if row:
            s.line(x, ry - 11, x, ty + 22, "w w-sig")
        s.text(x, ty, t1, "ts tb", "middle")
        s.text(x, ty + 15, t2, "ts", "middle")
    # mission 6 bracket
    s.poly([(225, 420), (225, 428), (860, 428), (860, 420)], "w w-sig")
    s.circle(250, 448, 11, "f-sig")
    s.text(250, 452.5, "6", "ts tw tb", "middle")
    s.text(268, 452, "Whole cycle logged: time, distance, energy and accuracy", "ts tb")
    s.text(990, 462, "not to scale", "ts", "end")
    return s


# ---------------------------------------------------------------- S7
def s7():
    s = Svg(1000, 745, "s7", "Mechanical arrangement")
    sc, x0 = 14, 110
    xt = 130
    X = lambda u: xt + u * sc
    # top view
    yc = 200
    s.text(20, 26, "Top view", "th")
    rover_top(s, xt, yc, sc)
    s.dim(X(0), yc - HALF_W * sc, X(20), yc - HALF_W * sc, "≈ 20 rover length (confirm)", off=-46)
    s.dim(X(-2), yc - MOD_R * sc, X(22), yc - MOD_R * sc, "24.0 module incl. ring", off=-122)
    s.dim(X(0), yc + HALF_W * sc, X(9.5), yc + HALF_W * sc, "9.5 to CG", off=32)
    s.dim(X(20.2), yc - HALF_W * sc, X(20.2), yc + HALF_W * sc, "15.7 over wheels", off=-40)
    fy = (LEG_GAP / 2) * sc
    s.dim(X(21.9), yc - fy, X(21.9), yc + fy, "≥ 17.7 leg gap", off=-62)
    s.leader(X(16.9), yc + 12, X(16.9) + 6, yc + 80, "turret", cls="ts")
    s.leader(X(10), yc - 30, X(10) + 4, yc - 70, "saddle", cls="ts")
    X = lambda u: x0 + u * sc
    # side view
    yg = 676
    s.text(20, 418, "Side view", "th")
    s.line(40, yg, 520, yg, "w w-ink")
    for i in range(24):
        s.line(46 + i * 20, yg, 38 + i * 20, yg + 8, "w w-thin")
    rover_side(s, x0, yg, sc, state="lifted")
    s.leader(X(18) + 10, yg - 50, 470, 640, "Ø 3.9 grouser wheels", cls="ts")
    s.leader(X(21.4), yg - 7, 470, 700, "feet lift ≈ 1.0 off the ground", cls="ts")
    s.leader(X(12.5), yg - 8.8 * sc, 470, 555, "saddle raised by L16", cls="ts")
    s.leader(X(15.0), yg - 7.6 * sc, 470, 590, "stowed arm must clear", cls="ts")
    s.text(474, 606, "the module's belly", "ts")
    s.leader(X(-1.7), yg - 15.5 * sc, 124, 422, "docking ring (rear)", cls="ts")
    s.leader(X(20.4), yg - 5.4 * sc, 470, 520, "lidar", cls="ts")
    # front view
    xc = 800
    s.text(640, 418, "Front view", "th")
    s.line(630, yg, 970, yg, "w w-ink")
    for i in range(17):
        s.line(636 + i * 20, yg, 628 + i * 20, yg + 8, "w w-thin")
    front_view(s, xc, yg, sc, "lifted", clamps=True)
    s.dim(xc - HALF_W * sc, yg, xc + HALF_W * sc, yg, "15.7 over wheels", off=24)
    s.dim(xc - fy, yg, xc + fy, yg, "≥ 17.7 between legs", off=52)
    s.leader(xc + HALF_W * sc + 7, yg - 30, 930, 612, "≈ 1.0", cls="ts")
    s.text(934, 632, "each side", "ts halo")
    s.leader(xc + 3.7 * sc, yg - 12.9 * sc, 930, 470, "clamps", cls="ts")
    s.text(934, 488, "S5, S6", "ts")
    s.leader(xc + 2.9 * sc, yg - 8.0 * sc, 930, 540, "saddle", cls="ts")
    s.text(934, 556, "on L16", "ts")
    # table of confirmed dimensions
    s.rect(560, 30, 430, 345, "boxt")
    s.text(575, 54, "Dimensions from the Nov 16 check (inches)", "tb")
    rows = [("Width over wheels", "15.7 (399 mm)"), ("Rover length", "≈ 20, confirm in CAD"),
            ("Wheels", "Ø 3.9 (99 mm), grousers"), ("Rover mass, CG", "3.74 kg, 9.5 from rear"),
            ("Module length", "24.0 incl. docking ring"), ("Gap between legs", "≥ 17.7"),
            ("Clearance per side", "(17.7 − 15.7) ÷ 2 = 1.0"), ("Saddle lift", "≈ 1 (Actuonix L16)"),
            ("Scale", "1:12 of full size")]
    for i, (a, b) in enumerate(rows):
        y = 84 + i * 29
        s.text(575, y, a, "ts")
        s.text(735, y, b, "ts tb")
        s.line(575, y + 10, 975, y + 10, "w w-thin")
    s.lines(575, 348, ["Heights, module diameter and the turret, mast and", "panel positions are drawn schematically."], "ts", dy=16)
    return s


# ---------------------------------------------------------------- S8
def s8():
    s = Svg(1000, 700, "s8", "Loading by lifting from underneath")
    panels = [("1  Line up", ["Line up on the markers;", "lidar keeps it within ±1 in."]),
              ("2  Drive under", ["Drive between the legs", "until the saddle is centred."]),
              ("3  Lift", ["L16 raises the saddle ≈ 1 in;", "the feet leave the ground."]),
              ("4  Clamp and go", ["Clamps close; GP13 and GP14", "must read closed to drive off."])]
    for i, (t, rows) in enumerate(panels):
        px = 20 + i * 245
        s.rect(px, 20, 230, 215, "zone", 6)
        s.text(px + 12, 256, t, "th")
        s.lines(px + 12, 276, rows, "ts", dy=16)
    sc = 4.6
    # 1: top view, rover approaching the ring end
    module_top(s, 20 + 85, 128, sc)
    rover_top(s, 20 + 8, 128, sc, module=False, cg=False)
    s.arrow([(118, 70), (160, 70)], "sig")
    for a in (-18, 0, 18):
        r = math.radians(a)
        s.line(28 + 19.7 * sc, 128, 28 + 19.7 * sc + 40 * math.cos(r), 128 + 40 * math.sin(r), "w w-rf")
    s.text(130, 222, "±1.0 in", "ts tb tc-sig", "middle")
    # 2 and 3: side views
    yg = 212
    for i, state in ((1, "rest"), (2, "lifted")):
        px = 20 + i * 245
        s.line(px + 10, yg, px + 220, yg, "w w-ink")
        rover_side(s, px + 70, yg, sc, state=state)
    s.arrow([(265 + 182, yg - 26), (265 + 218, yg - 26)], "sig")
    s.arrow([(510 + 115, 205), (510 + 115, 170)], "6v")
    # 4: front view, clamps closed
    front_view(s, 755 + 115, yg, sc + 0.6, "lifted", clamps=True)
    # tip chart
    s.text(20, 340, "Slope at which the rover tips, by way of carrying the module (Nov 16 check)", "th")
    x0, k = 345, 14
    cases = [("Light module on saddle", 36, 1), ("Heavy module on saddle", 27, 1),
             ("Arm, light module beside", 32, 0), ("Arm, heavy module beside", 5.4, 0),
             ("Arm, light module in front, 15.5 in", 3.7, 0),
             ("Arm, light module in front, full reach", None, 0), ("Arm, heavy module in front", None, 0)]
    for v, lab, anchor in ((10, "10° course slope", "end"), (15, "15° drive limit", "start")):
        x = x0 + v * k
        s.line(x, 362, x, 648, "w w-dim")
        s.text(x + (-4 if anchor == "end" else 4), 368, lab, "ts tb tc-dim", anchor)
    for i, (lab, v, saddle) in enumerate(cases):
        y = 384 + i * 37
        s.text(330, y + 16, lab, "ts" + (" tb" if saddle else ""), "end")
        if v is None:
            s.text(x0 + 6, y + 16, "tips over", "ts tb tc-pwr")
            continue
        s.rect(x0, y, v * k, 22, "f-bar" if saddle else "f-barq", 2)
        s.text(x0 + v * k + 6, y + 16, f"{v:g}°", "tb")
    s.line(x0, 648, x0 + 40 * k, 648, "w w-ink")
    for v in range(0, 41, 10):
        s.line(x0 + v * k, 648, x0 + v * k, 654, "w w-ink")
        s.text(x0 + v * k, 670, f"{v}°", "ts", "middle")
    s.rect(20, 678, 14, 12, "f-bar", 2); s.text(40, 689, "module on the saddle (lift from underneath)", "ts")
    s.rect(340, 678, 14, 12, "f-barq", 2); s.text(360, 689, "module held by the arm", "ts")
    s.text(x0 + 40 * k + 10, 652, "slope", "ts")
    return s


# ---------------------------------------------------------------- S9
def s9():
    s = Svg(1000, 700, "s9", "Stability and drive physics")
    # A: tipping diagram
    s.text(20, 26, "A  Static tipping on a side slope", "th")
    P = (330, 270)
    th = 20
    sc = 9
    s.add(f'<g transform="rotate({th} {P[0]} {P[1]})">')
    s.line(P[0] - 270, P[1], P[0] + 40, P[1], "w w-ink")
    for i in range(15):
        s.line(P[0] - 262 + i * 20, P[1], P[0] - 270 + i * 20, P[1] + 8, "w w-thin")
    front_view(s, P[0] - HALF_W * sc, P[1], sc, "lifted", clamps=True)
    gx, gy = P[0] - HALF_W * sc, P[1] - 8.0 * sc
    cg_mark(s, gx, gy, 7)
    s.line(gx, gy, gx, P[1], "w w-dim")
    s.line(gx, P[1] + 22, P[0], P[1] + 22, "w w-dim")
    s.text((gx + P[0]) / 2, P[1] + 38, "d", "tb tc-dim", "middle")
    s.text(gx - 12, (gy + P[1]) / 2 + 30, "h", "tb tc-dim", "end")
    s.add("</g>")
    a = math.radians(th)
    gxs = P[0] + (gx - P[0]) * math.cos(a) - (gy - P[1]) * math.sin(a)
    gys = P[1] + (gx - P[0]) * math.sin(a) + (gy - P[1]) * math.cos(a)
    s.arrow([(gxs, gys + 9), (gxs, gys + 70)], "pwr")
    s.text(gxs + 8, gys + 50, "W = mg", "ts tb tc-pwr halo")
    s.circle(P[0], P[1], 4, "f-pwr")
    s.leader(P[0], P[1], P[0] + 64, P[1] + 40, "tipping edge", cls="ts")
    s.line(P[0], P[1], P[0] - 90, P[1], "w w-dim")
    s.path(f"M{P[0]-70},{P[1]} A70,70 0 0 1 {P[0]-70*math.cos(a):.1f},{P[1]-70*math.sin(a):.1f}", "w w-dim")
    s.text(P[0] - 96, P[1] - 8, "θ", "tb tc-dim", "end")
    s.rect(20, 326, 460, 40, "boxt")
    s.text(32, 351, "Tips when tan θ ≥ d ÷ h, so θ_tip = arctan(d ÷ h)", "tb")
    # implied h table
    s.text(20, 396, "CG height implied by the check's numbers: h = d ÷ tan θ_tip", "ts tb")
    rows = [("Light module on saddle", 148, 36), ("Heavy module on saddle", 120, 27),
            ("Arm, light module beside", 128, 32), ("Arm, heavy module beside", 23, 5.4),
            ("Arm, light module in front", 13, 3.7)]
    hx = [20, 250, 320, 390]
    for x, hd in zip(hx, ["Case", "d (mm)", "θ_tip", "h (mm)"]):
        s.text(x, 418, hd, "ts tb")
    s.line(20, 424, 470, 424, "w w-thin")
    for i, (lab, d, t) in enumerate(rows):
        y = 442 + i * 19
        h = d / math.tan(math.radians(t))
        for x, v in zip(hx, [lab, f"{d}", f"{t:g}°", f"{h:.0f}"]):
            s.text(x, y, v, "ts")
    s.text(20, 548, "All five land at 200–245 mm, so the table hangs together.", "ts tb")
    # B: why the heavy module
    s.text(520, 26, "B  Why the tip test uses the 7 lb 11 oz module", "th")
    s.lines(520, 52, ["Mass scales with length cubed: 6,000 kg ÷ 12³ = 3.47 kg.",
                      "Tipping is a balance of moments, m_rover·g·a = m_module·g·b,",
                      "so g cancels. Only the mass ratio matters."], "ts", dy=16)
    bars = [("Full size on the Moon", 10530, 9720, "rover 10,530 N", "module 9,720 N"),
            ("1:12 test, heavy module", 36.7, 34.2, "rover 36.7 N", "module 34.2 N"),
            ("1:12 test, light module", 36.7, 5.6, "rover 36.7 N", "module 5.6 N")]
    for i, (lab, r, m, rl, ml) in enumerate(bars):
        y = 120 + i * 70
        s.text(520, y, lab, "ts tb")
        s.rect(520, y + 8, 300, 16, "f-barq", 2); s.text(826, y + 21, rl, "ts")
        s.rect(520, y + 28, 300 * m / r, 16, "f-bar", 2); s.text(526 + 300 * m / r, y + 41, ml, "ts tb")
    s.lines(520, 330, ["The heavy module matches the full-size ratio (0.93 vs 0.92).",
                       "The light module (Moon weight of the 3.47 kg module) is right",
                       "for lift and power tests, wrong for tip tests."], "ts", dy=16)
    # C: drive force vs slope
    s.text(20, 580, "C  Drive force needed vs slope, light module", "th")
    gx0, gy0, gw, gh = 70, 672, 400, 72
    # draw chart in a compact strip under panel A
    W = (3.74 + 0.567) * 9.81
    need = lambda t: 6 + W * math.sin(math.radians(t))
    fx = lambda t: gx0 + t / 20 * gw
    fyv = lambda F: gy0 - F / 25 * gh
    s.line(gx0, gy0, gx0 + gw, gy0, "w w-ink")
    s.line(gx0, gy0, gx0, gy0 - gh, "w w-ink")
    for t in (0, 5, 10, 15, 20):
        s.text(fx(t), gy0 + 14, f"{t}°", "ts", "middle")
    for F in (0, 10, 20):
        s.text(gx0 - 6, fyv(F) + 4, f"{F} N", "ts", "end")
    s.poly([(fx(t), fyv(need(t))) for t in range(0, 21)], "w w-sig")
    s.line(gx0, fyv(19), gx0 + gw, fyv(19), "w w-ink")
    tc = math.degrees(math.asin(13 / W))
    s.circle(fx(tc), fyv(19), 4, "f-pwr")
    s.text(fx(tc) + 8, fyv(19) - 6, f"limit ≈ {tc:.0f}°", "ts tb tc-pwr")
    s.text(gx0 + 6, fyv(19) - 6, "available ≈ 19 N", "ts tb")
    s.text(fx(4), fyv(need(4)) + 16, "needed = 6 N + W sin θ", "ts tc-sig")
    # D: worked numbers
    s.text(520, 420, "D  Worked numbers", "th")
    items = [("Top speed", "v = ωr = (105 × 2π ÷ 60 rad/s)(0.0495 m) = 0.54 m/s ≈ 1.2 mph"),
             ("Torque per wheel at 19 N total", "τ = Fr = (19 N ÷ 6)(0.0495 m) = 0.16 N·m"),
             ("Run time, 80 % of 24.4 Wh = 19.5 Wh", "12 W → 1.6 h, 32 W → 37 min, 45 W → 26 min"),
             ("Solar recharge at +5 W", "19.5 Wh ÷ 5 W ≈ 3.9 h of full sun"),
             ("Balance rack vs module (moments)", "6 oz × 1.9 in = 11.4 oz·in vs 20 oz × 18 in = 360 → 3 %"),
             ("Full size on the Moon", "(6,000 + 6,500) kg × 1.62 m/s² ≈ 20,200 N loaded")]
    for i, (a, b) in enumerate(items):
        y = 446 + i * 40
        s.text(520, y, a, "ts tb")
        s.text(520, y + 17, b, "ts")
    return s


# ---------------------------------------------------------------- S10 trim slide
OZ = 0.0283495
TRIM = {
    "rover": 3.74, "light": 20 * OZ, "heavy": 123 * OZ, "batt": 6 * OZ,
    "travel": 1.5,          # in, each way (proposed)
    "pitch_d": 48.0,        # mm, 24 teeth x module 2 (proposed)
}


def trim_numbers():
    """CG shifts in mm for the options compared on S10, from the Nov 16 check's masses."""
    t = TRIM
    ml, mh = t["rover"] + t["light"], t["rover"] + t["heavy"]
    s = t["travel"] * 25.4
    h_l = 148 / math.tan(math.radians(36))
    h_h = 120 / math.tan(math.radians(27))
    k = math.tan(math.radians(10))
    return {
        "rack": (t["batt"] * 1.9 * 25.4 / ml, t["batt"] * 1.9 * 25.4 / mh),
        "weight": (1.0 * s / (ml + 1.0), 1.0 * s / (mh + 1.0)),
        "slide": (t["light"] * s / ml, t["heavy"] * s / mh),
        "slope": (h_l * k, h_h * k),
        "ml": ml, "mh": mh, "s": s,
    }


def s_trim():
    s = Svg(1000, 760, "s10t", "Weight-shift trim slide")
    N = trim_numbers()
    # ---- A: side view, module lifted
    s.text(20, 26, "A  Side view, module lifted: saddle and module slide together", "th")
    sc, x0, yg = 16, 93, 360
    X = lambda u: x0 + u * sc
    Y = lambda v: yg - v * sc
    s.line(30, yg, 590, yg, "w w-ink")
    for i in range(28):
        s.line(36 + i * 20, yg, 28 + i * 20, yg + 8, "w w-thin")
    rover_side(s, x0, yg, sc, state="lifted")
    for d in (-1.5, 1.5):
        s.rect(X(7.0 + d), Y(9.3), 6 * sc, 2.7 * sc, "w w-ph", 0)
    s.arrow([(X(10.3 - 1.5), 66), (X(10.3 + 1.5), 66)], "sig", both=True)
    s.text(X(10.3), 52, "±1.5 in", "ts tb tc-sig", "middle")
    s.leader(X(12.7), Y(8.4), 452, Y(8.4), "saddle on the slide", cls="ts")
    s.text(456, Y(8.4) + 20, "(detail B)", "ts")
    s.leader(X(14.5), Y(6.9), 452, 296, "dashed: ends of travel.", cls="ts")
    s.lines(456, 316, ["Check in CAD that the", "stowed arm clears it."], "ts", dy=16)
    # ---- B: slide detail, section along the rover centre line
    s.text(615, 26, "B  Slide detail (section on the centre line)", "th")
    sd, xb, yl = 38, 620, 250
    XB = lambda u: xb + (u + 1.8) * sd
    YB = lambda v: yl - v * sd
    s.rect(XB(-1.8), YB(0), 9.6 * sd, 1.8 * sd, "f-body", 0)
    s.rect(XB(1.85), YB(0), 2.5 * sd, 1.6 * sd, "f-white", 0)
    s.poly([(XB(1.85), YB(0)), (XB(1.85), YB(-1.6)), (XB(4.35), YB(-1.6)), (XB(4.35), YB(0))], "w w-ink")
    s.line(XB(-1.8), YB(0), XB(7.8), YB(0), "w w-ink")
    # L16 rod under the plate
    s.rect(XB(6.05), YB(0), 0.3 * sd, 1.5 * sd, "f-metal", 1)
    # lift plate with a slot for the pinion
    s.rect(XB(-1.8), YB(0.25), 3.7 * sd, 0.25 * sd, "f-metal", 1)
    s.rect(XB(4.3), YB(0.25), 3.5 * sd, 0.25 * sd, "f-metal", 1)
    s.rect(XB(-1.8), YB(0.5), 9.6 * sd, 0.25 * sd, "zone", 0)
    for u in (-1.75, 7.55):
        s.rect(XB(u), YB(0.85), 0.2 * sd, 0.6 * sd, "f-ink", 1)
    # carriage, cradle, rack
    s.rect(XB(0), YB(0.8), 6 * sd, 0.3 * sd, "f-metal", 1)
    s.rect(XB(0.3), YB(1.4), 5.4 * sd, 0.6 * sd, "f-metal", 2)
    pitch = 2 * math.pi / 25.4          # module 2: circular pitch in inches
    pts, u = [], 0.6
    while u < 5.4:
        pts += [(XB(u), YB(0.5)), (XB(u + pitch * 0.2), YB(0.3)), (XB(u + pitch * 0.5), YB(0.3)), (XB(u + pitch * 0.7), YB(0.5))]
        u += pitch
    s.rect(XB(0.6), YB(0.55), 4.8 * sd, 0.05 * sd, "f-ink", 0)
    s.poly(pts, "w w-ink")
    # pinion and servo
    r = TRIM["pitch_d"] / 2 / 25.4
    pcx, pcy = XB(3.0), YB(0.4 - r)
    s.rect(XB(2.65), YB(-0.155), 1.6 * sd, 0.78 * sd, "boxa", 2)
    s.circle(pcx, pcy, r * sd, "f-metal")
    for i in range(24):
        a = math.radians(i * 15)
        s.line(pcx + (r * sd - 3) * math.cos(a), pcy + (r * sd - 3) * math.sin(a),
               pcx + (r * sd + 3) * math.cos(a), pcy + (r * sd + 3) * math.sin(a), "w w-ink")
    s.circle(pcx, pcy, 6, "f-hub")
    s.line(XB(-1.8), YB(1.4), XB(7.8), YB(1.4), "w w-ph")
    s.arrow([(XB(1.5), YB(1.4) - 14), (XB(4.5), YB(1.4) - 14)], "sig", both=True)
    s.text(XB(3.0), YB(1.4) - 22, "±1.5 in travel", "ts tb tc-sig", "middle")
    # leaders above
    s.leader(XB(0.9), YB(1.1), 640, 92, "saddle cradle under the module belly", cls="ts")
    s.leader(XB(1.0), YB(0.36), 640, 114, "rack under the carriage", cls="ts")
    s.leader(XB(-1.3), YB(0.12), 636, 136, "lift plate", cls="ts")
    s.leader(XB(5.4), YB(0.65), 980, 92, "carriage", "end", cls="ts")
    s.leader(XB(6.7), YB(0.38), 980, 114, "printed rails, greased", "end", cls="ts")
    s.leader(XB(7.65), YB(0.75), 980, 136, "hard stops at ±1.55 in", "end", cls="ts")
    # leaders below
    s.leader(pcx - 0.707 * r * sd, pcy + 0.707 * r * sd, 636, 346, "pinion: 24 teeth, module 2, Ø 48 mm", cls="ts")
    s.leader(XB(2.1), YB(-1.6), 636, 368, "sealed pocket (dust-tight)", cls="ts")
    s.leader(XB(6.2), YB(-1.45), 985, 364, "L16 lifts the whole stack ≈ 1 in", "end", cls="ts")
    s.leader(XB(4.2), YB(-0.75), 985, 386, "S7 servo (MG996R) behind it", "end", cls="ts")
    # ---- C: chart
    s.text(20, 432, "C  How far each option moves the loaded rover's CG", "th")
    s.text(20, 452, "Dashed lines: how far a 10° slope moves it.", "ts")
    cx0, k = 210, 6.0
    rows = [("Old balance rack", "6 oz battery, 1.9 in", N["rack"]),
            ("Added 1 kg weight", "slid 1.5 in", N["weight"]),
            ("Trim slide", "the module, slid 1.5 in", N["slide"])]
    gy0, gy1 = 470, 640
    for v, cls, lab in ((N["slope"][0], "w w-dim", f"{N['slope'][0]:.0f}"), (N["slope"][1], "w w-sig", f"{N['slope'][1]:.0f}")):
        x = cx0 + v * k
        s.add(f'<line x1="{f(x)}" y1="{gy0}" x2="{f(x)}" y2="{gy1}" class="w {cls.split()[1]}" style="stroke-dasharray:4 4"/>')
    s.text(cx0 + (N["slope"][0] + N["slope"][1]) / 2 * k, gy0 - 4, "10° slope", "ts tb", "middle")
    for i, (a, b, (vl, vh)) in enumerate(rows):
        y = 482 + i * 52
        s.text(200, y + 12, a, "ts tb" if i == 2 else "ts", "end")
        s.text(200, y + 28, b, "ts", "end")
        s.rect(cx0, y, max(vl * k, 2), 14, "f-barq", 2)
        s.text(cx0 + vl * k + 6, y + 11, f"{vl:.1f} mm", "ts")
        s.rect(cx0, y + 17, max(vh * k, 2), 14, "f-bar", 2)
        s.text(cx0 + vh * k + 6, y + 28, f"{vh:.1f} mm", "ts tb")
    s.line(cx0, gy1, cx0 + 45 * k, gy1, "w w-ink")
    for v in range(0, 41, 10):
        s.line(cx0 + v * k, gy1, cx0 + v * k, gy1 + 5, "w w-ink")
        s.text(cx0 + v * k, gy1 + 18, f"{v}", "ts", "middle")
    s.text(cx0 + 45 * k + 6, gy1 + 4, "mm", "ts")
    s.rect(20, 668, 14, 12, "f-barq", 2); s.text(40, 679, "light module aboard (1 lb 4 oz)", "ts")
    s.rect(250, 668, 14, 12, "f-bar", 2); s.text(270, 679, "heavy module (7 lb 11 oz, Moon ratio)", "ts")
    s.rect(20, 694, 460, 52, "boxt")
    s.text(32, 716, "CG shift = mass moved × distance ÷ total mass", "tb")
    s.text(32, 735, f"Heavy module: {TRIM['heavy']:.2f} kg × {N['s']:.0f} mm ÷ {N['mh']:.2f} kg = {N['slide'][1]:.1f} mm", "ts")
    # ---- D: sizing and use
    s.text(515, 432, "D  Sizing and when it moves (proposed values)", "th")
    spec = [("Pinion", "24 teeth, module 2, Ø 48 mm: 0.42 mm per degree"),
            ("Travel", "180° → 75 mm (±1.5 in); a 120° servo gives ±1.0 in"),
            ("Servo", "MG996R on S7: 11 kg·cm at 6 V → 45 N at stall"),
            ("Force needed", "up 10°, μ 0.3: light 4.0 N, heavy 17.4 N"),
            ("Speed", "1° every 20 ms → 21 mm/s, 3.6 s end to end"),
            ("6 V rail", "16.6 A + 2.5 A stall = 19.1 A, under 20 A")]
    for i, (a, b) in enumerate(spec):
        y = 458 + i * 20
        s.text(515, y, a, "ts tb")
        s.text(625, y, b, "ts")
        s.line(515, y + 6, 980, y + 6, "w w-thin")
    steps = [("Pick up", "centre under it, then lift"),
             ("On the flat", "set by the kitchen-scale test"),
             ("Before a slope", "stop, slide uphill, climb"),
             ("Docking", "back to trim, then back in")]
    for i, (a, b) in enumerate(steps):
        bx, by = 515 + (i % 2) * 237, 590 + (i // 2) * 60
        s.rect(bx, by, 228, 50, "box", 6)
        s.circle(bx + 20, by + 25, 10, "f-sig")
        s.text(bx + 20, by + 29.5, str(i + 1), "ts tw tb", "middle")
        s.text(bx + 38, by + 21, a, "ts tb")
        s.text(bx + 38, by + 38, b, "ts")
    s.text(515, 728, "Kill switch off: the servo goes limp and the hard stops", "ts")
    s.text(515, 744, "catch the saddle. Values here are proposed, not tested.", "ts")
    return s


# ---------------------------------------------------------------- S11 docking
def s10():
    s = Svg(1000, 560, "s10", "Docking port section and interlock")
    s.text(20, 26, "Section through the port (module backing in from the left)", "th")
    cy = 240
    # module body and collar
    s.rect(40, cy - 80, 320, 160, "f-mod", 6)
    s.line(200, cy - 80, 200, cy + 80, "w w-thin")
    s.rect(360, cy - 72, 34, 37, "f-metal", 2)
    s.rect(360, cy + 35, 34, 37, "f-metal", 2)
    s.rect(390, cy - 66, 5, 22, "f-ink", 0); s.rect(390, cy + 44, 5, 22, "f-ink", 0)
    # foam, flange, magnets, wall, hatch
    s.rect(395, cy - 66, 9, 24, "f-foam", 1); s.rect(395, cy + 42, 9, 24, "f-foam", 1)
    s.rect(404, cy - 72, 26, 36, "f-metal", 2); s.rect(404, cy + 36, 26, 36, "f-metal", 2)
    s.rect(406, cy - 64, 6, 20, "f-pwr", 0); s.rect(406, cy + 44, 6, 20, "f-pwr", 0)
    s.rect(430, 50, 16, cy - 36 - 50, "f-ply", 0); s.rect(430, cy + 36, 16, 420 - cy - 36, "f-ply", 0)
    s.rect(446, cy - 40, 6, 80, "f-body", 1)
    s.path(f"M452,{cy-40} A80,80 0 0 1 {452+80*math.sin(math.radians(60)):.1f},{cy-40+80*math.cos(math.radians(60)):.1f}", "w w-dim")
    s.text(470, 455, "habitat side", "ts tb")
    s.text(380, 455, "outside", "ts tb", "end")
    # seated switch
    s.rect(370, cy - 98, 20, 14, "box", 2)
    s.line(390, cy - 91, 404, cy - 76, "w w-ink")
    s.wire([(370, cy - 91), (300, cy - 91), (300, cy - 120)], "sig")
    s.text(300, cy - 126, "seated switch → GP15", "ts tb tc-sig", "middle")
    # dust
    for i in range(26):
        x = 300 + (i * 37) % 95
        y = cy + 92 + (i * 53) % 30
        s.circle(x, y, 2.2, "f-rock")
    s.arrow([(330, cy + 100), (388, cy + 64)], "pwr")
    s.lines(420, cy + 138, ["sand is stopped", "by the squeezed foam"], "ts", "end", 15)
    s.arrow([(120, cy + 110), (220, cy + 110)], "sig")
    s.text(120, cy + 128, "rover backs in", "ts tb tc-sig")
    # leaders
    s.leader(377, cy, 300, 52, "docking collar on the module", "end")
    s.text(300, 68, "3.5 in hatch = 1.06 m full size", "ts", "end")
    s.leader(399, cy - 52, 470, 120, "foam seal", cls="ts")
    s.leader(409, cy + 52, 470, cy + 120, "magnets in the port flange", cls="ts")
    s.leader(438, 80, 470, 70, "airlock wall (plywood)", cls="ts")
    s.text(474, 90, "with a 3.6 in hole", "ts halo")
    s.leader(449, cy, 520, cy - 40, "hatch, opens inward", cls="ts")
    # interlock flow
    steps = ["Habitat sends PORT READY (LoRa)", "Rover lines up on the port markers",
             "Backs in slowly, square to the wall", "Magnets pull the collar in, foam squeezes",
             "Seated switch closes, rover sends SEATED", "Hatch opens"]
    s.text(660, 26, "Interlock sequence", "th")
    for i, t in enumerate(steps):
        y = 44 + i * 64
        s.rect(660, y, 320, 44, "box" if i < 5 else "boxt", 6)
        s.circle(684, y + 22, 11, "f-sig")
        s.text(684, y + 26.5, str(i + 1), "ts tw tb", "middle")
        s.text(704, y + 27, t, "tb" if i == 5 else "")
        if i < 5:
            s.arrow([(820, y + 44), (820, y + 64)], "sig")
    s.rect(660, 440, 320, 60, "f-tag", 6)
    s.text(674, 464, "If SEATED drops at any time:", "tb")
    s.text(674, 484, "hatch closes, rover holds still", "")
    # scale bar
    s.line(40, 520, 60, 520, "w w-ink"); s.line(40, 514, 40, 526, "w w-ink"); s.line(60, 514, 60, 526, "w w-ink")
    s.text(68, 524, "1 in. Port, hatch and module diameter to scale; module length shortened.", "ts")
    return s


# ---------------------------------------------------------------- S12 software
def s11():
    s = Svg(1000, 640, "s11", "Mission states and software")
    flow = [("Idle", "self-check passes"), ("M1 Leave pad", "avoid the lander"), ("M2 Find cargo", "markers, lidar"),
            ("M3 Load", "lift, clamp"), ("M4 Carry", "rocks, 10° slope"), ("M5 Dock", "seal, then hatch"),
            ("Done", "M6 report")]
    w, gap, y = 122, 16, 40
    xs = [20 + i * (w + gap) for i in range(7)]
    for i, (x, (t, sub)) in enumerate(zip(xs, flow)):
        s.rect(x, y, w, 62, "box" if 0 < i < 6 else "boxt", 8)
        s.text(x + 10, y + 26, t, "tb")
        s.text(x + 10, y + 44, sub, "ts")
        if i < 6:
            s.arrow([(x + w, y + 31), (x + w + gap, y + 31)], "sig")
    subs = {3: ["line up within ±1 in", "drive under", "L16 up ≈ 1 in", "clamps close", "GP13, GP14 closed?"],
            5: ["wait for PORT READY", "line up on the port", "back in slowly", "GP15 seated?", "send SEATED"]}
    for i, rows in subs.items():
        x = xs[i]
        s.line(x + w / 2, y + 62, x + w / 2, y + 78, "w w-sig")
        for j, r in enumerate(rows):
            yy = y + 78 + j * 34
            s.rect(x - 8, yy, w + 16, 26, "zone", 4)
            s.text(x + w / 2, yy + 17, r, "ts", "middle")
            if j < len(rows) - 1:
                s.line(x + w / 2, yy + 26, x + w / 2, yy + 34, "w w-sig")
    # global states
    s.wire([(20, 300), (980, 300)], "rf")
    s.text(20, 292, "from any state", "ts tb tc-usb")
    s.arrow([(250, 300), (250, 330)], "sig")
    s.arrow([(700, 300), (700, 330)], "pwr")
    s.rect(90, 330, 360, 96, "box", 8)
    s.text(104, 356, "Manual override", "th")
    s.lines(104, 378, ["operator drives from the habitat page (Wi-Fi)", "or sends LoRa commands;",
                       "resume returns to the same step"], "ts", dy=16)
    s.rect(540, 330, 440, 130, "f-tag", 8)
    s.text(554, 356, "Safe stop: Pico pulls STBY low", "th")
    s.lines(554, 378, ["tilt over 15° (proposed limit)", "no Pi heartbeat for 0.5 s", "nose bump switch pressed"], "ts", dy=16)
    s.lines(770, 378, ["clamp opens while moving", "battery below cut-off", "operator presses STOP"], "ts", dy=16)
    s.text(554, 444, "Wheels and L16 stop; servos hold; log keeps running", "ts tb")
    # software split
    s.text(20, 500, "Where the code runs (status from the Nov 16 check)", "th")
    pi = ["mission steps with a simulation mode", "marker reader, lidar, LoRa", "stereo hazard check: 14 tests pass",
          "habitat page with override, data log"]
    pico = ["PIO encoder counting", "PCA9685 motor + servo output", "switches, BNO085 tilt, INA226 current",
            "heartbeat watchdog on STBY"]
    for x, title, rows in ((20, "Raspberry Pi 5 · Python", pi), (510, "Pico 2 · firmware", pico)):
        s.rect(x, 512, 470, 118, "boxt", 6)
        s.text(x + 14, 536, title, "tb")
        s.lines(x + 14, 558, rows, "ts", dy=18)
    s.text(470, 536, "only the stereo code was written by Nov 16", "ts", "end")
    return s


# ---------------------------------------------------------------- S13 tally
def s12():
    s = Svg(1000, 90, "s12", "Requirement coverage tally")
    parts = [(13, "f-ok", "13 covered by a design feature"), (8, "f-part", "8 partly done"),
             (1, "f-gap", "1 gap: self-parking (optional)")]
    x = 20
    for n, cls, lab in parts:
        w = n / 22 * 960
        s.rect(x, 12, w - 3, 30, cls, 3)
        x += w
    x = 20
    for i, (n, cls, lab) in enumerate(parts):
        lx = [20, 20 + 13 / 22 * 960, 1000 - 20][i]
        s.text(lx, 64, lab, "ts tb", "end" if i == 2 else "start")
    s.text(20, 84, "22 rows from the HUNCH prompt. 7 of the 8 partly done wait on the loading fix or the current sensor. Covered means designed, not yet tested.", "ts")
    return s
