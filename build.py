#!/usr/bin/env python3
"""Builds index.html and every demos/*/index.html from src/. Run: python3 build.py"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
PHOTO = "https://images.unsplash.com/photo-1714008384412-97137b26ab42?fm=jpg&q=72&w=1800&auto=format&fit=crop"
read = lambda n: (SRC / n).read_text(encoding="utf-8").strip()
NICHE = {
    "build": {
        "text": "text-builder.js", "credit": "Fotod: Unsplash", "takes": [1, 1, 1, 1, 1, 1],
        "og": "https://images.unsplash.com/photo-1731168273756-e02cae42265b?fm=jpg&q=70&w=1200&h=630&fit=crop",
        "lead": {"et": "Remont ja ehitus {}: värvimine, põrandad, vannitoad, köögid ja täisremont.",
                 "en": "Renovation and building {}: painting, flooring, bathrooms, kitchens and full renovations.",
                 "ru": "Ремонт и строительство {}: покраска, полы, ванные, кухни и ремонт под ключ."},
        "photos": [
            {"id": "photo-1731168273756-e02cae42265b", "alt": {"et": "Plaatija lõikab plaati", "en": "A tiler cutting a tile", "ru": "Плиточник режет плитку"}},
            {"id": "photo-1584622650111-993a426fbf0a", "alt": {"et": "Valmis vannituba", "en": "A finished bathroom", "ru": "Готовая ванная"}},
            {"id": "photo-1768839725085-829e6ac7ac26", "alt": {"et": "Seina krohvimine", "en": "Plastering a wall", "ru": "Штукатурка стены"}},
            {"id": "photo-1502005097973-6a7082348e28", "alt": {"et": "Valmis köök", "en": "A finished kitchen", "ru": "Готовая кухня"}},
            {"id": "photo-1599619585752-c3edb42a414c", "alt": {"et": "Värvirull ja värv", "en": "A paint roller and paint", "ru": "Валик и краска"}},
            {"id": "photo-1618832515490-e181c4794a45", "alt": {"et": "Köök remondi ajal", "en": "A kitchen during renovation", "ru": "Кухня во время ремонта"}},
            {"id": "photo-1505798577917-a65157d3320a", "alt": {"et": "Puidu saagimine", "en": "Cutting wood", "ru": "Распил дерева"}}],
    },
}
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
    first = (biz.get("photos") or [{"id": "photo-1746079074371-e28f14c76e37"}])[0]
    if first.get("src"):
        return first["src"] if first.get("raw") else first["src"] + "=w1800-h1200-k-no"
    return f"https://images.unsplash.com/{first['id']}?w=1800&q=72&auto=format&fit=crop"


def page(biz):
    n = NICHE.get(biz.get("niche"), {})
    if n:
        biz = {**biz, "takes": n["takes"]}
        if biz.get("stock"):  # sample photos that fit this client's trade
            n = {**n, "photos": biz.pop("stock")}
    for_client = biz.get("demo") == "for"
    no_form = bool(biz.get("demo"))
    lang = biz["lang"]
    form = '<form id="qf" novalidate>' if no_form else (
        '<form id="qf" name="quote" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>\n'
        '    <input type="hidden" name="form-name" value="quote"><p hidden><label>Leave empty <input name="bot-field"></label></p>')
    desc = (biz.get("lead") or {}).get(lang) or (n.get("lead") or LEAD)[lang].format(biz["city"][lang])
    out = read("template.html")
    for key, val in {
        "LANG": lang, "HTMLCLASS": ' class="light"' if biz.get("theme") == "light" else "", "P0": biz["paint"][0], "P1": biz["paint"][1], "P2": biz["paint"][2],
        "ON": on_colour(biz["paint"][0]), "TITLE": html.escape(("Ehitusfirma veebilehe näidis" if n else "Autopesula veebilehe näidis") if biz.get("demo") == "blank" else biz["name"] + (" – demo" if for_client else "")),
        "DESC": html.escape(desc), "SHORT": html.escape(biz["short"]),
        "ROBOTS": '\n<meta name="robots" content="noindex, nofollow">' if no_form else "",
        "PHOTO": html.escape(PHOTO), "HERO": html.escape(hero(biz) if biz.get("photos") or not n else f"https://images.unsplash.com/{n['photos'][0]['id']}?w=1800&q=72&auto=format&fit=crop"), "CAR": read("car.path"), "BODY": read("body.path"), "FORM": form,
        "TEXT": read("text.js") + ("\n" + read(n["text"]) + "\nconst STOCKX=" + json.dumps(n["photos"], ensure_ascii=False) + ";" if n else ""), "CREDIT": n.get("credit", "Fotod: Fine Automotive Detailing, Unsplash"),
        "OG": html.escape(biz["photos"][0]["src"] if biz.get("photos") and biz["photos"][0].get("raw") else n.get("og", "https://images.unsplash.com/photo-1714008384412-97137b26ab42?fm=jpg&q=70&w=1200&h=630&fit=crop")), "BIZ": json.dumps(biz, ensure_ascii=False).replace("</", "<\\/"),
    }.items():
        out = out.replace("{{" + key + "}}", val)
    if n:  # builder pages: no car photo if the hero fails, and no car-wash package rule in the job list
        for old, new in (("photo-1746079074371-e28f14c76e37?w=1800", n["photos"][0]["id"] + "?w=1800"),
                         ("if(i===2){pick.delete(0);pick.delete(1)}if(i<2){pick.delete(2)}", ""),
                         # stars filled to the real rating (4.5 shows four and a half)
                         ('$("rStars").innerHTML=STAR.repeat(5);', '{$("rStars").innerHTML=STAR.repeat(5);const m=`linear-gradient(90deg,#000 ${BIZ.rating*20}%,#0004 0)`;$("rStars").style.maskImage=m;$("rStars").style.webkitMaskImage=m}')):
            assert old in out
            out = out.replace(old, new)
    # per-client extras: other pages stay exactly as they were
    if biz.get("css"):
        out = out.replace("</style>", read(biz["css"]) + "\n</style>", 1)
    if biz.get("skipHolidays"):
        old = "const DAYS=[];for("
        test = "if(OPEN[d.getDay()])DAYS.push(d)"
        assert old in out and test in out
        out = out.replace(old, read("holidays.js") + "\n" + old).replace(test, "if(OPEN[d.getDay()]&&!holiday(d))DAYS.push(d)")
    return out + "\n"


clients = json.loads(read("clients.json"))
for path, biz in clients.items():
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page(biz), encoding="utf-8")
print(f"Built {len(clients)} pages")
