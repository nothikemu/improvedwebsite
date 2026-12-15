"""Reusable mechanical pictures: the rover and module in side, top and front view.

Geometry is in inches. Only the features dimensioned in the Nov 16 check are
true to size (width 15.7, wheel 3.9, CG 9.5 from rear, module 24.0, leg gap
17.7, lift 1.0). Heights, the module diameter and turret/mast positions are
schematic.
"""
from kit import f

WHEEL_D = 3.9
HALF_W = 15.7 / 2          # half width over the wheels
WHEEL_W = 1.3              # wheel width (schematic)
LEG_GAP = 17.7             # clear gap between the module's legs
MOD_R = 4.0                # module radius (schematic, not dimensioned)
CG_X = 9.5                 # rover CG from the rear


def bar(s, pts, w, color="#14181f"):
    p = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
    s.add(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{f(w)}" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')


def cg_mark(s, x, y, r=7):
    s.circle(x, y, r, "box")
    s.path(f"M{f(x)},{f(y)} L{f(x)},{f(y-r)} A{f(r)},{f(r)} 0 0 1 {f(x+r)},{f(y)} Z", "f-ink")
    s.path(f"M{f(x)},{f(y)} L{f(x)},{f(y+r)} A{f(r)},{f(r)} 0 0 1 {f(x-r)},{f(y)} Z", "f-ink")


def marker(s, x, y, size):
    """Fiducial marker: black square with a white inner pattern."""
    s.rect(x, y, size, size, "f-ink", 0)
    q = size / 4
    s.rect(x + q, y + q, q, q, "f-white", 0)
    s.rect(x + 2 * q, y + 2 * q, q, q, "f-white", 0)


def heights(state):
    """Saddle top and module belly (in) for 'rest' (module on its legs) or 'lifted'."""
    return (9.3, 9.3) if state == "lifted" else (8.0, 8.3)


def wheel_side(s, cx, cy, sc):
    s.circle(cx, cy, WHEEL_D / 2 * sc, "f-wheel")
    if sc >= 7:
        import math
        for i in range(12):
            a = math.radians(i * 30)
            r1, r2 = WHEEL_D / 2 * sc, (WHEEL_D / 2 + 0.18) * sc
            s.line(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r2 * math.cos(a), cy + r2 * math.sin(a), "w w-ink")
    s.circle(cx, cy, 0.6 * sc, "f-hub")


def module_side(s, X, Y, sc, belly, legs=True):
    """Module seen from the side: docking ring at the rear (left), legs at both ends."""
    foot = belly - 8.3
    if legs:
        for ax, fx in ((0.6, -1.4), (19.4, 21.4)):
            bar(s, [(X(ax), Y(belly + 1.0)), (X(fx), Y(foot + 0.3))], max(1.3, 0.35 * sc), "#5f6b7a")
            s.rect(X(fx) - 0.6 * sc, Y(foot + 0.3), 1.2 * sc, 0.3 * sc, "f-metal", 1)
    s.rect(X(-1.4), Y(belly + 2 * MOD_R), 23.4 * sc, 2 * MOD_R * sc, "f-mod", 0.7 * sc)
    s.line(X(10.3), Y(belly + 2 * MOD_R), X(10.3), Y(belly), "w w-thin")
    s.rect(X(-2.0), Y(belly + 2 * MOD_R - 0.6), 0.6 * sc, (2 * MOD_R - 1.2) * sc, "f-metal", 0.15 * sc)
    for mx in (3.0, 15.5):
        marker(s, X(mx), Y(belly + MOD_R + 0.9), 1.8 * sc)


def rover_side(s, x0, yg, sc, state=None, ghost=False, shift=0.0):
    """Side view, rear at x0, ground at yg, front toward +x.
    state: None (no module), 'rest' (module on its legs over the rover) or 'lifted'.
    shift: how far (in) the trim slide has moved the saddle and module forward."""
    X = lambda u: x0 + u * sc
    XS = lambda u: x0 + (u + shift) * sc
    Y = lambda v: yg - v * sc
    if ghost:
        s.add('<g opacity="0.35">')
    saddle, belly = heights(state or "rest")
    if state:
        # legs first so the wheels draw over them
        foot = belly - 8.3
        for ax, fx in ((0.6, -1.4), (19.4, 21.4)):
            bar(s, [(XS(ax), Y(belly + 1.0)), (XS(fx), Y(foot + 0.3))], max(1.3, 0.35 * sc), "#5f6b7a")
            s.rect(XS(fx) - 0.6 * sc, Y(foot + 0.3), 1.2 * sc, 0.3 * sc, "f-metal", 1)
    bw = max(1.8, 0.5 * sc)
    bar(s, [(X(2), Y(1.95)), (X(6), Y(3.7)), (X(10), Y(1.95))], bw)
    bar(s, [(X(6), Y(3.7)), (X(11.5), Y(5.0)), (X(18), Y(1.95))], bw)
    s.rect(X(1.0), Y(6.6), 18 * sc, 2.3 * sc, "f-body", 0.4 * sc)
    s.circle(X(11.5), Y(5.0), max(1.5, 0.35 * sc), "f-hub")
    for wx in (2, 10, 18):
        wheel_side(s, X(wx), Y(1.95), sc)
    s.rect(XS(7.0), Y(saddle), 6 * sc, (saddle - 6.6) * sc, "f-metal", 0.2 * sc)
    s.rect(X(15.4), Y(7.3), 3.0 * sc, 0.7 * sc, "f-metal", 0.2 * sc)
    bar(s, [(X(16.9), Y(7.55)), (X(13.9), Y(7.65))], max(1.4, 0.45 * sc))
    bar(s, [(X(13.9), Y(7.65)), (X(13.4), Y(7.4))], max(1.2, 0.3 * sc))
    s.rect(X(19.0), Y(5.7), 1.4 * sc, 0.6 * sc, "f-ink", 0.2 * sc)
    if state:
        s.rect(XS(-1.4), Y(belly + 2 * MOD_R), 23.4 * sc, 2 * MOD_R * sc, "f-mod", 0.7 * sc)
        s.line(XS(10.3), Y(belly + 2 * MOD_R), XS(10.3), Y(belly), "w w-thin")
        s.rect(XS(-2.0), Y(belly + 2 * MOD_R - 0.6), 0.6 * sc, (2 * MOD_R - 1.2) * sc, "f-metal", 0.15 * sc)
        for mx in (3.0, 15.5):
            marker(s, XS(mx), Y(belly + MOD_R + 0.9), 1.8 * sc)
    if ghost:
        s.add("</g>")


def module_alone(s, x0, yg, sc):
    """Module standing on its legs (rear of the ring at x0 + 2 in)."""
    X = lambda u: x0 + u * sc
    Y = lambda v: yg - v * sc
    module_side(s, X, Y, sc, 8.3, legs=True)


def front_view(s, xc, yg, sc, state="lifted", clamps=True, module=True):
    """View from the front. u is lateral inches from the centre line."""
    X = lambda u: xc + u * sc
    Y = lambda v: yg - v * sc
    saddle, belly = heights(state)
    foot = belly - 8.3
    cy = belly + MOD_R
    if module:
        for g in (-1, 1):
            bar(s, [(X(g * 3.2), Y(belly + 1.0)), (X(g * (LEG_GAP / 2 + 0.5)), Y(foot + 0.3))],
                max(1.3, 0.35 * sc), "#5f6b7a")
            s.rect(X(g * (LEG_GAP / 2 + 0.5)) - 0.5 * sc, Y(foot + 0.3), 1.0 * sc, 0.3 * sc, "f-metal", 1)
    for g in (-1, 1):
        x_in = g * (HALF_W - WHEEL_W)
        x_out = g * HALF_W
        s.rect(min(X(x_in), X(x_out)), Y(WHEEL_D), WHEEL_W * sc, WHEEL_D * sc, "f-wheel", 0.25 * sc)
        s.rect(min(X(g * 6.3), X(x_in)), Y(5.3), abs(X(x_in) - X(g * 6.3)), 0.6 * sc, "f-metal", 0)
    s.rect(X(-6.3), Y(6.6), 12.6 * sc, 2.3 * sc, "f-body", 0.4 * sc)
    s.rect(X(-3.0), Y(saddle), 6.0 * sc, (saddle - 6.6) * sc, "f-metal", 0.2 * sc)
    if module:
        s.circle(X(0), Y(cy), MOD_R * sc, "f-mod")
        s.circle(X(0), Y(cy), (MOD_R - 0.6) * sc, "w w-thin")
    for g in (-1, 1):
        if clamps:
            pts = [(X(g * 2.9), Y(saddle)), (X(g * 4.1), Y(saddle + 1.6)), (X(g * 3.6), Y(cy - 0.3))]
        else:
            pts = [(X(g * 2.9), Y(saddle)), (X(g * 4.6), Y(saddle + 0.9)), (X(g * 5.6), Y(saddle + 2.4))]
        bar(s, pts, max(1.6, 0.45 * sc), "#e8710a")


def rover_top(s, x0, yc, sc, module=True, cg=True, labels=False):
    """Plan view, rear at x0, centre line at yc, front toward +x, rover's left side up."""
    X = lambda u: x0 + u * sc
    Yl = lambda v: yc + v * sc
    for g in (-1, 1):
        s.rect(X(1.6), min(Yl(g * 6.4), Yl(g * 6.9)), 16.8 * sc, 0.5 * sc, "f-metal", 0)
        for wx in (2, 10, 18):
            y_in, y_out = Yl(g * (HALF_W - WHEEL_W)), Yl(g * HALF_W)
            s.rect(X(wx - WHEEL_D / 2), min(y_in, y_out), WHEEL_D * sc, WHEEL_W * sc, "f-wheel", 0.3 * sc)
    s.rect(X(1.0), Yl(-6.3), 18 * sc, 12.6 * sc, "f-body", 0.5 * sc)
    s.rect(X(7.0), Yl(-3.0), 6 * sc, 6 * sc, "f-metal", 0.3 * sc)
    s.circle(X(16.9), Yl(0), 1.75 * sc, "f-metal")
    s.circle(X(16.9), Yl(0), 0.7 * sc, "f-hub")
    s.circle(X(19.7), Yl(0), 0.6 * sc, "f-ink")
    if cg:
        cg_mark(s, X(CG_X), Yl(0), max(5, 0.45 * sc))
    if module:
        module_top(s, x0, yc, sc)


def module_top(s, x0, yc, sc):
    """Module outline in plan (phantom lines), in the same u coordinates as rover_top."""
    X = lambda u: x0 + u * sc
    Yl = lambda v: yc + v * sc
    s.rect(X(-1.4), Yl(-MOD_R), 23.4 * sc, 2 * MOD_R * sc, "w w-ph", 0)
    s.rect(X(-2.0), Yl(-MOD_R + 0.6), 0.6 * sc, (2 * MOD_R - 1.2) * sc, "w w-ph", 0)
    for ux in (-1.4, 21.4):
        for g in (-1, 1):
            fy = g * (LEG_GAP / 2 + 0.5)
            s.line(X(ux + (2.0 if ux < 0 else -2.0)), Yl(g * MOD_R), X(ux), Yl(fy), "w w-ph")
            s.circle(X(ux), Yl(fy), 0.5 * sc, "f-metal")
