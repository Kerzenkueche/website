# -*- coding: utf-8 -*-
"""Baut die Website (neues Design). build.py schreibt beim Import die Grundseiten,
dieses Skript formt sie um und schreibt sie an dieselbe Stelle.
Aufruf:  python _werkzeug/website.py .
Stile, Skript, Video und Stimmungsbilder liegen in /design/.
Kopf, Kontakt, Termine und Fuß kommen aus build.py, damit alles gleich bleibt."""
import os, re, sys
from html import escape
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as b

PRE = ""            # für einen Entwurf in einem Unterordner: z. B. "/_entwurf"
V = "9"             # bei Änderungen an design.css oder anfrage.js erhöhen

FAQ = [
    ("Was kostet eine personalisierte Kerze?",
     "Das hängt von drei Dingen ab: Größe, Wachs und wie aufwendig die Verzierung ist. Schickt uns eure Wünsche – ihr bekommt ein unverbindliches Angebot, bevor wir loslegen."),
] + b.FAQ_HOME[1:] + [
    ("Kann ich die Kerzen vorher ansehen?",
     "Ja. Unser kleiner Laden in Balingen-Dürrwangen ist nach Absprache geöffnet. Schreibt oder ruft uns kurz an, dann machen wir einen Termin aus."),
    ("Verschickt ihr auch?",
     "Die meisten holen ihre Kerze bei uns in Balingen-Dürrwangen ab. Versand ist auf Anfrage möglich."),
]

WAHL = ["Taufe", "Kommunion", "Konfirmation", "Hochzeit", "Trauer", "Geburtstag", "Schulanfang", "Mehrere Kerzen", "Etwas anderes"]


def anfrage(wahl=WAHL, titel="", text=""):
    """Kurzes Anfrageformular. Nichts wird gespeichert oder gesendet: anfrage.js baut daraus eine WhatsApp-Nachricht oder E-Mail."""
    hallo = "Hallo Monika und Armin, ich interessiere mich für eine personalisierte Kerze."
    knoepfe = "".join(f'<button type="button" data-w="{w}" aria-pressed="false">{w}</button>' for w in wahl)
    anlass = f'<fieldset{" hidden" if len(wahl) == 1 else ""}><legend>Wofür ist die Kerze?</legend><div class="wahl">{knoepfe}</div></fieldset>'
    return f"""<form class="anfrage" autocomplete="off"{f' data-anlass="{wahl[0]}"' if len(wahl) == 1 else ""}>
      {f"<h2>{titel}</h2><p>{text}</p>" if titel else ""}
      {anlass}
      <div class="felder">
        <label><span class="l-name">Name auf der Kerze</span><input name="name" maxlength="60"></label>
        <label><span class="l-datum">Datum</span><input name="datum" maxlength="40"></label>
      </div>
      <label><span>Was wünscht ihr euch?</span><textarea name="wunsch" rows="3" maxlength="600" placeholder="Farben, Symbole, Größe – oder einfach: Beratet uns"></textarea></label>
      <div class="senden">
        <a class="knopf a-wa" target="_blank" rel="noopener" href="{b.wa(hallo)}">{b.WA_ICON}<span>Per WhatsApp anfragen</span></a>
        <a class="a-mail" href="mailto:{b.MAIL}?subject={quote("Anfrage personalisierte Kerze")}&amp;body={quote(hallo)}">oder per E-Mail</a>
      </div>
      <p class="klein">Unverbindlich. Eure Nachricht öffnet sich fertig ausgefüllt, ihr schickt sie selbst ab. Fotos könnt ihr dort anhängen.</p>
    </form>"""


ANLAESSE = [
    ("taufkerzen", "Taufe", "Mit Name, Taufdatum und Symbolen wie Kreuz, Taube oder Lebensbaum.", "taufkerzen-rosa-maedchen.jpg", "Drei Taufkerzen in Rosa mit Kreuz, Herz und Engel"),
    ("kommunion-konfirmation", "Kommunion &amp; Konfirmation", "Mit Kelch, Kreuz oder Fisch.", "kommunionkerze-holy-communion.jpg", "Kommunionkerze in Rosa und Lila"),
    ("hochzeitskerzen", "Hochzeit", "Eure Namen, euer Datum.", "hochzeitskerze-blaetterkranz-quer.jpg", "Hochzeitskerze mit Blätterkranz"),
    ("trauerkerzen", "Trauer &amp; Gedenken", "Behutsam gestaltet, zur Erinnerung.", "trauerkerze-fuer-immer-in-unserem-herzen-quer.jpg", "Trauerkerze mit goldenem Kreuz"),
    ("geburtstagskerzen", "Geburtstag &amp; Jubiläum", "Mit Name, Zahl und Lieblingsblumen.", "geburtstagskerzen-jubilaeum.jpg", "Sechs persönliche Geburtstagskerzen"),
    ("schulanfangskerzen", "Schulanfang", "Mit Name, Datum, ABC und Schultüten.", "schulanfangskerze-abc-schultueten.jpg", "Kerze zum Schulanfang mit ABC und Schultüten"),
]
DEKO = [
    ("formkerzen-creme-gedreht.jpg", "Gedrehte Formkerzen"), ("kerzen-petrol-kugel-sechseck.jpg", "Kerzen in Petrol"),
    ("perlenkerzen-rot-weiss.jpg", "Perlenkerzen"), ("kugelkerzen-blau-pyramide.jpg", "Kugeln und Pyramide"),
    ("sechseckkerze-blau-weiss.jpg", "Sechseckkerze"), ("formkerzen-pink.jpg", "Formkerzen in Pink"),
    ("schichtkerzen-tuerkis-gruen.jpg", "Schichtkerzen"), ("formkerzen-weiss-kugel-blau.jpg", "Weiße Formkerzen"),
]
# Jede Kerze nur einmal je Seite: Beispiele der Startseite ohne die Kerzen aus Bühne und Anlass-Kacheln
BEISPIELE = ["kommunionkerze-rosen-blau", "taufkerze-blaue-rosen-sonne-fische", "formkerze-spirale", "kommunionkerze-regenbogen-kreuz",
             "jubilaeumskerze-fotodruck", "trauerkerze-stiller-abschied", "kommunionkerze-gruen-kelch-fische", "kerze-herz-haende"]


def kurzname(b_):
    return b_["datei"].split("/")[-1][:-4]


def figuren(items):
    """Wie build.static_gallery, aber für eine eigene Auswahl."""
    out = []
    for g in items:
        t = escape(g.get("titel", ""))
        out.append(f'<figure style="margin:0"><button type="button" class="gallery-item" aria-label="Bild vergrößern: {t}">'
                   f'<img src="{b.thumb(g["datei"])}" alt="{t}" loading="lazy" decoding="async"></button>'
                   f'<figcaption class="gallery-caption"><span class="gallery-cat">{b.KURZ.get(g["anlass"], "")}</span>'
                   f'<span class="gallery-name">{escape(g.get("kurz") or g.get("titel", ""))}</span></figcaption></figure>')
    return "".join(out)


NAME_JS = "const n=b=>b.datei.split('/').pop().slice(0,-4);"


def galerie_setzen(h, items, js):
    """Füllt die Galerie der Seite fest; das Skript sorgt dafür, dass main.js dieselbe Auswahl zeigt."""
    h, anzahl = re.subn(r'(<div class="gallery[^"]*" data-galerie="[^"]*"[^>]*>).*?(</div>)', lambda m: m[1] + figuren(items) + m[2], h, count=1, flags=re.S)
    assert anzahl == 1
    assert '<script src="/js/main.js' in h
    return h.replace('<script src="/js/main.js', f'<script>{NAME_JS}{js}</script>\n    <script src="/js/main.js', 1)


anl = "\n".join(f'<a class="a-kachel" href="/{s}/"><img src="/galerie/bilder/{i}" alt="{a}" loading="lazy"><span><strong>{n}</strong>{t}</span></a>' for s, n, t, i, a in ANLAESSE)
deko = "\n".join(f'<li><img src="/galerie/bilder/{i}" alt="{n}" loading="lazy"><span>{n}</span></li>' for i, n in DEKO)
if b.TERMINE:
    raise SystemExit("Neue Termine eingetragen: Überschrift im Entwurf prüfen.")

WEG = """    <ol class="weg">
      <li><h3>Wünsche schicken</h3><p>Per WhatsApp oder E-Mail: Anlass, Namen, Datum. Gerne mit Fotos, die euch gefallen.</p></li>
      <li><h3>Gemeinsam festlegen</h3><p>Wir besprechen Form, Farben und Motiv und nennen euch den Preis.</p></li>
      <li><h3>Abholen und anzünden</h3><p>In unserem kleinen Laden in Balingen-Dürrwangen, nach Absprache. Versand auf Anfrage.</p></li>
    </ol>
"""

html = b.head("Personalisierte Kerzen aus Balingen, Zollernalbkreis | Kerzenküche", "Personalisierte Kerzen zu Taufe, Kommunion, Hochzeit, Trauer und Geburtstag. Von Hand gemacht in Balingen für den ganzen Zollernalbkreis. Jetzt anfragen.", "/", [b.BUSINESS, b.faq_schema(FAQ)]).replace(
    "    <script>document", f'    <link rel="stylesheet" href="/design/design.css?v={V}">\n    <script>document') + b.header() + f"""
<section class="buehne kino">
  <video class="b-film" muted playsinline preload="none" poster="/design/einstieg-start.jpg" aria-hidden="true" tabindex="-1"></video>
  <div class="innen">
    <div class="b-text">
      <h1><span>Personalisierte Kerzen,</span> <span>von Hand gemacht</span> <span>in Balingen.</span></h1>
      <p>Zur Taufe, Kommunion, Hochzeit oder zum Gedenken:<br>Armin &amp; Monika gestalten eure Kerze mit Namen, Datum und euren Symbolen. Jede ist ein Einzelstück.</p>
      <div class="b-knoepfe"><a class="knopf" href="#kontakt">Kerze anfragen</a><a class="knopf rand" href="#beispiele">Beispiele ansehen</a></div>
      <p class="klein">Unverbindlich. Ihr bekommt Vorschlag und Preis, bevor wir anfangen.</p>
    </div>
  </div>
</section>

<div class="b-reihe">
  <div class="innen b-bilder">
      <img src="/galerie/bilder/taufkerzen-blau-kreuz-lebensbaum.jpg" width="1600" height="1600" alt="Drei Taufkerzen in Blau mit Kreuz, Lebensbaum und Fisch" fetchpriority="high">
      <img src="/galerie/bilder/thumbs/taufkerze-rosa-herz-schmetterling.jpg" width="640" height="640" alt="Taufkerze in Rosa mit Kreuz, Herz und Schmetterling">
      <img src="/galerie/bilder/thumbs/windlicht-gepresste-blueten.jpg" width="640" height="640" alt="Leuchtendes Windlicht mit gepressten Blüten">
  </div>
</div>

<a class="festband" href="#termine" data-bis="{b.NEUJAHR_BIS}">
  <span class="innen"><span class="fb"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2.5l2.1 5.9 6.2.2-4.9 3.8 1.8 6-5.2-3.5-5.2 3.5 1.8-6-4.9-3.8 6.2-.2z"/></svg><strong>Frohe Weihnachten und einen guten Rutsch!</strong><span>Danke für euren Besuch auf den Märkten.</span><em>Zum Gruß</em></span></span>
</a>

<div class="fakten">
  <ul class="innen">
    <li><strong>Jede Kerze ein Unikat</strong><span>Von Hand verziert, nichts von der Stange.</span></li>
    <li><strong>Mit Namen &amp; Datum</strong><span>Dazu Symbole und Farben nach euren Wünschen.</span></li>
    <li><strong>Preis vorab</strong><span>Unverbindliches Angebot, bevor wir anfangen.</span></li>
    <li><strong>Abholung in Balingen</strong><span>Im Laden in Dürrwangen. Versand auf Anfrage.</span></li>
  </ul>
</div>

<section class="teil" id="anlaesse">
  <div class="innen">
    <div class="kopf"><h2>Eine Kerze für jeden Anlass.</h2><p>Wählt euren Anlass und seht, was wir dafür schon gestaltet haben.</p></div>
    <div class="a-raster">
{anl}
    </div>
  </div>
</section>

<section class="teil ablauf">
  <div class="innen">
    <div class="kopf"><h2>So kommt ihr zu eurer Kerze.</h2><p>Drei Schritte, kein Online-Shop. Ihr sprecht direkt mit uns.</p></div>
{WEG}    <p class="mitte"><a class="knopf dunkel" href="#kontakt">Jetzt Kerze anfragen</a></p>
  </div>
</section>

<section class="teil" id="beispiele">
  <div class="innen">
    <div class="kopf"><h2>Schon für andere gestaltet.</h2><p>Gefällt euch eine? Tippt sie an und fragt sie gleich so ähnlich an.</p></div>
    <div class="gallery gallery--4" data-galerie="auswahl"></div>
    <p class="mitte"><a class="knopf hell" href="/galerie/">Alle Kerzen in der Galerie</a></p>
  </div>
</section>

<section class="licht">
  <div class="l-bild"><img src="/galerie/bilder/duftwachsmelts-duftlampe.jpg" alt="Duftlampe mit Duftwachs neben einer brennenden Kerze" loading="lazy"></div>
  <div class="l-text"><h2>Und einfach so, weil es schön ist.</h2>
  <p>Windlichter mit echten Blüten, Formkerzen, Duftwachs und kleine Dekostücke aus Keramikgießmasse. Zum Verschenken oder für den eigenen Tisch.</p>
  <a class="knopf" href="/dekokerzen/">Deko-Kerzen ansehen</a></div>
  <ul class="streifen" tabindex="0" aria-label="Deko- und Formkerzen">
{deko}
  </ul>
</section>

<section class="wir" id="manufaktur">
  <div class="innen">
    <div><h2>Vier Hände, eine Kerzenküche.</h2>
    <p>Wir sind Armin und Monika Gogoll. Bei uns gibt es keine Fließbandware: Jede Kerze entsteht in Ruhe, mit der Zeit, die sie braucht.</p>
    <p>Am schönsten sieht man Kerzen mit eigenen Augen. Unser kleiner Laden in Dürrwangen ist nach Absprache für euch geöffnet.</p>
    <a class="knopf dunkel" href="#kontakt">Besuch vereinbaren</a></div>
    <dl id="material">
      <div><dt>Bienenwachs</dt><dd>100 % rein, mit dem natürlichen Duft nach Honig.</dd></div>
      <div><dt>Rapswachs</dt><dd>Aus der Region. Die vegane Alternative ohne Eigengeruch.</dd></div>
      <div><dt>Paraffin</dt><dd>Für klare, klassische Formen.</dd></div>
      <div id="sammelstellen"><dt>Alte Kerzenreste</dt><dd>Bringt sie bei uns im Laden vorbei. Wir gießen daraus neue Kerzen.</dd></div>
    </dl>
  </div>
</section>

<section class="teil" id="termine">
  <div class="innen">
    <div class="kopf" data-bis="{b.DANK_BIS}"><h2>Danke für die schöne Zeit!</h2><p>Was für eine Resonanz auf den Weihnachtsmärkten! Danke an alle, die uns in Trochtelfingen, Balingen, Heselwangen und Frommern am Stand besucht haben.</p></div>
    <div class="kopf" data-ab="{b.DANK_BIS}" hidden><h2>Hier trefft ihr uns.</h2></div>
{b.MARKT}    <ul class="termine">
{b.gruss_html()}{b.folgt_html()}
    </ul>
  </div>
</section>

<section class="region">
  <div class="innen"><h2>Für Balingen, den Zollernalbkreis und drum herum.</h2>
  <p>Ihr kommt aus Balingen, Albstadt, Hechingen, Geislingen, Rosenfeld, Meßstetten, Haigerloch, Dotternhausen oder Rottweil? Dann holt ihr eure Kerze einfach bei uns in Dürrwangen ab und seht sie vorher in Ruhe an.</p>
  <a class="knopf" href="#kontakt">Kerze anfragen</a></div>
</section>

<section class="teil fragen">
  <div class="innen"><div class="kopf"><h2>Häufige Fragen.</h2></div><div class="faq">
{b.faq_html(FAQ)}
  </div></div>
</section>
""" + b.contact("Hallo Monika und Armin, ich interessiere mich für eine Wunschkerze.\n\nAnlass:\nTermin:\nMeine Idee:") + b.footer(gallery=True)


def ersetze(muster, neu, html):
    html, n = re.subn(muster, lambda m: neu, html, count=1, flags=re.S)
    assert n == 1, muster
    return html


def mit_anfrage(h, wahl, titel, text):
    """Setzt das Anfrageformular in den Kontaktbereich am Seitenende."""
    h = ersetze(r'<div class="contact-intro reveal">.*?</div>\s*(?=<ul class="contact-cards)', anfrage(wahl, titel, text) + "\n", h)
    # Neben dem Formular nur noch, was dort nicht steht: anrufen und vorbeikommen
    return ersetze(r'<ul class="contact-cards.*?</ul>', f"""<div class="besuch">
                    <h3>Lieber anrufen oder vorbeikommen?</h3>
                    <a class="b-tel" href="tel:{b.TEL_LINK}">{b.ICON_PHONE}<span>{b.TEL_DISPLAY}</span></a>
                    <p><strong>Kerzenküche</strong><br>Armin und Monika Gogoll<br>Hebsackstr. 3<br>72336 Balingen-Dürrwangen</p>
                    <p class="b-hinweis">Besuch und Abholung nach Absprache.</p>
                    <a class="b-route" href="{b.MAPS}" target="_blank" rel="noopener">{b.ICON_PIN}<span>Route planen</span></a>
                </div>""", h)


auswahl = sorted((g for g in b.GALERIE if kurzname(g) in BEISPIELE), key=lambda g: BEISPIELE.index(kurzname(g)))
assert len(auswahl) == len(BEISPIELE)
html = galerie_setzen(html, auswahl, f"const L={BEISPIELE!r};window.GALERIE=(window.GALERIE||[]).filter(b=>L.includes(n(b))).sort((a,c)=>L.indexOf(n(a))-L.indexOf(n(c))).map(b=>Object.assign(b,{{auswahl:true}}));")
html = mit_anfrage(html, WAHL, "Erzählt uns von eurer Kerze.", "Ein paar Stichworte genügen. Wir melden uns mit einem Vorschlag und dem Preis.")


def fertig(html, js=f'<script src="/design/anfrage.js?v={V}"></script>'):
    if PRE and 'name="robots"' not in html:
        html = html.replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n    <link rel="canonical"', 1)
    if "/design/design.css" not in html:
        html = html.replace("    <script>document", f'    <link rel="stylesheet" href="/design/design.css?v={V}">\n    <script>document', 1)
    seiten = "galerie|impressum|datenschutz|widerruf|ratgeber|" + "|".join(s for s, _ in b.ANLAESSE)
    html = re.sub(rf'href="/((?:{seiten})/[^"]*|#[^"]*|)"', lambda m: f'href="{PRE}/{m[1]}"', html)
    # In der Überschriftenschrift steht „und“ statt &: das Zeichen passt dort nicht zur Schrift
    und = lambda m: m[0].replace("&amp;", "und")
    html = re.sub(r"<h([123])\b[^>]*>.*?</h\1>", und, html, flags=re.S)
    html = re.sub(r'<strong>[^<]*</strong>|<(?:span|p) class="(?:gallery-name|footer-sign|fest-gruss)">[^<]*', und, html)
    html = ersetze(r'class="nav-cta">Kontakt</a>', 'class="nav-cta">Kerze anfragen</a>', html)
    html = ersetze(r'class="btn btn--primary">Kontakt &amp; Anfrage</a>', 'class="btn btn--primary">Kerze anfragen</a>', html)
    return html.replace("</body>", f"    {js}\n</body>")


b.write("index.html", fertig(html))

# --------------------------------------------------------------------------
# Unterseiten: Inhalt aus build.py, neuer Aufbau
# --------------------------------------------------------------------------
UNTER = {
    "taufkerzen": ["Taufe"], "kommunion-konfirmation": ["Kommunion", "Konfirmation"], "hochzeitskerzen": ["Hochzeit"],
    "trauerkerzen": ["Trauer"], "geburtstagskerzen": ["Geburtstag"],
    "schulanfangskerzen": ["Schulanfang"], "dekokerzen": ["Deko"], "sammelbestellung": ["Mehrere Kerzen"],
}


def lesen(rel):
    with open(os.path.join(b.ROOT, rel), encoding="utf-8") as f:
        return f.read()


# Stimmungsbilder (Magnific/Freepik-Stock): zeigen den Anlass, nicht unsere Ware
STIMMUNG = {
    "taufkerzen": ("taufe", "Ein Baby wird über dem Taufbecken getauft"),
    "kommunion-konfirmation": ("kommunion", "Ein Kind im weißen Hemd hält eine brennende Kerze"),
    "hochzeitskerzen": ("hochzeit", "Ein Brautpaar hält gemeinsam eine brennende Kerze"),
    "trauerkerzen": ("gedenken", "Brennende Kerzen im Dunkeln"),
}

# Titelbilder der Anlass-Seiten und was deshalb nicht noch einmal in den Beispielen stehen soll
TITEL = {
    "taufkerzen": (["taufkerzen-blau-kreuz-lebensbaum"], ["taufkerze-lebensbaum-blau", "taufkerzen-blau-kreuz-lebensbaum"]),
    "kommunion-konfirmation": (["kommunionkerze-holy-communion"], ["kommunionkerze-holy-communion"]),
    "hochzeitskerzen": (["hochzeitskerze-blaetterkranz-quer"], None),
    "trauerkerzen": (["trauerkerze-fuer-immer-in-unserem-herzen-quer", "trauerkerze-stiller-abschied"], None),
    "geburtstagskerzen": (["geburtstagskerzen-jubilaeum", "jubilaeumskerze-fotodruck"], None),
    "schulanfangskerzen": (["schulanfangskerze-abc-schultueten"], None),
    "dekokerzen": (["formkerzen-creme-gedreht", "windlicht-gepresste-blueten"], ["formkerzen-creme-gedreht", "windlicht-gepresste-blueten"]),
    "sammelbestellung": (["kommunionkerze-regenbogen-kreuz", "kommunionkerze-gruen-kelch-fische"], None),
}
ALT = {kurzname(g): g.get("titel", "") for g in b.GALERIE}
from PIL import Image


def titelbild(name, erstes):
    w, h_ = Image.open(os.path.join(b.ROOT, "galerie", "bilder", name + ".jpg")).size
    alt = escape(ALT.get(name) or ALT.get(name.replace("-quer", ""), ""))
    return f'<img src="/galerie/bilder/{name}.jpg" width="{w}" height="{h_}" alt="{alt}"{' fetchpriority="high"' if erstes else ""}>'


for slug, wahl in UNTER.items():
    h = lesen(f"{slug}/index.html")
    bilder, ohne = TITEL[slug]
    h = ersetze(r'<div class="media">.*?</div>', f'<div class="media{" zwei" if len(bilder) > 1 else ""}{" quadrat" if slug == "taufkerzen" else ""}{" gleich" if slug in ("dekokerzen", "geburtstagskerzen", "sammelbestellung") else ""}">' + "".join(titelbild(n, i == 0) for i, n in enumerate(bilder)) + "</div>", h)
    key = re.search(r'data-galerie="([^"]*)"', h)[1]
    if ohne is None:   # zu wenige weitere Kerzen: alle stehen schon oben, kein eigener Beispiel-Abschnitt
        h = ersetze(r'\s*<section id="beispiele".*?</section>', "", h)
        h = ersetze(r'<a href="#beispiele" class="btn btn--outline">Beispiele ansehen</a>', '<a href="/galerie/" class="btn btn--outline">Zur Galerie</a>', h)
    else:
        rest = [g for g in b.GALERIE if g["anlass"] == key and kurzname(g) not in ohne]
        assert len(rest) >= 3, slug
        h = galerie_setzen(h, rest, f"const O={ohne!r};window.GALERIE=(window.GALERIE||[]).filter(b=>!O.includes(n(b)));")
    if slug in STIMMUNG:
        bild, alt = STIMMUNG[slug]
        hinweis = re.search(r'<div class="note reveal"><p class="muted">(.*?)</p></div>', h, re.S)
        h = h.replace(hinweis[0], "")
        h = ersetze(r'(?=\n\s*<section id="beispiele")' if ohne is not None else r'(?=\n\s*<section class="section bg-paper">\s*<div class="container">\s*<div class="section-head reveal">\s*<span class="eyebrow">So einfach)', f"""
        <section class="moment">
            <img src="/design/stimmung/{bild}.jpg" width="1600" height="1067" alt="{alt}" loading="lazy">
            <div><p>{hinweis[1]}</p><a class="knopf" href="#kontakt">Jetzt anfragen</a></div>
        </section>
""", h)
    titel = re.search(r'<div class="contact-intro reveal">.*?<h2>(.*?)</h2>\s*<p class="lead">(.*?)</p>', h, re.S)
    # Anfrage steht im Kontaktbereich, der Knopf oben führt dorthin
    h = mit_anfrage(h, wahl, titel[1], titel[2])
    h = ersetze(r'<a href="https://wa\.me[^>]*class="btn btn--primary".*?</a>', '<a href="#kontakt" class="btn btn--primary">Jetzt anfragen</a>', h)
    h = ersetze(r'<ol class="steps">.*?</ol>', WEG, h)
    h = h.replace("So entsteht eure Kerze.", "So kommt ihr zu eurer Kerze.")
    if slug == "dekokerzen":
        h = h.replace("Was wir für euch gestalten.", "Was es bei uns gibt.")
    if slug == "sammelbestellung":
        h = h.replace("Was wir für euch gestalten.", "Für wen wir mehrere Kerzen fertigen.")
    b.write(f"{slug}/index.html", fertig(h))
for pfad, wahl in b.RATGEBER_SEITEN:
    rel = pfad.strip("/") + "/index.html"
    h = lesen(rel)
    titel = re.search(r'<div class="contact-intro reveal">.*?<h2>(.*?)</h2>\s*<p class="lead">(.*?)</p>', h, re.S)
    b.write(rel, fertig(mit_anfrage(h, wahl, titel[1], titel[2])))
h = lesen("ratgeber/index.html")
titel = re.search(r'<div class="contact-intro reveal">.*?<h2>(.*?)</h2>\s*<p class="lead">(.*?)</p>', h, re.S)
b.write("ratgeber/index.html", fertig(mit_anfrage(h, WAHL, titel[1], titel[2])))
# Anlass-Seiten: Hinweis auf die passenden Ratgeber vor der Anfrage
for T in b.R.THEMEN.values():
    eigene = [r for r in b.R.RATGEBER if b.R.THEMEN[r["thema"]] is T]
    if not eigene:
        continue
    rel = T["seite"] + "/index.html"
    h = lesen(rel)
    links = "".join(f'<li><a href="/ratgeber/{r["slug"]}/">{r["kurz"]}</a></li>' for r in eigene)
    if T["seite"] == "kommunion-konfirmation":   # die Saison für Gruppen beginnt im Januar
        links += '<li><a href="/sammelbestellung/">Sammelbestellung für die ganze Gruppe</a></li>'
    neu = h.replace('<section id="kontakt"', f'<section class="wissen"><div class="innen"><h2>{T["wissen"]}</h2><ul>{links}</ul></div></section>\n        <section id="kontakt"', 1)
    assert neu != h, rel
    b.write(rel, neu)
for rel in ("galerie/index.html", "impressum/index.html", "datenschutz/index.html", "widerruf/index.html", "404.html"):
    h = lesen(rel)
    if rel.startswith("impressum"):
        h = ersetze(r"Alle Fotos: Kerzenküche Balingen\.", "Fotos der Kerzen und vom Marktstand: Kerzenküche Balingen. Stimmungsbilder und Video (Kerzenlicht am Seitenanfang und im Kontaktbereich, Taufe, Kommunion, Hochzeit, Gedenken): Magnific/Freepik.", h)
    b.write(rel, fertig(h))
