#!/usr/bin/env python3
"""Builds index.html and every demos/*/index.html from src/. Run: python3 build.py"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
PHOTO = "https://images.unsplash.com/photo-1714008384412-97137b26ab42?fm=jpg&q=72&w=1800&auto=format&fit=crop"
read = lambda n: (SRC / n).read_text(encoding="utf-8").strip()
LEAD = {
    "et": "Käsipesu, salongipuhastus, poleerimine ja keraamiline kaitse {}.",
    "en": "Hand wash, interior cleaning, polishing and ceramic coating {}.",
    "ru": "Ручная мойка, химчистка салона, полировка и керамика {}.",
}


def on_colour(hexa):
    """White or dark text, whichever is easier to read on the paint colour."""
    ch = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in ch]
    lum = .2126 * r + .7152 * g + .0722 * b
    return "#ffffff" if 1.05 / (lum + .05) >= 4.5 else "#171818"


def hero(biz):
    first = (biz.get("photos") or [{"id": "photo-1746079074371-e28f14c76e37"}])[0]["id"]
    return f"https://images.unsplash.com/{first}?w=1800&q=72&auto=format&fit=crop"


def page(biz):
    for_client = biz.get("demo") == "for"
    no_form = biz.get("demo") in ("for", "blank")
    lang = biz["lang"]
    form = '<form id="qf" novalidate>' if no_form else (
        '<form id="qf" name="quote" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>\n'
        '    <input type="hidden" name="form-name" value="quote"><p hidden><label>Leave empty <input name="bot-field"></label></p>')
    desc = (biz.get("lead") or {}).get(lang) or LEAD[lang].format(biz["city"][lang])
    out = read("template.html")
    for key, val in {
        "LANG": lang, "P0": biz["paint"][0], "P1": biz["paint"][1], "P2": biz["paint"][2],
        "ON": on_colour(biz["paint"][0]), "TITLE": html.escape("Autopesula veebilehe näidis" if biz.get("demo") == "blank" else biz["name"] + (" – demo" if for_client else "")),
        "DESC": html.escape(desc), "SHORT": html.escape(biz["short"]),
        "ROBOTS": '\n<meta name="robots" content="noindex, nofollow">' if no_form else "",
        "PHOTO": html.escape(PHOTO), "HERO": html.escape(hero(biz)), "CAR": read("car.path"), "BODY": read("body.path"), "FORM": form,
        "TEXT": read("text.js"), "BIZ": json.dumps(biz, ensure_ascii=False).replace("</", "<\\/"),
    }.items():
        out = out.replace("{{" + key + "}}", val)
    return out + "\n"


clients = json.loads(read("clients.json"))
for path, biz in clients.items():
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page(biz), encoding="utf-8")
print(f"Built {len(clients)} pages")
