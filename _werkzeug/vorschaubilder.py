# -*- coding: utf-8 -*-
"""Vorschaubilder (1200 x 630) für geteilte Links, z. B. in WhatsApp.
Aufruf: python _werkzeug/vorschaubilder.py .   → schreibt nach design/vorschau/
Die Kerzenfotos bleiben unverändert, sie werden nur verkleinert auf eine Karte gesetzt."""
import io, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont

ROOT = sys.argv[1]
B, H = 1200, 630
DUNKEL, GOLD, GRAU = (46, 36, 33), (176, 122, 44), (104, 92, 86)

BILDER = {  # Datei: (Foto, Zeile 1, Zeile 2, Unterzeile)
    "start": ("taufkerzen-blau-kreuz-lebensbaum", "Personalisierte", "Kerzen", "Von Hand gemacht in Balingen"),
    "taufkerzen": ("taufkerzen-rosa-maedchen", "Taufkerzen", "mit Namen und Datum", "Von Hand gemacht in Balingen"),
    "kommunion-konfirmation": ("kommunionkerze-holy-communion", "Kommunion und", "Konfirmation", "Kerzen mit Namen und Datum"),
    "hochzeitskerzen": ("hochzeitskerze-blaetterkranz", "Hochzeitskerzen", "mit euren Namen", "Von Hand gemacht in Balingen"),
    "trauerkerzen": ("trauerkerze-fuer-immer-in-unserem-herzen", "Trauer- und", "Gedenkkerzen", "Behutsam von Hand gestaltet"),
    "geburtstagskerzen": ("geburtstagskerzen-jubilaeum", "Geburtstag", "und Jubiläum", "Kerzen mit Namen und Zahl"),
    "schulanfangskerzen": ("schulanfangskerze-abc-schultueten", "Kerzen zum", "Schulanfang", "Mit Namen und Datum"),
    "dekokerzen": ("formkerzen-creme-gedreht", "Deko- und", "Formkerzen", "Handgegossen in Balingen"),
    "sammelbestellung": ("kommunionkerze-regenbogen-kreuz", "Kerzen für Gruppen", "und Gemeinden", "Sammelbestellung in Balingen"),
    "ratgeber": ("taufkerzen-blau-kreuz-lebensbaum", "Ratgeber rund", "um die Kerze", "Bedeutung, Symbole, Ablauf"),
    "ratgeber-kommunionkerze-bedeutung": ("kommunionkerze-holy-communion", "Die Kommunionkerze:", "Bedeutung und Symbole", "Ratgeber der Kerzenküche"),
    "ratgeber-hochzeitskerze-bedeutung": ("hochzeitskerze-blaetterkranz-quer", "Die Hochzeitskerze:", "Bedeutung und Ablauf", "Ratgeber der Kerzenküche"),
    "ratgeber-gedenkkerze-bedeutung": ("trauerkerze-fuer-immer-in-unserem-herzen-quer", "Die Gedenkkerze:", "ein Licht zur Erinnerung", "Ratgeber der Kerzenküche"),
    "galerie": ("kommunionkerze-rosen-blau", "Galerie", "unserer Kerzen", "Von Hand gemacht in Balingen"),
    "ratgeber-taufkerze-wer-kauft": ("taufkerzen-blau-kreuz-lebensbaum", "Wer kauft die", "Taufkerze?", "Ratgeber der Kerzenküche"),
    "ratgeber-taufkerze-bedeutung": ("taufkerze-rosa-herz-schmetterling", "Die Taufkerze:", "Bedeutung und Ablauf", "Ratgeber der Kerzenküche"),
    "ratgeber-taufkerze-symbole": ("taufkerze-blaue-rosen-sonne-fische", "Symbole auf der", "Taufkerze", "Ratgeber der Kerzenküche"),
}


def schrift(datei, groesse, gewicht):
    f = TTFont(os.path.join(ROOT, "fonts", datei)); f.flavor = None
    puffer = io.BytesIO(); f.save(puffer); puffer.seek(0)
    s = ImageFont.truetype(puffer, groesse)
    try:
        s.set_variation_by_axes([gewicht])
    except Exception:
        pass
    return s


def text(d, x, y, zeile, serif, sans, farbe):
    """Schreibt eine Zeile; das &-Zeichen kommt wie auf der Website aus der schlichten Schrift."""
    for teil in zeile.replace("&", "\0&\0").split("\0"):
        if not teil:
            continue
        s = sans if teil == "&" else serif
        d.text((x, y), teil, font=s, fill=farbe, anchor="ls")
        x += d.textlength(teil, font=s)


def bild(name, foto, z1, z2, unter):
    im = Image.new("RGB", (B, H), (251, 248, 243))
    # warmer Lichtschein rechts, wie auf der Website
    schein = Image.new("L", (B, H), 0)
    ImageDraw.Draw(schein).ellipse((560, -120, 1380, 700), fill=95)
    schein = schein.filter(ImageFilter.GaussianBlur(160))
    im.paste(Image.new("RGB", (B, H), (244, 215, 172)), (0, 0), schein)
    # Foto als Karte mit runden Ecken und weichem Schatten
    k = 500
    f = Image.open(os.path.join(ROOT, "galerie", "bilder", foto + ".jpg")).convert("RGB")
    w, h = f.size
    if abs(w - h) > 0.22 * max(w, h):   # kein Quadrat: ganz zeigen, Rand in der Farbe der Fotoecke
        karte = Image.new("RGB", (k, k), f.getpixel((4, 4)))
        f.thumbnail((k, k), Image.LANCZOS)
        karte.paste(f, ((k - f.width) // 2, (k - f.height) // 2)); f = karte
    else:
        s = min(w, h)
        f = f.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((k, k), Image.LANCZOS)
    maske = Image.new("L", (k, k), 0); ImageDraw.Draw(maske).rounded_rectangle((0, 0, k, k), 28, fill=255)
    x, y = B - k - 70, (H - k) // 2
    schatten = Image.new("L", (B, H), 0)
    ImageDraw.Draw(schatten).rounded_rectangle((x, y + 18, x + k, y + k + 18), 28, fill=110)
    im.paste((110, 98, 92), (0, 0), schatten.filter(ImageFilter.GaussianBlur(26)))
    im.paste(f, (x, y), maske)
    d = ImageDraw.Draw(im)
    gross = 68
    while True:
        serif = schrift("playfair-display-latin-wght-normal.woff2", gross, 500)
        sans = schrift("inter-latin-wght-normal.woff2", int(gross * .86), 400)
        breite = max(sum(d.textlength(t, font=sans if t == "&" else serif) for t in z.replace("&", "\0&\0").split("\0") if t) for z in (z1, z2))
        if breite <= 500 or gross <= 40:
            break
        gross -= 2
    klein = schrift("inter-latin-wght-normal.woff2", 24, 500)
    marke = schrift("playfair-display-latin-wght-normal.woff2", 34, 600)
    d.text((70, 70), "Kerzenküche", font=marke, fill=DUNKEL)
    oben = 250 + gross // 2
    text(d, 70, oben, z1, serif, sans, DUNKEL)
    text(d, 70, oben + int(gross * 1.18), z2, serif, sans, GOLD)
    d.text((70, oben + int(gross * 1.18) + 44), unter, font=klein, fill=GRAU)
    d.text((70, H - 96), "kerzenküche.de", font=klein, fill=GRAU)
    ziel = os.path.join(ROOT, "design", "vorschau"); os.makedirs(ziel, exist_ok=True)
    im.save(os.path.join(ziel, name + ".jpg"), quality=86, optimize=True, progressive=True)


for name, daten in BILDER.items():
    bild(name, *daten)
print(len(BILDER), "Vorschaubilder geschrieben")
