"""Small SVG helpers for the Project L.I.F.T. drawing set.

Every drawing is built in plain SVG units (1 unit = 1 px at 100 %).
Colours are CSS classes so the same rules style the standalone .svg
files, the web page and the PDF.
"""
from html import escape
import math

# One stylesheet for every drawing. Net colours: battery 12 V red,
# servo 6 V orange, Pi 5 V purple, logic 3.3 V gold, ground black,
# signals blue, I2C green, USB teal, motor leads brown.
STYLE = """
.t{font-family:Inter,'Inter Display','Liberation Sans',Arial,sans-serif;font-size:13px;fill:#14181f;font-feature-settings:'tnum'}
.ts{font-size:12px;fill:#4a5361}
.tb{font-weight:600}
.th{font-size:15px;font-weight:700}
.tx{font-size:19px;font-weight:700}
.tw{fill:#fff}
.halo{paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}
.tc-pwr{fill:#c62828}.tc-6v{fill:#d35400}.tc-5v{fill:#7b1fa2}.tc-3v{fill:#8d6e00}
.tc-sig{fill:#1a4fc4}.tc-i2c{fill:#137a40}.tc-usb{fill:#00727d}.tc-mot{fill:#6d4c41}.tc-dim{fill:#4a5361}
.box{fill:#fff;stroke:#14181f;stroke-width:1.4}
.boxa{fill:#fff;stroke:#14181f;stroke-width:1.4;stroke-dasharray:6 4}
.boxt{fill:#eef3f8;stroke:#14181f;stroke-width:1.2}
.boxk{fill:#14181f;stroke:#14181f}
.zone{fill:#f4f6f9;stroke:#c9d0d9;stroke-width:1}
.w{fill:none;stroke-linecap:round;stroke-linejoin:round}
.w-pwr{stroke:#c62828;stroke-width:2.6}
.w-6v{stroke:#e8710a;stroke-width:2.6}
.w-5v{stroke:#8e24aa;stroke-width:2.2}
.w-3v{stroke:#b08900;stroke-width:1.8}
.w-gnd{stroke:#14181f;stroke-width:1.8}
.w-sig{stroke:#1e5bd8;stroke-width:1.5}
.w-i2c{stroke:#178a4c;stroke-width:2}
.w-usb{stroke:#00838f;stroke-width:2.4}
.w-mot{stroke:#6d4c41;stroke-width:2}
.w-rf{stroke:#00838f;stroke-width:1.6;stroke-dasharray:2 5}
.w-ink{stroke:#14181f;stroke-width:1.4}
.w-thin{stroke:#14181f;stroke-width:1}
.w-dim{stroke:#4a5361;stroke-width:1}
.w-ph{stroke:#5f6b7a;stroke-width:1.4;stroke-dasharray:14 4 3 4}
.w-route{stroke:#1e5bd8;stroke-width:2.4;stroke-dasharray:9 6}
.f-pwr{fill:#c62828}.f-6v{fill:#e8710a}.f-5v{fill:#8e24aa}.f-3v{fill:#b08900}.f-gnd{fill:#14181f}
.f-sig{fill:#1e5bd8}.f-i2c{fill:#178a4c}.f-usb{fill:#00838f}.f-mot{fill:#6d4c41}.f-ink{fill:#14181f}.f-dim{fill:#4a5361}
.f-white{fill:#fff}.f-paper{fill:#f4f6f9}.f-ground{fill:#e9e4dc}.f-rock{fill:#cfc6b8;stroke:#8a7f70;stroke-width:1}
.f-metal{fill:#d9dee5;stroke:#14181f;stroke-width:1.2}.f-body{fill:#e7ecf2;stroke:#14181f;stroke-width:1.4}
.f-mod{fill:#fbfcfd;stroke:#14181f;stroke-width:1.4}.f-wheel{fill:#3a414c;stroke:#14181f;stroke-width:1}
.f-hub{fill:#c9d0d9}.f-foam{fill:#f6d36b;stroke:#14181f;stroke-width:1}.f-ply{fill:#e3c79a;stroke:#14181f;stroke-width:1.2}
.f-ok{fill:#2e7d32}.f-part{fill:#e8a400}.f-gap{fill:#c62828}.f-bar{fill:#1e5bd8}.f-barq{fill:#b9c6dc}
.f-tag{fill:#fff4e5;stroke:#e8710a;stroke-width:1}
"""

NET_TEXT = {"pwr": "tc-pwr", "6v": "tc-6v", "5v": "tc-5v", "3v": "tc-3v", "gnd": "",
            "sig": "tc-sig", "i2c": "tc-i2c", "usb": "tc-usb", "mot": "tc-mot"}


_FONTS = {}


def tw(s, size=13, bold=False):
    """Rendered width of a label in Inter, measured from the font file
    when Pillow and Inter are installed, otherwise a safe estimate."""
    key = (size, bold)
    if key not in _FONTS:
        try:
            from PIL import ImageFont
            path = "/usr/share/fonts/opentype/inter/Inter-%s.otf" % ("SemiBold" if bold else "Regular")
            _FONTS[key] = ImageFont.truetype(path, size * 4)
        except Exception:
            _FONTS[key] = None
    font = _FONTS[key]
    if font is None:
        return len(s) * size * (0.66 if bold else 0.6)
    return font.getlength(s) / 4


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Svg:
    def __init__(self, w, h, sid, title):
        self.w, self.h, self.sid, self.title = w, h, sid, title
        self.el = []

    # primitives -------------------------------------------------------
    def add(self, s):
        self.el.append(s)

    def text(self, x, y, s, cls="", anchor="start", rot=None):
        tr = f' transform="rotate({f(rot)} {f(x)} {f(y)})"' if rot else ""
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        self.add(f'<text x="{f(x)}" y="{f(y)}" class="t {cls}"{a}{tr}>{escape(s)}</text>')

    def lines(self, x, y, rows, cls="", anchor="start", dy=16):
        for i, r in enumerate(rows):
            self.text(x, y + i * dy, r, cls, anchor)

    def rect(self, x, y, w, h, cls="box", rx=3):
        self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" class="{cls}"/>')

    def line(self, x1, y1, x2, y2, cls="w w-ink"):
        self.add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" class="{cls}"/>')

    def poly(self, pts, cls="w w-ink", closed=False):
        p = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
        tag = "polygon" if closed else "polyline"
        self.add(f'<{tag} points="{p}" class="{cls}"/>')

    def path(self, d, cls="w w-ink"):
        self.add(f'<path d="{d}" class="{cls}"/>')

    def circle(self, cx, cy, r, cls="box"):
        self.add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" class="{cls}"/>')

    def dot(self, x, y, net="gnd"):
        self.circle(x, y, 3.2, f"f-{net}")

    def group(self, inner_fn, transform):
        self.add(f'<g transform="{transform}">')
        inner_fn()
        self.add("</g>")

    def render(self, standalone=True):
        body = "\n".join(self.el)
        oy = getattr(self, "oy", 0)  # crop empty space at the top
        h = self.h - oy
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {oy} {self.w} {h}" '
                f'width="{self.w}" height="{h}" role="img" aria-label="{escape(self.title)}">')
        style = f"<style>{STYLE}</style>" if standalone else ""
        bg = f'<rect y="{oy}" width="{self.w}" height="{h}" fill="#fff"/>' if standalone else ""
        return f"{head}<title>{escape(self.title)}</title>{style}{bg}\n{body}\n</svg>"

    # wiring -----------------------------------------------------------
    def wire(self, pts, net="sig"):
        self.poly(pts, f"w w-{net}")

    def arrowhead(self, x, y, ang, net="ink", size=8):
        a = math.radians(ang)
        p1 = (x - size * math.cos(a) + size * 0.45 * math.sin(a), y - size * math.sin(a) - size * 0.45 * math.cos(a))
        p2 = (x - size * math.cos(a) - size * 0.45 * math.sin(a), y - size * math.sin(a) + size * 0.45 * math.cos(a))
        self.poly([(x, y), p1, p2], f"f-{net}", closed=True)

    def arrow(self, pts, net="sig", both=False):
        self.wire(pts, net)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        self.arrowhead(x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)), net)
        if both:
            (x1, y1), (x2, y2) = pts[1], pts[0]
            self.arrowhead(x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)), net)

    def netlabel(self, x, y, name, side="right", net="sig"):
        """Pennant-shaped net label whose point touches (x, y)."""
        w = tw(name, 12, True) + 20
        h = 18
        if side == "right":
            pts = [(x, y), (x + 8, y - h / 2), (x + w, y - h / 2), (x + w, y + h / 2), (x + 8, y + h / 2)]
            tx = x + 11
        else:
            pts = [(x, y), (x - 8, y - h / 2), (x - w, y - h / 2), (x - w, y + h / 2), (x - 8, y + h / 2)]
            tx = x - w + 7
        stroke = {"gnd": "#14181f"}.get(net, None)
        self.poly(pts, f"box", closed=True)
        self.add(f'<polygon points="{" ".join(f"{f(a)},{f(b)}" for a, b in pts)}" fill="none" class="w w-{net}" style="stroke-width:1.3"/>')
        self.text(tx, y + 4.5, name, f"ts {NET_TEXT.get(net, '')} tb")
        return w

    # symbols ----------------------------------------------------------
    def gnd(self, x, y, down=10):
        self.line(x, y, x, y + down, "w w-gnd")
        y2 = y + down
        for i, half in enumerate((9, 6, 3)):
            self.line(x - half, y2 + i * 4, x + half, y2 + i * 4, "w w-gnd")

    def resistor(self, x, y, length, vertical=True, label=None, net="sig", lab_side="right"):
        """Zig-zag resistor from (x, y) along +y (vertical) or +x."""
        lead = (length - 30) / 2
        pts = []
        for i in range(7):
            o = 0 if i in (0, 6) else (6 if i % 2 else -6)
            d = lead + i * 5
            pts.append((x + o, y + d) if vertical else (x + d, y + o))
        if vertical:
            self.line(x, y, x, y + lead, f"w w-{net}")
            self.poly(pts, f"w w-{net}")
            self.line(x, y + lead + 30, x, y + length, f"w w-{net}")
            if label:
                self.text(x + (10 if lab_side == "right" else -10), y + length / 2 + 4, label, "ts",
                          "start" if lab_side == "right" else "end")
        else:
            self.line(x, y, x + lead, y, f"w w-{net}")
            self.poly(pts, f"w w-{net}")
            self.line(x + lead + 30, y, x + length, y, f"w w-{net}")
            if label:
                self.text(x + length / 2, y - 10, label, "ts", "middle")

    def cap(self, x, y, label=None, net="pwr", polar=True):
        """Capacitor from (x, y) down to ground."""
        self.line(x, y, x, y + 12, f"w w-{net}")
        self.line(x - 10, y + 12, x + 10, y + 12, "w w-ink")
        if polar:
            self.path(f"M{f(x-10)},{f(y+20)} Q{f(x)},{f(y+15)} {f(x+10)},{f(y+20)}", "w w-ink")
        else:
            self.line(x - 10, y + 17, x + 10, y + 17, "w w-ink")
        self.gnd(x, y + 19, 6)
        if label:
            self.text(x + 14, y + 18, label, "ts")

    def switch(self, x, y, length=40, label=None, net="sig", lab_dy=-10):
        """Normally-open switch, horizontal, from (x, y) to (x+length, y)."""
        a, b = x + 10, x + length - 10
        self.line(x, y, a, y, f"w w-{net}")
        self.line(b, y, x + length, y, f"w w-{net}")
        self.circle(a, y, 2.6, "box")
        self.circle(b, y, 2.6, "box")
        self.line(a + 2, y - 2, b - 2, y - 11, "w w-ink")
        if label:
            self.text(x + length / 2, y + lab_dy - 6, label, "ts", "middle")

    def fuse(self, x, y, length=50, label=None, net="pwr"):
        self.line(x, y, x + 12, y, f"w w-{net}")
        self.rect(x + 12, y - 6, length - 24, 12, "box", 2)
        self.line(x + 12, y, x + length - 12, y, "w w-thin")
        self.line(x + length - 12, y, x + length, y, f"w w-{net}")
        if label:
            self.text(x + length / 2, y - 12, label, "ts", "middle")

    def cells(self, x, y, n=3, net="pwr"):
        """Battery of n cells, vertical, + at top (x, y). Returns bottom y."""
        cy = y
        for i in range(n):
            self.line(x - 14, cy, x + 14, cy, "w w-ink")
            self.add(f'<line x1="{f(x-7)}" y1="{f(cy+7)}" x2="{f(x+7)}" y2="{f(cy+7)}" class="w w-ink" style="stroke-width:4"/>')
            if i < n - 1:
                self.line(x, cy + 7, x, cy + 16, "w w-ink")
            cy += 16
        self.text(x + 18, y + 6, "+", "tb")
        return cy - 9

    def motor(self, cx, cy, label="M", r=16):
        self.circle(cx, cy, r, "box")
        self.text(cx, cy + 5, label, "tb", "middle")

    def dim(self, x1, y1, x2, y2, label, off=20, ext=True, lab_off=None):
        """Dimension between two points, offset perpendicular by `off`."""
        ang = math.atan2(y2 - y1, x2 - x1)
        nx, ny = -math.sin(ang), math.cos(ang)
        a = (x1 + nx * off, y1 + ny * off)
        b = (x2 + nx * off, y2 + ny * off)
        if ext:
            self.line(x1 + nx * 3, y1 + ny * 3, a[0] + nx * 5, a[1] + ny * 5, "w w-dim")
            self.line(x2 + nx * 3, y2 + ny * 3, b[0] + nx * 5, b[1] + ny * 5, "w w-dim")
        self.line(a[0], a[1], b[0], b[1], "w w-dim")
        deg = math.degrees(ang)
        self.arrowhead(b[0], b[1], deg, "dim", 7)
        self.arrowhead(a[0], a[1], deg + 180, "dim", 7)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        lo = lab_off if lab_off is not None else (-6 if abs(deg) < 45 or abs(deg) > 135 else 0)
        rot = deg if -90 < deg <= 90 else deg + 180
        if abs(rot) < 1:
            rot = None
        tx, ty = mx + nx * (lo if lo < 0 else 0), my + ny * (lo if lo < 0 else 0)
        if rot is not None and abs(abs(rot) - 90) < 1:
            self.text(mx - 6, my, label, "ts tb tc-dim", "middle", rot)
        else:
            self.text(tx, ty, label, "ts tb tc-dim", "middle", rot)

    def leader(self, x1, y1, x2, y2, label, anchor="start", cls="ts"):
        self.line(x1, y1, x2, y2, "w w-dim")
        self.circle(x1, y1, 2.2, "f-dim")
        dx = 4 if anchor == "start" else -4
        self.text(x2 + dx, y2 + 4, label, cls + " halo", anchor)

    def tag(self, x, y, s):
        """Small 'proposed' tag."""
        w = tw(s, 11) + 14
        self.rect(x, y - 11, w, 15, "f-tag", 7)
        self.add(f'<text x="{f(x+5)}" y="{f(y)}" class="t" style="font-size:11px;fill:#a04000">{escape(s)}</text>')
        return w

    def legend(self, x, y, items, title="Key", cols=1, colw=190):
        """items: list of (kind, label). kind is a net name, 'dash' or 'ph'."""
        rows = math.ceil(len(items) / cols)
        self.text(x, y, title, "ts tb")
        for i, (kind, lab) in enumerate(items):
            cx = x + (i // rows) * colw
            cy = y + 16 + (i % rows) * 17
            if kind == "dash":
                self.rect(cx, cy - 7, 22, 12, "boxa", 2)
            elif kind == "ph":
                self.line(cx, cy - 1, cx + 22, cy - 1, "w w-ph")
            elif kind == "rf":
                self.line(cx, cy - 1, cx + 22, cy - 1, "w w-rf")
            else:
                self.line(cx, cy - 1, cx + 22, cy - 1, f"w w-{kind}")
            self.text(cx + 30, cy + 3, lab, "ts")


def block(s, x, y, w, h, title, sub=None, cls="box", title_cls="tb", sub_rows=None):
    """Labelled module box: bold title, optional grey sub-lines."""
    s.rect(x, y, w, h, cls)
    s.text(x + 9, y + 19, title, title_cls)
    rows = sub_rows if sub_rows is not None else ([sub] if sub else [])
    for i, r in enumerate(rows):
        s.text(x + 9, y + 36 + i * 15, r, "ts")


def pins(s, x, y0, names, side, pitch=20, nets=None, inside=True):
    """Pin labels along a box edge at x. Returns list of (x, y) pin points."""
    out = []
    for i, n in enumerate(names):
        y = y0 + i * pitch
        if n:
            cls = "ts " + NET_TEXT.get((nets or {}).get(n, ""), "")
            if side == "left":
                s.text(x + 6, y + 4, n, cls, "start")
            else:
                s.text(x - 6, y + 4, n, cls, "end")
        out.append((x, y))
    return out
