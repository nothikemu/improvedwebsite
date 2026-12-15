"""Build the Project L.I.F.T. schematic set.

    python3 src/build.py          # everything
    python3 src/build.py --no-png # skip the PNG exports

Writes, next to src/:
    figures/*.svg                 one standalone drawing per sheet
    images/*.png                  the same drawings at 2x, for slides and docs
    index.html                    web version (inline drawings, light and dark)
    print.html                    11 x 8.5 in pages with a title block
    Project-LIFT-Schematic.pdf    print.html printed by headless Chrome
"""
import html
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import kit  # noqa: E402
import sheets_elec as E  # noqa: E402
import sheets_mech as M  # noqa: E402
import content as C  # noqa: E402

SHEETS = [
    (0, M.s0, "route", "Mission route"),
    (1, E.s1, "system", "System block diagram"),
    (2, E.s2, "power", "Power distribution"),
    (3, E.s3, "pico-pins", "Pico 2 pin map"),
    (4, E.s4, "motor-drives", "Motor drives"),
    (5, E.s5, "servos", "Servos, arm and clamps"),
    (6, E.s6, "pi5-comms", "Pi 5, cameras and radios"),
    (7, M.s7, "mechanical", "Mechanical arrangement"),
    (8, M.s8, "loading", "Loading from underneath"),
    (9, M.s9, "physics", "Stability and drive physics"),
    (10, M.s_trim, "trim-slide", "Weight-shift trim slide"),
    (11, M.s10, "docking", "Docking port and interlock"),
    (12, M.s11, "mission-software", "Mission states and software"),
    (13, M.s12, "requirements", "Requirements coverage"),
]
REQ = 13      # requirement table sheet
LAST = 14     # items to confirm and sources
NAMES = {n: name for n, _, _, name in SHEETS}
NAMES[LAST] = "Items to confirm and sources"
PDF_NAME = "Project-LIFT-Schematic.pdf"
esc = html.escape


def chrome():
    for name in (os.environ.get("CHROME"), "google-chrome", "chromium", "chromium-browser",
                 "/opt/pw-browsers/chromium"):
        if name and shutil.which(name):
            return shutil.which(name)
    sys.exit("Chrome or Chromium is needed for the PNG and PDF exports.")


def scoped_style(prefix):
    """The drawing stylesheet with every selector scoped under prefix."""
    rules = []
    for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", kit.STYLE):
        sels = ",".join(f"{prefix} {s.strip()}" for s in sel.split(","))
        rules.append(f"{sels}{{{body}}}")
    return "\n".join(rules)


def fname(n, slug):
    return f"S{n:02d}-{slug}"


# ------------------------------------------------------------------ figures
def build_figures(make_png):
    figs = os.path.join(ROOT, "figures")
    imgs = os.path.join(ROOT, "images")
    os.makedirs(figs, exist_ok=True)
    os.makedirs(imgs, exist_ok=True)
    svgs = {}
    exe = chrome() if make_png else None
    for n, fn, slug, _ in SHEETS:
        s = fn()
        path = os.path.join(figs, fname(n, slug) + ".svg")
        with open(path, "w") as fh:
            fh.write(s.render(True))
        svgs[n] = s
        if exe:
            h = s.h - getattr(s, "oy", 0)
            subprocess.run([exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                            f"--screenshot={os.path.join(imgs, fname(n, slug) + '.png')}",
                            f"--window-size={s.w},{h}", "--force-device-scale-factor=2", "file://" + path],
                           capture_output=True, timeout=120)
    return svgs


def inline(s):
    return s.render(False)


def notes_html(n):
    return "".join(f"<p>{p}</p>" for p in C.NOTES[n][1])


def req_rows(stack=True):
    cls = {"Covered": "ok", "Partly": "part", "Gap": "gap"}
    out = []
    for a, b, c, d in C.REQS:
        if stack:
            out.append(f'<tr><td data-l="From the prompt">{esc(a)}</td><td data-l="Our design">{esc(b)}</td>'
                       f'<td data-l="Proof at CDR">{esc(c)}</td>'
                       f'<td data-l="Coverage"><span class="cov {cls[d]}">{d}</span></td></tr>')
        else:
            out.append(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td>'
                       f'<td><span class="cov {cls[d]}">{d}</span></td></tr>')
    return "\n".join(out)


def confirm_rows(stack=True):
    out = []
    for a, b, c in C.CONFIRM:
        if stack:
            out.append(f'<tr><td data-l="Item">{esc(a)}</td><td data-l="Value used">{esc(b)}</td>'
                       f'<td data-l="Sheet">{esc(c)}</td></tr>')
        else:
            out.append(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>")
    return "\n".join(out)


def sources_html():
    items = []
    for label, url in C.SOURCES:
        if url:
            items.append(f'<li><a href="{esc(url)}">{esc(label)}</a></li>')
        else:
            items.append(f"<li>{esc(label)}</li>")
    return "<ul class=\"src\">" + "".join(items) + "</ul>"


KEY_HTML = ("<ul class=\"src\">"
            "<li>Line colours: red 12 V battery bus, orange 6 V servo rail, purple 5 V, gold 3.3 V, black ground, "
            "blue signals, green I2C, teal USB, brown motor leads, dotted teal radio.</li>"
            "<li>A flag-shaped net label joins wires with the same name; \u201c\u2192 S4\u201d means the net continues on sheet S4.</li>"
            "<li>A dashed box or an orange \u201cproposed\u201d tag marks a part or value that isn\u2019t in the Nov 16 check.</li>"
            "<li>U, DRV, R, C, F, SW and J are the usual reference designators: chips, drivers, resistors, capacitors, fuse, switch, connector.</li>"
            "</ul>")


# ------------------------------------------------------------------ web page
WEB_CSS = r"""
/* VOICE work: a design-review drawing package read by a teacher and judges
   IDEA a numbered engineering drawing set: white sheets, sheet numbers, a title block
   PICTURE the mission route elevation in the top band, then every sheet drawn large
   COLOUR white ground, ink #10223a, sky #4fb3e8 band, orange #ff7a1a for proposed items; night #0b1726
   TYPE Outfit 600 for headings + Inter for text
   LAYOUT laptop: sky band with title, figures and route; sheets as drawing beside a notes column. Phone: stacked, drawings scroll sideways */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0b1726);--ink:light-dark(#10223a,#e4ecf5);--mut:light-dark(#4b5b70,#a6b5c7);--line:light-dark(#d5dde7,#24384f);--sky:light-dark(#4fb3e8,#15456a);--skyink:light-dark(#071f34,#eaf5fc);--tint:light-dark(#f2f6fa,#10233a);--acc:#ff7a1a;--accink:light-dark(#a04000,#ffb27a);--ok:light-dark(#2e7d32,#7cc97f);--part:light-dark(#8a5d00,#f2bf45);--gap:light-dark(#c62828,#ff8a80);--link:light-dark(#0b5cad,#8cc8f2)}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}
a{color:var(--link)}
.band{padding-block:clamp(28px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1240px;margin:0 auto}
.hero{background:var(--sky);color:var(--skyink);margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:calc(env(safe-area-inset-top,0px) + 2.5rem)}
.top{display:grid;gap:20px 48px;align-items:end}
@media(min-width:960px){.top{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)}}
h1,h2,.fig b{font-family:Outfit,'Inter Display',Inter,sans-serif;font-weight:600;letter-spacing:-.02em}
h1{font-size:clamp(34px,4.6vw,52px);line-height:1.05;margin:0 0 14px}
.lede{font-size:18px;margin:0;max-width:40em}
.by{font-size:14px;margin:12px 0 0}
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(9.5em,1fr));gap:16px 24px}
.fig b{display:block;font-size:30px;line-height:1.1;white-space:nowrap}
.fig span{display:block;font-size:14px;line-height:1.35}
.paper{background:#fff;border:1px solid var(--line);border-radius:10px;overflow-x:auto}
.paper svg{display:block;width:100%;min-width:760px;height:auto}
.hero .paper{margin-top:28px;border-color:transparent}
.cap{font-size:14px;margin:10px 0 0}
.index{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:2px 40px;list-style:none;padding:0;margin:18px 0 0}
.index a{display:grid;grid-template-columns:3.2em minmax(0,1fr);gap:10px;padding:9px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}
.index a:hover span{text-decoration:underline}
.index b{font-variant-numeric:tabular-nums;color:var(--mut)}
.index small{display:block;color:var(--mut);font-size:14px}
h2{font-size:clamp(24px,2.6vw,32px);line-height:1.12;margin:0 0 18px;display:flex;gap:14px;align-items:baseline}
h2 .sn{flex:none;font:600 15px/1 Inter,sans-serif;letter-spacing:0;border:1.5px solid var(--ink);border-radius:4px;padding:5px 7px;position:relative;top:-4px}
.sheet+.sheet{border-top:1px solid var(--line)}
.sgrid{display:grid;gap:22px 36px}
@media(min-width:1080px){.sgrid{grid-template-columns:minmax(0,1fr) 300px}}
.notes{font-size:15.5px}
.notes p{margin:0 0 12px}
.notes .sname{color:var(--mut);font-size:14px;margin-bottom:10px}
code{font:14px ui-monospace,Menlo,Consolas,monospace;overflow-wrap:anywhere}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:15px}
th{text-align:left;font-weight:600;font-size:14px;color:var(--mut);border-bottom:1.5px solid var(--ink);padding:8px 10px 8px 0}
td{border-bottom:1px solid var(--line);padding:9px 10px 9px 0;vertical-align:top}
.cov{font-weight:600;white-space:nowrap}
.cov.ok{color:var(--ok)}.cov.part{color:var(--part)}.cov.gap{color:var(--gap)}
.two{display:grid;gap:28px 48px}
@media(min-width:960px){.two{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)}}
h3{font-size:18px;margin:0 0 10px}
.src{padding-left:1.1em;margin:0}
.src li{margin-bottom:8px;overflow-wrap:anywhere}
.pill{display:inline-block;border:1px solid var(--acc);color:var(--accink);background:color-mix(in srgb,var(--acc) 10%,transparent);border-radius:99px;padding:0 9px;font-size:14px}
.foot{background:var(--tint);font-size:14px;color:var(--mut)}
.foot p{margin:0 0 6px}
@media(max-width:600px){table{font-size:13px}th,td{padding:6px 4px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flex;justify-content:space-between;gap:12px;border:0;padding:3px 0;text-align:right}.stack td::before{content:attr(data-l);color:var(--mut);text-align:left;flex:none;max-width:45%}}
"""


def web_page(svgs):
    figs = "".join(f'<div class="fig"><b>{esc(v)}</b><span>{esc(t)}</span></div>' for v, t in C.FIGURES)
    index = "".join(
        f'<li><a href="#s{n}"><b>S{n}</b><span>{esc(NAMES[n])}<small>{esc(C.NOTES[n][0])}</small></span></a></li>'
        for n in range(1, LAST + 1))
    sections = []
    for n, _, slug, name in SHEETS[1:]:
        if n == REQ:
            continue
        sections.append(f"""
<section class="sheet band" id="s{n}"><div class="wrap">
<h2><span class="sn">S{n}</span><span>{esc(C.NOTES[n][0])}</span></h2>
<div class="sgrid"><div class="paper dwg">{inline(svgs[n])}</div>
<aside class="notes"><p class="sname">{esc(name)}</p>{notes_html(n)}</aside></div>
</div></section>""")
    req = f"""
<section class="sheet band" id="s{REQ}"><div class="wrap">
<h2><span class="sn">S{REQ}</span><span>{esc(C.NOTES[REQ][0])}</span></h2>
<div class="paper dwg">{inline(svgs[REQ])}</div>
<div class="scroll" style="margin-top:18px"><table class="stack"><thead><tr><th>From the HUNCH prompt</th><th>Our design</th><th>How we prove it at CDR</th><th>Coverage</th></tr></thead>
<tbody>{req_rows()}</tbody></table></div>
</div></section>"""
    last = f"""
<section class="sheet band" id="s{LAST}"><div class="wrap">
<h2><span class="sn">S{LAST}</span><span>{esc(C.NOTES[LAST][0])}</span></h2>
<div class="two"><div>
<h3>Values the drawings use that the check doesn't give <span class="pill">proposed</span></h3>
<div class="scroll"><table class="stack"><thead><tr><th>Item</th><th>Value used in the drawings</th><th>Sheet</th></tr></thead>
<tbody>{confirm_rows()}</tbody></table></div></div>
<div><h3>Sources</h3>{sources_html()}<p class="cap">{esc(C.NOT_SEEN)}</p>
<h3 style="margin-top:24px">Reading the drawings</h3>{KEY_HTML}</div></div>
</div></section>"""
    search = ("A numbered engineering drawing set for a 1:12 lunar cargo rover built for a student design program: "
              "system block diagram, power, pin map, motor and servo schematics, mechanical views, loading and "
              "tipping analysis, a weight-shift slide, docking interlock, mission states and a requirement check. Sheets sit on white "
              "paper under a sky-blue header with key figures, like a printed CDR drawing package or wiring "
              "diagram set.")
    return f"""<title>L.I.F.T. schematic set</title>
<meta name="claude:search" content="{esc(search)}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Outfit:wght@600&display=swap" rel="stylesheet">
<style>{WEB_CSS}
{scoped_style('.dwg')}</style>
<header class="band hero"><div class="wrap">
<div class="top"><div>
<h1>Project L.I.F.T. schematic set</h1>
<p class="lede">{esc(C.SUMMARY)}</p>
<p class="by">{esc(C.PROGRAM)} · {esc(C.REV)} · from the team's Nov 16 design check · <a href="{PDF_NAME}" style="color:inherit">printable PDF</a></p>
</div>
<div class="figs">{figs}</div></div>
<div class="paper dwg">{inline(svgs[0])}</div>
</div></header>
<section class="band"><div class="wrap">
<h2><span>Fourteen sheets, from wiring to the requirement check</span></h2>
<ol class="index">{index}</ol>
</div></section>
{''.join(sections)}
{req}
{last}
<footer class="band foot"><div class="wrap">
<p>{esc(C.TEAM)}</p>
<p>{esc(C.CREDIT)}</p>
<p>{esc(C.SOURCE)}. Values marked proposed, or drawn in dashed boxes, are not in the check.</p>
</div></footer>
"""


# ------------------------------------------------------------------ print pages
PRINT_CSS = r"""
@page{size:11in 8.5in;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:Inter,'Liberation Sans',Arial,sans-serif;color:#10223a;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#fff}
.page{width:11in;height:8.5in;padding:.35in .4in .32in;display:grid;grid-template-rows:auto minmax(0,1fr) auto;gap:.14in;break-after:page;overflow:hidden}
.page:last-child{break-after:auto}
.ph{display:flex;align-items:baseline;gap:.16in;border-bottom:2px solid #10223a;padding-bottom:.07in}
.ph .sn{font:700 17pt/1 'Inter Display',Inter,sans-serif;border:1.5pt solid #10223a;border-radius:3px;padding:.03in .07in}
.ph h2{font:600 15pt/1.15 'Inter Display',Inter,sans-serif;margin:0;letter-spacing:-.01em}
.pb{display:grid;grid-template-columns:minmax(0,1fr) 2.3in;gap:.25in;min-height:0}
.dw{min-height:0;border:1px solid #c9d0d9;border-radius:4px;padding:.06in;display:flex}
.dw svg{width:100%;height:100%;display:block}
.nt{font-size:8.8pt;line-height:1.42;min-height:0}
.nt p{margin:0 0 .1in}
.nt .sname{font-weight:600;font-size:9.5pt;margin-bottom:.08in}
code{font:8pt 'JetBrains Mono',monospace}
.tb{display:grid;grid-template-columns:2.3fr 2.6fr 1fr 1.25fr;border:1.5pt solid #10223a;font-size:7.2pt;line-height:1.3}
.tb>div{padding:.04in .08in;border-left:1px solid #10223a}
.tb>div:nth-child(4n+1){border-left:0}
.tb .r2{border-top:1px solid #10223a}
.tb b{font-size:9pt}
.tb .big{font:700 12pt/1.1 'Inter Display',Inter,sans-serif}
.tb .s2{grid-column:span 2}
.cover h1{font:700 30pt/1.05 'Inter Display',Inter,sans-serif;margin:0 0 .08in;letter-spacing:-.02em}
.cover .lede{font-size:11pt;margin:0 0 .05in;max-width:8.5in}
.cover .prog{font-size:9pt;color:#4b5b70;margin:0}
.cbody{display:grid;grid-template-rows:auto auto minmax(0,1fr);gap:.16in;min-height:0}
.band{background:#4fb3e8;color:#071f34;border-radius:6px;padding:.16in .2in}
.cfig{display:grid;grid-template-columns:repeat(6,1fr);gap:.16in}
.cfig b{display:block;font:700 15pt/1.1 'Inter Display',Inter,sans-serif;white-space:nowrap}
.cfig span{font-size:7.6pt;line-height:1.3;display:block}
.croute{border:1px solid #c9d0d9;border-radius:4px;padding:.04in;height:2.95in}
.croute svg{width:100%;height:100%;display:block}
.cidx{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(5,auto);grid-auto-flow:column;column-gap:.3in;align-content:start;font-size:8.4pt;line-height:1.3;margin:0;padding:0;list-style:none}
.cidx li{padding:.035in 0;border-bottom:1px solid #d5dde7;display:grid;grid-template-columns:.4in 1fr}
.cidx b{font-weight:700}
.cidx small{display:block;color:#4b5b70;font-size:7.6pt}
table{border-collapse:collapse;width:100%;font-size:7.9pt;line-height:1.28}
th{text-align:left;border-bottom:1.5pt solid #10223a;padding:.03in .06in .03in 0;font-size:7.6pt}
td{border-bottom:1px solid #d5dde7;padding:.028in .06in .028in 0;vertical-align:top}
.cov{font-weight:700;white-space:nowrap}.cov.ok{color:#2e7d32}.cov.part{color:#8a5d00}.cov.gap{color:#c62828}
.rq{display:grid;grid-template-rows:auto minmax(0,1fr);gap:.1in;min-height:0}
.tally svg{width:100%;height:auto;display:block}
.two{display:grid;grid-template-columns:1.35fr 1fr;gap:.3in;min-height:0;font-size:8.6pt}
.two h3{font-size:10pt;margin:0 0 .06in}
.src{padding-left:1em;margin:0;font-size:8pt;line-height:1.35}
.src li{margin-bottom:.05in;overflow-wrap:anywhere}
.src a{color:#0b5cad;text-decoration:none}
.small{font-size:7.8pt;color:#4b5b70;margin:.06in 0 0}
.tag{display:inline-block;border:1px solid #e8710a;color:#a04000;background:#fff4e5;border-radius:99px;padding:0 .06in;font-size:7.4pt;font-weight:400}
"""


def title_block(n):
    sheet = "Cover" if n == 0 else f"S{n} of S{LAST}"
    name = "Mission route and sheet index" if n == 0 else NAMES[n]
    return f"""<div class="tb">
<div><b>{esc(C.PROJECT)}</b> · 1:12 cargo transport rover<br>{esc(C.PROGRAM)}</div>
<div><b>{esc(name)}</b><br>{esc(C.SOURCE)}</div>
<div><span class="big">{sheet}</span></div>
<div>{esc(C.REV)}<br>Units: inches unless marked</div>
<div class="r2 s2">{esc(C.TEAM)}</div>
<div class="r2 s2">{esc(C.CREDIT)}</div>
</div>"""


def print_page(svgs):
    pages = []
    figs = "".join(f"<div><b>{esc(v)}</b><span>{esc(t)}</span></div>" for v, t in C.FIGURES)
    idx = "".join(f"<li><b>S{n}</b><span>{esc(NAMES[n])}</span></li>" for n in range(1, LAST + 1))
    pages.append(f"""<section class="page cover">
<div><h1>Project L.I.F.T. schematic set</h1><p class="lede">{esc(C.SUMMARY)}</p>
<p class="prog">{esc(C.PROGRAM)}</p></div>
<div class="cbody">
<div class="band"><div class="cfig">{figs}</div></div>
<div class="croute dwg">{inline(svgs[0])}</div>
<ol class="cidx">{idx}</ol>
</div>
{title_block(0)}
</section>""")
    for n, _, slug, name in SHEETS[1:REQ]:
        pages.append(f"""<section class="page">
<div class="ph"><span class="sn">S{n}</span><h2>{esc(C.NOTES[n][0])}</h2></div>
<div class="pb"><div class="dw dwg">{inline(svgs[n])}</div>
<div class="nt"><p class="sname">{esc(name)}</p>{notes_html(n)}</div></div>
{title_block(n)}
</section>""")
    pages.append(f"""<section class="page">
<div class="ph"><span class="sn">S{REQ}</span><h2>{esc(C.NOTES[REQ][0])}</h2></div>
<div class="rq"><div class="tally dwg">{inline(svgs[REQ])}</div>
<table><thead><tr><th style="width:27%">From the HUNCH prompt</th><th style="width:33%">Our design</th><th>How we prove it at CDR</th><th>Coverage</th></tr></thead>
<tbody>{req_rows(False)}</tbody></table></div>
{title_block(REQ)}
</section>""")
    pages.append(f"""<section class="page">
<div class="ph"><span class="sn">S{LAST}</span><h2>{esc(C.NOTES[LAST][0])}</h2></div>
<div class="two"><div><h3>Values the drawings use that the check doesn't give <span class="tag">proposed</span></h3>
<table><thead><tr><th style="width:24%">Item</th><th>Value used in the drawings</th><th style="width:13%">Sheet</th></tr></thead>
<tbody>{confirm_rows(False)}</tbody></table></div>
<div><h3>Sources</h3>{sources_html()}<p class="small">{esc(C.NOT_SEEN)}</p>
<p class="small">PNG and SVG copies of every drawing are in the images and figures folders.</p>
<h3 style="margin-top:.2in">Reading the drawings</h3>{KEY_HTML}</div></div>
{title_block(LAST)}
</section>""")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Project L.I.F.T. schematic set (print)</title>
<style>{PRINT_CSS}
{scoped_style('.dwg')}</style></head>
<body>
{''.join(pages)}
</body></html>
"""


def main():
    make_png = "--no-png" not in sys.argv
    svgs = build_figures(make_png)
    with open(os.path.join(ROOT, "index.html"), "w") as fh:
        fh.write(web_page(svgs))
    ppath = os.path.join(ROOT, "print.html")
    with open(ppath, "w") as fh:
        fh.write(print_page(svgs))
    pdf = os.path.join(ROOT, PDF_NAME)
    subprocess.run([chrome(), "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "file://" + ppath], capture_output=True, timeout=180)
    print("built", ", ".join(sorted(os.listdir(ROOT))))


if __name__ == "__main__":
    main()
