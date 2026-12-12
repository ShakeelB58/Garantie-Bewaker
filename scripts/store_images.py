"""Maakt de winkelafbeeldingen voor de App Store en Google Play.

Invoer: de ruwe schermafbeeldingen uit mobile/screenshots/raw/ (gemaakt door
de workflow "Schermafbeeldingen"). Uitvoer: docs/winkel/.

Gebruik (vanuit de hoofdmap):  python3 scripts/store_images.py
Vereist: Python 3 met Playwright (Chromium) en Pillow.

Ontwerp (december 2026): lichte achtergrond, klein label boven een grote kop
met één woordgroep in blauwgroen, een grote telefoon die onderaan uit beeld
loopt en per scherm één zwevende kaart die de kern laat zien.
"""

import pathlib
import shutil

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "mobile" / "screenshots" / "raw"
FONTS = ROOT / "mobile" / "assets" / "fonts"
OUT = ROOT / "docs" / "winkel"
ICON = ROOT / "mobile/ios/Runner/Assets.xcassets/AppIcon.appiconset/Icon-App-1024x1024@1x.png"

NAVY = "#0F2A44"
TEAL = "#0B7A75"
MUTED = "#4A5B6E"

# Per scherm: bestandsnaam, ruwe afbeelding (map/naam), label, kop (met [accent]), onderregel,
# zwevende kaart (soort, inhoud).
SCREENS = [
    ("1-home", "{d}/1-home", "", "Al je bonnen en garanties [op één plek]", "",
     ("pills", ["Gratis", "Geen account", "Geen reclame"])),
    ("2-scannen", "{d}/2-scannen", "Scannen", "Scan je bon [in een paar seconden]",
     "Of importeer een PDF-factuur, ook vanuit je mail.",
     ("card", ("📄", "PDF-factuur", "importeren uit je mail of Bestanden", "left", 1150))),
    ("3-controleren", "{d}/3-controleren", "Herkenning", "Winkel, datum en prijs [vanzelf ingevuld]",
     "Op je eigen telefoon. Jij controleert alles.",
     ("recognised", ("✨ Herkend", ["Elektro Noord", "19 okt 2026", "€ 149,00"]))),
    ("4-garantie", "preview/formulier-garantie", "Garantie", "Garantie kiezen [met één tik]",
     "1, 2, 3 of 5 jaar vanaf je aankoopdatum.",
     ("card", ("✓", "2 jaar garantie", "tot 19 oktober 2028", "right", 1430))),
    ("5-product", "{d}/4-product", "Alles bij elkaar", "Bon, garantie en IMEI [altijd bij de hand]",
     "Model- en serienummer kopiëren met één tik.",
     ("card", ("📋", "Gekopieerd", "Serienummer of IMEI", "left", 1660))),
    ("6-herinneringen", "{d}/5-herinneringen", "Herinneringen", "Een seintje [vóór je garantie afloopt]",
     "Op de datum die jij kiest.",
     ("notification", ("Herinnering: Smartphone Nova 9",
                       "Je garantie-einddatum is 8 september 2028. Controleer je aankoopbewijs."))),
    ("7-privacy", "preview/welkom", "Privacy", "Geen account. [Geen reclame.]",
     "Je bonnen blijven op je eigen telefoon.",
     ("checklist", ["Geen account nodig", "Geen eigen server", "Herkenning op je telefoon",
                    "Reservekopie in eigen hand"])),
]

SCREENS_EN = [
    ("1-home", "{d}/1-home", "", "All your receipts and warranties [in one place]", "",
     ("pills", ["Free", "No account", "No ads"])),
    ("2-scannen", "{d}/2-scannen", "Scanning", "Scan your receipt [in seconds]",
     "Or import a PDF invoice, even from your email.",
     ("card", ("📄", "PDF invoice", "import from your email or Files", "left", 1150))),
    ("3-controleren", "{d}/3-controleren", "Recognition", "Store, date and price [filled in for you]",
     "On your own phone. You check everything.",
     ("recognised", ("✨ Recognised", ["North Electric", "19 Oct 2026", "€149.00"]))),
    ("4-garantie", "preview/formulier-garantie", "Warranty", "Pick your warranty [in one tap]",
     "1, 2, 3 or 5 years from your purchase date.",
     ("card", ("✓", "2-year warranty", "until 19 October 2028", "right", 1430))),
    ("5-product", "{d}/4-product", "All together", "Receipt, warranty, IMEI: [all at hand]",
     "Copy model and serial numbers in one tap.",
     ("card", ("📋", "Copied", "Serial number or IMEI", "left", 1660))),
    ("6-herinneringen", "{d}/5-herinneringen", "Reminders", "A nudge [before your warranty ends]",
     "On the date you choose.",
     ("notification", ("Reminder: Smartphone Nova 9",
                       "Your warranty end date is 8 September 2028. Check your proof of purchase."))),
    ("7-privacy", "preview/welkom", "Privacy", "No account. [No ads.]",
     "Your receipts stay on your own phone.",
     ("checklist", ["No account needed", "No server of our own", "Recognition on your phone",
                    "Backups in your own hands"])),
]

FEATURE = {
    "": ("Bonnen en garanties [veilig op je telefoon]",
         ["Gratis", "Geen account", "Geen reclame"]),
    "-en": ("Receipts and warranties [safe on your phone]",
            ["Free", "No account", "No ads"]),
}

# k = schaal t.o.v. de iPhone-maat (1320 breed). phone = schermbreedte, top = bovenkant telefoon.
DEVICES = {
    "ios": dict(w=1320, h=2868, k=1.0, phone=980, top=760, radius=150, bezel=24),
    "android": dict(w=1080, h=1920, k=0.818, phone=690, top=530, radius=80, bezel=18),
}

CSS = f"""
@font-face {{ font-family: Poppins; font-weight: 400; src: url('{(FONTS / 'Poppins-Regular.ttf').as_uri()}'); }}
@font-face {{ font-family: Poppins; font-weight: 500; src: url('{(FONTS / 'Poppins-Medium.ttf').as_uri()}'); }}
@font-face {{ font-family: Poppins; font-weight: 600; src: url('{(FONTS / 'Poppins-SemiBold.ttf').as_uri()}'); }}
@font-face {{ font-family: Poppins; font-weight: 700; src: url('{(FONTS / 'Poppins-Bold.ttf').as_uri()}'); }}
* {{ margin: 0; box-sizing: border-box; }}
body {{ font-family: Poppins, 'Noto Color Emoji', sans-serif; position: relative; overflow: hidden;
  background: linear-gradient(175deg, #F6F8FA 0%, #EAF5F3 60%, #D6EFEC 100%); color: {NAVY}; }}
.blob {{ position: absolute; border-radius: 50%; background: {TEAL}; }}
h1 {{ text-wrap: balance; font-weight: 700; color: {NAVY}; }}
h1 em {{ font-style: normal; color: {TEAL}; }}
.kick {{ font-weight: 600; color: {TEAL}; text-transform: uppercase; }}
.sub {{ text-wrap: balance; font-weight: 500; color: {MUTED}; }}
.phone {{ position: absolute; background: #0D1822; box-shadow: 0 60px 120px rgba(15,42,68,.28),
  inset 0 0 0 3px #2A3947; }}
.screen {{ position: relative; overflow: hidden; background: #fff; }}
.screen img {{ display: block; width: 100%; }}
.float {{ position: absolute; background: #fff; box-shadow: 0 30px 70px rgba(15,42,68,.20); }}
"""


def status_bar(scale: float, dark: bool, android: bool) -> str:
    color = "#FFFFFF" if dark else NAVY
    if not android:
        h = 62 * scale
        island = (f'<div style="position:absolute;left:50%;top:{11*scale}px;width:{124*scale}px;'
                  f'height:{36*scale}px;margin-left:{-62*scale}px;border-radius:{18*scale}px;'
                  'background:#000"></div>')
        time_style = f"left:{50*scale}px;font-size:{17*scale}px;font-weight:600"
        icons_x, icon_h = f"right:{36*scale}px", 13 * scale
    else:
        h = 28 * scale
        island = (f'<div style="position:absolute;left:50%;top:{7*scale}px;width:{14*scale}px;'
                  f'height:{14*scale}px;margin-left:{-7*scale}px;border-radius:50%;background:#000"></div>')
        time_style = f"left:{34*scale}px;font-size:{13*scale}px;font-weight:500"
        icons_x, icon_h = f"right:{30*scale}px", 11 * scale
    icons = f"""<svg style="position:absolute;{icons_x};top:50%;transform:translateY(-50%)" height="{icon_h}" viewBox="0 0 76 14"><g fill="{color}">
<rect x="0" y="9" width="3.5" height="5" rx="1"/><rect x="5.5" y="6.5" width="3.5" height="7.5" rx="1"/>
<rect x="11" y="4" width="3.5" height="10" rx="1"/><rect x="16.5" y="1" width="3.5" height="13" rx="1"/>
<path d="M33 4.2a11 11 0 0 1 15 0l-1.6 1.7a8.6 8.6 0 0 0-11.8 0z"/><path d="M36 7.4a6.6 6.6 0 0 1 9 0l-1.6 1.7a4.3 4.3 0 0 0-5.8 0z"/>
<circle cx="40.5" cy="12" r="1.8"/><rect x="52" y="1.5" width="21" height="11" rx="3" fill="none" stroke="{color}" stroke-width="1.4" opacity=".5"/>
<rect x="54" y="3.5" width="15" height="7" rx="1.5"/><rect x="74" y="5" width="1.8" height="4" rx=".9" opacity=".5"/></g></svg>"""
    return (f'<div style="position:absolute;left:0;top:0;right:0;height:{h}px;color:{color}">{island}'
            f'<div style="position:absolute;{time_style};top:50%;transform:translateY(-50%)">9:41</div>{icons}</div>')


def accent(text: str) -> str:
    return text.replace("[", "<em>").replace("]", "</em>")


def floating(kind: str, data, d: dict, phone_left: float, phone_w: float) -> str:
    k = d["k"]
    r = 40 * k
    if kind == "pills":
        return ""
    if kind == "pills-head":
        items = "".join(
            f'<div class="float" style="position:relative;display:inline-flex;align-items:center;gap:{14*k}px;'
            f'padding:{22*k}px {40*k}px;border-radius:{60*k}px;font-weight:600;font-size:{44*k}px;color:{TEAL}">'
            f'<span style="color:{TEAL}">✓</span>{t}</div>' for t in data)
        return (f'<div style="position:absolute;left:0;right:0;bottom:{150*k}px;display:flex;justify-content:center;'
                f'gap:{22*k}px;flex-wrap:wrap;padding:0 {60*k}px">{items}</div>')
    if kind == "card":
        icon, title, sub, side, y = data
        rot = -2 if side == "left" else 2
        return (f'<div class="float" style="{side}:{60*k}px;top:{d["top"] + y*k*0.95}px;width:{560*k}px;padding:{34*k}px {38*k}px;'
                f'border-radius:{r}px;display:flex;gap:{26*k}px;align-items:center;transform:rotate({rot}deg)">'
                f'<div style="flex:none;width:{96*k}px;height:{96*k}px;border-radius:{26*k}px;background:#CDEFEC;'
                f'display:flex;align-items:center;justify-content:center;font-size:{50*k}px;color:{TEAL};font-weight:700">{icon}</div>'
                f'<div><div style="font-weight:700;font-size:{44*k}px;line-height:1.2">{title}</div>'
                f'<div style="font-weight:500;font-size:{34*k}px;color:{MUTED};line-height:1.3;margin-top:{6*k}px">{sub}</div></div></div>')
    if kind == "recognised":
        head, rows = data
        lines = "".join(
            f'<div style="display:flex;align-items:center;gap:{18*k}px;padding:{14*k}px 0;'
            f'border-top:{2*k}px solid #EDF1F4;font-size:{40*k}px;font-weight:600">'
            f'<span style="color:{TEAL}">✓</span>{t}</div>' for t in rows)
        return (f'<div class="float" style="right:{60*k}px;top:{d["top"] + 1250*k*0.95}px;width:{500*k}px;padding:{32*k}px {40*k}px {20*k}px;'
                f'border-radius:{r}px;transform:rotate(2deg)">'
                f'<div style="font-weight:700;font-size:{42*k}px;color:{TEAL};margin-bottom:{12*k}px">{head}</div>{lines}</div>')
    if kind == "notification":
        title, body = data
        return (f'<div class="float" style="left:{70*k}px;right:{70*k}px;top:{d["top"] + 260*k}px;padding:{30*k}px {36*k}px;'
                f'border-radius:{48*k}px;display:flex;gap:{28*k}px;background:rgba(255,255,255,.97)">'
                f'<img src="{ICON.as_uri()}" style="flex:none;width:{96*k}px;height:{96*k}px;border-radius:{22*k}px">'
                f'<div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:{32*k}px;'
                f'color:{MUTED};font-weight:500"><span>BONVRIJ</span><span>{"now" if title.startswith("Reminder") else "nu"}</span></div>'
                f'<div style="font-weight:700;font-size:{40*k}px;line-height:1.25;margin-top:{4*k}px">{title}</div>'
                f'<div style="font-weight:400;font-size:{36*k}px;line-height:1.35;color:{NAVY}">{body}</div></div></div>')
    if kind == "checklist":
        rows = "".join(
            f'<div style="display:flex;align-items:center;gap:{22*k}px;padding:{16*k}px 0;font-size:{42*k}px;font-weight:600">'
            f'<span style="flex:none;width:{58*k}px;height:{58*k}px;border-radius:50%;background:{TEAL};color:#fff;'
            f'display:flex;align-items:center;justify-content:center;font-size:{32*k}px">✓</span>{t}</div>' for t in data)
        return (f'<div class="float" style="left:{90*k}px;right:{90*k}px;top:{d["top"] + 1060*k}px;padding:{30*k}px {48*k}px;'
                f'border-radius:{r}px">{rows}</div>')
    return ""


def screen_page(kind: str, entry, lang: str) -> str:
    name, raw_name, kick, title, sub, (fkind, fdata) = entry
    d = DEVICES[kind]
    k = d["k"]
    raw = RAW / (raw_name.replace("{d}", f"{kind}{lang}").replace("preview", f"preview{lang}") + ".png")
    from PIL import Image
    with Image.open(raw) as im:
        raw_w, raw_h = im.size
    android = kind == "android"
    density = 2.625 if android else 3
    scale = d["phone"] / raw_w * density
    dark = name == "2-scannen"
    outer_w = d["phone"] + 2 * d["bezel"]
    left = (d["w"] - outer_w) / 2
    hero = fkind == "pills"
    head_top = 150 * k
    logo = ""
    if hero:
        logo = (f'<div style="display:flex;align-items:center;justify-content:center;gap:{24*k}px;margin-bottom:{40*k}px">'
                f'<img src="{ICON.as_uri()}" style="width:{110*k}px;height:{110*k}px;border-radius:{26*k}px;'
                f'box-shadow:0 12px 30px rgba(15,42,68,.18)"><span style="font-weight:700;font-size:{78*k}px;letter-spacing:-1px">'
                f'Bon<span style="color:{TEAL}">vrij</span></span></div>')
    kicker = f'<div class="kick" style="font-size:{38*k}px;letter-spacing:{5*k}px;margin-bottom:{24*k}px">{kick}</div>' if kick else ""
    subline = f'<div class="sub" style="font-size:{46*k}px;line-height:1.35;margin-top:{26*k}px">{sub}</div>' if sub else ""
    title_size = (100 if hero else 108) * k
    if hero:
        subline = ('<div style="display:flex;justify-content:center;gap:%spx;margin-top:%spx">' % (18*k, 40*k)
                   + "".join(f'<span style="background:#fff;border-radius:{60*k}px;padding:{18*k}px {34*k}px;'
                             f'font-weight:600;font-size:{40*k}px;color:{TEAL};box-shadow:0 10px 26px rgba(15,42,68,.10)">✓ {t}</span>'
                             for t in fdata) + '</div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body {{ width:{d['w']}px; height:{d['h']}px; }}
</style></head><body>
<div class="blob" style="width:{900*k}px;height:{900*k}px;right:{-380*k}px;top:{-300*k}px;opacity:.07"></div>
<div class="blob" style="width:{700*k}px;height:{700*k}px;left:{-320*k}px;top:{d['h']*0.55}px;opacity:.06"></div>
<div style="position:absolute;left:{80*k}px;right:{80*k}px;top:{head_top}px;text-align:center">
{logo}{kicker}<h1 style="font-size:{title_size}px;line-height:1.1;letter-spacing:{-1.5*k}px">{accent(title)}</h1>{subline}</div>
<div class="phone" style="left:{left}px;top:{d['top'] + (200*k if hero else 0)}px;width:{outer_w}px;padding:{d['bezel']}px;border-radius:{d['radius']+d['bezel']}px">
<div class="screen" style="border-radius:{d['radius']}px"><img src="{raw.as_uri()}">{status_bar(scale, dark, android)}</div></div>
{floating(fkind, fdata, d, left, outer_w)}
</body></html>"""


def feature_page(lang: str = "") -> str:
    title, pills = FEATURE[lang]
    pill_html = "".join(
        f'<span style="background:#fff;border-radius:30px;padding:8px 16px;font-weight:600;font-size:17px;color:{TEAL};'
        f'box-shadow:0 6px 18px rgba(15,42,68,.10)">✓ {p}</span>' for p in pills)
    phone = lambda src, x, y, rot: (  # noqa: E731
        f'<div class="phone" style="left:{x}px;top:{y}px;width:250px;padding:9px;border-radius:44px;transform:rotate({rot}deg)">'
        f'<div class="screen" style="border-radius:36px"><img src="{src.as_uri()}"></div></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body {{ width:1024px; height:500px; }}
</style></head><body>
<div class="blob" style="width:520px;height:520px;right:-120px;top:-200px;opacity:.08"></div>
<div style="position:absolute;left:64px;top:66px;display:flex;align-items:center;gap:18px">
<img src="{ICON.as_uri()}" style="width:76px;height:76px;border-radius:18px;box-shadow:0 8px 22px rgba(15,42,68,.18)">
<span style="font-weight:700;font-size:48px;letter-spacing:-1px">Bon<span style="color:{TEAL}">vrij</span></span></div>
<h1 style="position:absolute;left:64px;top:176px;width:500px;font-size:44px;line-height:1.12;letter-spacing:-1px">{accent(title)}</h1>
<div style="position:absolute;left:64px;top:372px;display:flex;gap:12px">{pill_html}</div>
{phone(RAW / f'ios{lang}' / '3-controleren.png', 590, 70, -7)}
{phone(RAW / f'ios{lang}' / '1-home.png', 770, 40, 5)}
</body></html>"""


def main() -> None:
    for sub in ("ios", "ios-6.3", "android", "google-play", "ios-en", "ios-6.3-en", "android-en"):
        if (OUT / sub).exists():
            shutil.rmtree(OUT / sub)
    tmp = OUT / ".tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()

        def render(html: str, path: pathlib.Path, w: int, h: int) -> None:
            page = browser.new_page(viewport={"width": w, "height": h})
            src = tmp / (path.stem + ".html")
            src.write_text(html, encoding="utf-8")
            page.goto(src.as_uri())
            page.wait_for_load_state("networkidle")
            page.evaluate("document.fonts.ready")
            path.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(path))
            page.close()

        for lang, screens in (("", SCREENS), ("-en", SCREENS_EN)):
            if not (RAW / f"ios{lang}").exists():
                continue
            for kind in ("ios", "android"):
                d = DEVICES[kind]
                for entry in screens:
                    render(screen_page(kind, entry, lang), OUT / f"{kind}{lang}" / f"{entry[0]}.png", d["w"], d["h"])
            render(feature_page(lang), OUT / "google-play" / f"feature-graphic-1024x500{lang}.png", 1024, 500)
        browser.close()
    shutil.rmtree(tmp)

    from PIL import Image
    icon = Image.open(ICON).convert("RGB").resize((512, 512), Image.LANCZOS)
    icon.save(OUT / "google-play" / "icoon-512.png")
    # App Store Connect vraagt ook 6,3 inch: zelfde verhouding, kleiner.
    for lang in ("", "-en"):
        if not (OUT / f"ios{lang}").exists():
            continue
        (OUT / f"ios-6.3{lang}").mkdir(exist_ok=True)
        for png in sorted((OUT / f"ios{lang}").glob("*.png")):
            with Image.open(png) as im:
                im.convert("RGB").resize((1206, 2622), Image.LANCZOS).save(OUT / f"ios-6.3{lang}" / png.name)
    # Apple en Google accepteren geen doorzichtigheid: alles naar RGB.
    for png in sorted(OUT.rglob("*.png")):
        with Image.open(png) as im:
            im.convert("RGB").save(png)
            print(f"{png.relative_to(ROOT)}  {im.size[0]}x{im.size[1]}")


if __name__ == "__main__":
    main()
