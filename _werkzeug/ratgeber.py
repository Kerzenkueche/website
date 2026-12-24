# -*- coding: utf-8 -*-
"""Ratgeber-Seiten zur Taufkerze.

Regeln für diese Texte (bitte beibehalten):
- Nur Aussagen, die in den unten verlinkten Quellen stehen oder allgemein bekannt sind.
- Bräuche als Bräuche beschreiben ("üblich", "in vielen Gemeinden"), nie als Vorschrift.
- Keine längeren Bibel- oder Liturgiezitate (Übersetzungen und liturgische Bücher sind
  urheberrechtlich geschützt): nur Stellenangabe und höchstens wenige Worte.
- Über unsere Kerzen nur sagen, was die Fotos in der Galerie zeigen.
- Keine Preise, keine Aussagen über andere Anbieter.
"""

STAND = "2026-12-24"
STAND_TEXT = "Dezember 2026"

# Quellen, abgerufen im Dezember 2026
Q_KATH = ("katholisch.de: Taufe", "https://www.katholisch.de/glaube/unser-glaube/taufe")
Q_EV_KERZE = ("evangelisch.de: Was Sie über Taufkerzen wissen müssen", "https://www.evangelisch.de/taufbegleiter/244773/was-sie-ueber-taufkerzen-wissen-muessen")
Q_EV_ERINNERUNG = ("evangelisch.de: Die Freude wach halten (Tauferinnerung)", "https://www.evangelisch.de/taufbegleiter/132226/die-freude-wach-halten")
Q_SONNTAG = ("Sonntagsblatt: Welche christlichen Symbole gehören zu einer evangelischen Taufe?", "https://www.sonntagsblatt.de/artikel/kultur/welche-christlichen-symbole-gehoeren-zu-einer-evangelischen-taufe")
Q_WIKI = ("Wikipedia: Taufkerze (mit Verweis auf das katholische Rituale „Die Feier der Kindertaufe“)", "https://de.wikipedia.org/wiki/Taufkerze")
Q_KOELN = ("Erzbistum Köln: Taufe – Ablauf, Zeichen und Symbole", "https://www.erzbistum-koeln.de/seelsorge_und_glaube/sakramente_und_katechese/taufe/ablauf-zeichen-und-symbole/index.html")
Q_DRS = ("Seelsorgeeinheit Oberes Achtal (Diözese Rottenburg-Stuttgart): Sakramente", "https://se-oberes-achtal.drs.de/seelsorgeeinheit/sakramente.html")

HINWEIS = ("Dieser Ratgeber beschreibt verbreitete Bräuche und fasst zusammen, was die unten genannten kirchlichen Seiten dazu sagen. "
           "Abläufe und Gewohnheiten unterscheiden sich von Gemeinde zu Gemeinde. Verbindlich ist, was euer Pfarramt mit euch im Taufgespräch bespricht.")

# Je Anlass: wohin der Ratgeber gehört und wie Knöpfe und Anfrage heißen
THEMEN = {
    "taufe": dict(seite="taufkerzen", name="Taufkerzen", gruppe="Taufe", eyebrow="Ratgeber Taufe", knopf="Taufkerze anfragen", knopf2="Unsere Taufkerzen",
                  wahl=["Taufe"], wissen="Gut zu wissen rund um die Taufkerze",
                  wa="Hallo Monika und Armin, ich interessiere mich für eine Taufkerze.\n\nName des Kindes:\nTaufdatum:\nWünsche (Farben, Symbole):",
                  cta_title="Eure Taufkerze anfragen", cta_text="Schickt uns den Namen, das Taufdatum und eure Wünsche. Wir melden uns mit einem Vorschlag.",
                  hinweis=HINWEIS),
}

RATGEBER = [
    dict(
        thema="taufe",
        slug="taufkerze-wer-kauft",
        kurz="Wer kauft die Taufkerze?",
        title="Wer kauft die Taufkerze – Eltern oder Paten? | Kerzenküche",
        desc="Eltern, Paten oder die Gemeinde: Wer die Taufkerze besorgt, ist nirgends vorgeschrieben. Was üblich ist und was ihr vorher klären solltet.",
        h1="Wer kauft die Taufkerze – <em>Eltern oder Paten?</em>",
        lead="Eine feste Regel gibt es nicht. Meist besorgen die Eltern oder die Paten die Kerze, in manchen Gemeinden bekommt das Kind sie geschenkt. Wichtig ist nur, dass ihr es vorher miteinander absprecht.",
        bild=("taufkerzen-blau-kreuz-lebensbaum", "Taufkerzen in Blau mit Kreuz, Lebensbaum und Fisch"),
        text="""
                    <div class="box"><p><strong>Kurz gesagt:</strong> Weder die katholische noch die evangelische Kirche schreibt vor, wer die Taufkerze kauft. Üblich sind drei Wege: Die Paten schenken sie, die Eltern besorgen sie selbst, oder die Gemeinde stellt eine. Fragt im Taufgespräch nach, wie es bei euch gehandhabt wird.</p></div>

                    <h2>Gibt es eine Regel?</h2>
                    <p>Nein. Die kirchlichen Seiten, die wir dazu gelesen haben, beschreiben nur, <em>dass</em> es eine Taufkerze gibt und wann sie angezündet wird. Wer sie bezahlt, legen sie nicht fest. Es ist ein Brauch, und der sieht je nach Familie und Gemeinde anders aus.</p>
                    <p>Zwei Beispiele zeigen die Bandbreite: Das evangelische Portal evangelisch.de schreibt, dass viele Gemeinden oder auch die Paten zur Taufe eine gestaltete Kerze verschenken. Manche katholische Gemeinden bitten dagegen die Eltern, eine Taufkerze mitzubringen, so zum Beispiel eine Seelsorgeeinheit in unserer Diözese Rottenburg-Stuttgart. Beides kommt vor.</p>

                    <h2>Die drei üblichen Wege</h2>
                    <h3>Die Paten schenken die Kerze</h3>
                    <p>Das ist in vielen Familien Tradition. Die Paten begleiten das Kind auf seinem Weg, und die Kerze ist ein Geschenk, das bleibt. Oft sind es auch die Paten, die die Kerze im Gottesdienst anzünden oder halten.</p>
                    <h3>Die Eltern besorgen sie selbst</h3>
                    <p>Viele Eltern möchten die Kerze selbst aussuchen, weil sie zum Fest und zum Kind passen soll. Das ist genauso richtig. Die Paten können sich dann an anderer Stelle einbringen.</p>
                    <h3>Die Gemeinde stellt eine Kerze</h3>
                    <p>Manche Gemeinden überreichen jedem Täufling eine Kerze. Fragt im Pfarramt nach, bevor ihr bestellt, und auch, ob ihr stattdessen eine eigene, persönlich gestaltete Kerze mitbringen könnt.</p>

                    <h2>Was ihr vorher klären solltet</h2>
                    <ul>
                        <li><strong>Wer kümmert sich?</strong> Sprecht es früh an, damit am Tauftag nicht zwei Kerzen da sind oder keine.</li>
                        <li><strong>Was sagt das Pfarramt?</strong> Fragt, ob die Gemeinde eine Kerze stellt und ob es einen Halter oder Tropfschutz gibt.</li>
                        <li><strong>Stimmen Name und Datum?</strong> Wer bestellt, braucht die genaue Schreibweise des Namens und das Taufdatum.</li>
                        <li><strong>Mehrere Täuflinge?</strong> Üblich ist eine eigene Kerze für jedes Kind, auch bei Geschwistern, die am selben Tag getauft werden.</li>
                    </ul>

                    <h2>Braucht man überhaupt eine Taufkerze?</h2>
                    <p>In der katholischen Tauffeier gehört die Kerze fest dazu: Nach der Taufe mit Wasser, der Salbung und dem weißen Kleid zünden Eltern oder Paten sie an der Osterkerze an. In evangelischen Gemeinden ist die Taufkerze ebenfalls weit verbreitet. Wie sie in den Gottesdienst eingebunden wird, bespricht die Pfarrerin oder der Pfarrer mit euch.</p>
                    <p>Mehr dazu steht in unserem Ratgeber <a href="/ratgeber/taufkerze-bedeutung/">Bedeutung und Ablauf</a>.</p>

                    <h2>Wenn ihr die Kerze verschenkt</h2>
                    <p>Ihr seid Paten oder Großeltern und möchtet die Kerze schenken? Dann fragt die Eltern nach dem Namen in der richtigen Schreibweise, dem Taufdatum und nach Farben, die zum Fest passen. Welche <a href="/ratgeber/taufkerze-symbole/">Symbole</a> es gibt und was sie bedeuten, haben wir in einem eigenen Ratgeber zusammengestellt.</p>
""",
        faq=[
            ("Wer zündet die Taufkerze an?",
             "In der katholischen Tauffeier zünden Eltern oder Paten die Kerze an der Osterkerze an. In evangelischen Gemeinden wird die brennende Kerze meist einem Elternteil, einer Patin oder einem Paten übergeben. Wer es bei euch macht, klärt ihr im Taufgespräch."),
            ("Dürfen wir eine selbst ausgesuchte Kerze mitbringen, wenn die Gemeinde eine stellt?",
             "Das entscheidet die Gemeinde. Fragt kurz im Pfarramt nach, dann gibt es am Tauftag keine Überraschung."),
            ("Wann sollten wir die Taufkerze bestellen?",
             "Am besten einige Wochen vor der Taufe, damit genug Zeit für Absprache und Handarbeit bleibt. Wenn es knapp wird, fragt trotzdem."),
        ],
        quellen=[Q_EV_ERINNERUNG, Q_EV_KERZE, Q_KATH, Q_DRS],
    ),
    dict(
        thema="taufe",
        slug="taufkerze-bedeutung",
        kurz="Bedeutung und Ablauf",
        title="Taufkerze: Bedeutung, Anzünden und was danach kommt | Kerzenküche",
        desc="Was die Taufkerze bedeutet, wann sie im Gottesdienst angezündet wird und was ihr nach der Taufe mit ihr macht – katholisch und evangelisch erklärt.",
        h1="Die Taufkerze: <em>Bedeutung und Ablauf.</em>",
        lead="Die Taufkerze wird im Gottesdienst an der Osterkerze angezündet. Sie steht für das Licht, das das Kind durch sein Leben begleiten soll, und bleibt danach als Erinnerung in der Familie.",
        bild=("taufkerze-rosa-herz-schmetterling", "Taufkerze in Rosa mit Kreuz, Herz, Schmetterling und Blüten"),
        text="""
                    <div class="box"><p><strong>Kurz gesagt:</strong> Die Taufkerze wird nach der Taufe mit Wasser an der Osterkerze angezündet. Die Osterkerze steht für den auferstandenen Christus, das Licht der Taufkerze dafür, dass dieses Licht nun auch dem Kind gilt. Nach der Taufe zünden viele Familien die Kerze am Tauftag wieder an.</p></div>

                    <h2>Was bedeutet die Taufkerze?</h2>
                    <p>Licht spielt bei der Taufe seit den Anfängen der Kirche eine Rolle. Die frühe Kirche nannte die Taufe sogar „Erleuchtung“. Die Kerze nimmt ein Wort aus dem Johannesevangelium auf, in dem Jesus sich als Licht der Welt bezeichnet (Johannes 8,12).</p>
                    <p>Angezündet wird die Taufkerze an der Osterkerze. Diese große Kerze brennt seit der Osternacht in der Kirche und steht für die Auferstehung. Das Licht wird also weitergegeben: von der Osterkerze an die Kerze des Kindes.</p>

                    <h2>Wann wird sie angezündet?</h2>
                    <h3>In der katholischen Tauffeier</h3>
                    <p>Die Kerze gehört zu den Zeichen, die auf die eigentliche Taufe folgen. Die Reihenfolge ist üblicherweise:</p>
                    <ul>
                        <li>Taufe mit Wasser</li>
                        <li>Salbung mit Chrisam</li>
                        <li>Anlegen oder Auflegen des weißen Taufkleids</li>
                        <li>Eltern oder Paten zünden die Taufkerze an der Osterkerze an</li>
                    </ul>
                    <p>Zur Übergabe gehören die Worte „Empfange das Licht Christi“. Anschließend wendet sich der Priester oder Diakon an Eltern und Paten: Ihnen wird das Licht für das Kind anvertraut.</p>
                    <h3>In der evangelischen Taufe</h3>
                    <p>Auch hier wird die Kerze in der Regel nach der Taufhandlung an der Osterkerze angezündet. Danach bekommt sie ein Elternteil, eine Patin oder ein Pate, bei größeren Kindern auch der Täufling selbst. Den genauen Ablauf legt die Gemeinde fest.</p>

                    <h2>Woher kommt der Brauch?</h2>
                    <p>Dass Getaufte eine brennende Kerze bekommen, ist seit dem Mittelalter bezeugt. Die Kerze mit nach Hause zu nehmen und aufzubewahren, hat sich dagegen erst im 20.&nbsp;Jahrhundert allgemein durchgesetzt.</p>

                    <h2>Was macht man nach der Taufe mit der Kerze?</h2>
                    <p>Sie ist ein Andenken fürs Leben. Viele Familien holen sie zu besonderen Tagen wieder hervor:</p>
                    <ul>
                        <li>am <strong>Tauftag</strong>, also dem Jahrestag der Taufe</li>
                        <li>am Geburtstag oder an Ostern</li>
                        <li>zur <strong>Erstkommunion</strong> oder <strong>Konfirmation</strong></li>
                        <li>manche zur kirchlichen <strong>Trauung</strong></li>
                    </ul>
                    <p>Ein schöner Brauch für den Tauftag: die Kerze auf den gedeckten Tisch stellen und dem Kind von seiner Taufe erzählen.</p>

                    <h2>Welche Größe und Farbe sollte sie haben?</h2>
                    <p>Dafür gibt es keine Vorgabe. Die Kerze sollte gut in der Hand liegen, weil sie im Gottesdienst gehalten wird. Bei den Farben überwiegen Weiß und Gold, Farbakzente sind üblich. Fragt im Pfarramt, ob es in der Kirche einen Halter oder Tropfschutz gibt.</p>

                    <h2>So bleibt die Kerze lange schön</h2>
                    <ul>
                        <li>Kürzt den Docht vor jedem Anzünden auf etwa einen halben bis einen Zentimeter.</li>
                        <li>Lasst die Kerze nur kurz brennen, wenn die Verzierung erhalten bleiben soll.</li>
                        <li>Bewahrt sie kühl und dunkel auf, nicht in der Sonne und nicht an der Heizung.</li>
                    </ul>
                    <p><strong>Sicherheit:</strong> Eine brennende Kerze nie unbeaufsichtigt lassen, auf eine feuerfeste Unterlage stellen und außer Reichweite von Kindern und Haustieren halten.</p>

                    <p>Weiterlesen: <a href="/ratgeber/taufkerze-wer-kauft/">Wer kauft die Taufkerze?</a> und <a href="/ratgeber/taufkerze-symbole/">Symbole auf der Taufkerze</a>.</p>
""",
        faq=[
            ("Wird die Taufkerze immer an der Osterkerze angezündet?",
             "Das ist der übliche Brauch, katholisch wie evangelisch. Die Osterkerze steht für den auferstandenen Christus, von ihr wird das Licht weitergegeben."),
            ("Darf man die Taufkerze später wieder anzünden?",
             "Ja, dafür ist sie da. Viele Familien zünden sie am Tauftag, am Geburtstag oder zur Erstkommunion oder Konfirmation wieder an."),
            ("Muss die Taufkerze weiß sein?",
             "Nein. Weiß und Gold sind am häufigsten, vorgeschrieben ist die Farbe nicht."),
        ],
        quellen=[Q_KATH, Q_WIKI, Q_EV_KERZE, Q_EV_ERINNERUNG, Q_SONNTAG],
    ),
    dict(
        thema="taufe",
        slug="taufkerze-symbole",
        kurz="Symbole auf der Taufkerze",
        title="Symbole auf der Taufkerze und ihre Bedeutung | Kerzenküche",
        desc="Kreuz, Taube, Fisch, Wasser, Lebensbaum, Regenbogen: Was die Symbole auf der Taufkerze bedeuten und welche Motive einfach schön sind.",
        h1="Symbole auf der Taufkerze <em>und ihre Bedeutung.</em>",
        lead="Kreuz, Taube, Fisch oder Lebensbaum: Die meisten Motive auf Taufkerzen haben eine lange Geschichte. Hier steht, was sie bedeuten und welche Motive einfach deshalb beliebt sind, weil sie schön sind.",
        bild=("taufkerze-blaue-rosen-sonne-fische", "Taufkerze mit blauen Rosen, Sonne, Lebensbaum und Fischen"),
        text="""
                    <div class="box"><p><strong>Kurz gesagt:</strong> Vorgeschrieben ist kein Symbol. Am häufigsten sind Kreuz, Wasser, Taube und Fisch, dazu der Name und das Taufdatum. Wählt, was euch etwas sagt.</p></div>

                    <h2>Die klassischen christlichen Symbole</h2>

                    <h3>Kreuz</h3>
                    <p>Das zentrale Zeichen des Christentums. Es erinnert an Tod und Auferstehung Jesu und steht damit für die Hoffnung, die über den Tod hinausreicht.</p>

                    <h3>Wasser und Wellen</h3>
                    <p>Mit Wasser wird getauft. Auf der Kerze steht es für das Leben und für den neuen Anfang.</p>

                    <h3>Taube</h3>
                    <p>Zeichen für den Heiligen Geist. Die Evangelien erzählen, dass bei der Taufe Jesu der Geist wie eine Taube auf ihn herabkam (Markus 1,10). Daneben gilt die Taube als Friedenszeichen.</p>

                    <h3>Fisch</h3>
                    <p>Ein sehr altes Erkennungszeichen der Christen. Das griechische Wort für Fisch, <em>Ichthys</em>, lässt sich als Abkürzung lesen: Die Anfangsbuchstaben stehen für „Jesus Christus, Gottes Sohn, Retter“.</p>

                    <h3>Alpha und Omega</h3>
                    <p>Der erste und der letzte Buchstabe des griechischen Alphabets. Sie sagen: Gott ist Anfang und Ende (Offenbarung 22,13). Die beiden Buchstaben stehen auch auf der Osterkerze.</p>

                    <h3>Lebensbaum</h3>
                    <p>Ein Baum mit Wurzeln steht für Halt, Geborgenheit und Wachsen. In der Bibel wird ein Mensch, der auf Gott vertraut, mit einem Baum am Wasser verglichen (Psalm 1,3).</p>

                    <h3>Regenbogen</h3>
                    <p>Er erinnert an die Geschichte von Noah: Nach der Flut setzt Gott den Bogen in die Wolken als Zeichen seines Versprechens an die Menschen (1.&nbsp;Mose 9,13).</p>

                    <h3>Sonne und Licht</h3>
                    <p>Die Sonne nimmt auf, wofür die Kerze selbst steht: das Licht, das dem Kind auf seinem Weg leuchten soll.</p>

                    <h2>Beliebte Motive ohne feste kirchliche Bedeutung</h2>
                    <p>Diese Motive sind keine Taufsymbole im engeren Sinn. Sie werden aber gern gewählt und häufig so gedeutet:</p>
                    <ul>
                        <li><strong>Engel:</strong> Wunsch nach Schutz und Begleitung. Viele denken dabei an Psalm 91,11.</li>
                        <li><strong>Herz:</strong> Liebe, die der Eltern und Paten und die Liebe Gottes.</li>
                        <li><strong>Schmetterling:</strong> Verwandlung und neues Leben, in der christlichen Kunst ein altes Bild für die Auferstehung.</li>
                        <li><strong>Blumen und Blüten:</strong> Freude am Leben und am Wachsen. Sie sind vor allem Schmuck.</li>
                    </ul>

                    <h2>Was sonst auf die Kerze gehört</h2>
                    <p>Fast immer stehen der <strong>Name des Kindes</strong> und das <strong>Taufdatum</strong> auf der Kerze. So ist sie später unverwechselbar, auch wenn Geschwister eigene Kerzen haben.</p>

                    <h2>Wie viele Symbole sind sinnvoll?</h2>
                    <p>Weniger ist oft mehr. Ein bis drei Motive wirken ruhiger als viele kleine. Ein guter Weg: ein christliches Zeichen wie Kreuz oder Taube, dazu ein Motiv, das zu eurem Kind oder zur Familie passt.</p>

                    <h2>Beispiele aus unserer Werkstatt</h2>
                    <p>Auf den Taufkerzen in unserer <a href="/taufkerzen/">Übersicht</a> seht ihr unter anderem Kreuz, Lebensbaum, Taube, Fisch, Sonne, Herz, Schmetterling, Engel und Blüten. Ihr habt ein anderes Motiv im Kopf? Schickt uns ein Foto oder eine Beschreibung, wir sagen euch, was sich umsetzen lässt.</p>

                    <p>Weiterlesen: <a href="/ratgeber/taufkerze-bedeutung/">Bedeutung und Ablauf</a> und <a href="/ratgeber/taufkerze-wer-kauft/">Wer kauft die Taufkerze?</a></p>
""",
        faq=[
            ("Welche Symbole gehören auf eine Taufkerze?",
             "Vorgeschrieben ist keines. Am häufigsten sind Kreuz, Wasser, Taube und Fisch, dazu Name und Taufdatum."),
            ("Gibt es Unterschiede zwischen katholischen und evangelischen Taufkerzen?",
             "Bei den Symbolen nicht. Kreuz, Wasser, Taube und Fisch werden in beiden Kirchen verwendet."),
            ("Dürfen auch Motive ohne religiöse Bedeutung auf die Kerze?",
             "Ja. Herz, Schmetterling oder Blumen sind beliebt. Viele verbinden sie mit einem christlichen Zeichen wie dem Kreuz."),
        ],
        quellen=[Q_SONNTAG, Q_EV_KERZE, Q_KOELN, Q_KATH],
    ),
]


# ==========================================================================
# Hochzeit
# ==========================================================================
def _hinweis(gespraech):
    return ("Dieser Ratgeber beschreibt verbreitete Bräuche und fasst zusammen, was die unten genannten kirchlichen Seiten dazu sagen. "
            "Abläufe und Gewohnheiten unterscheiden sich von Gemeinde zu Gemeinde. Verbindlich ist, " + gespraech)


THEMEN["hochzeit"] = dict(
    seite="hochzeitskerzen", name="Hochzeitskerzen", gruppe="Hochzeit", eyebrow="Ratgeber Hochzeit",
    knopf="Hochzeitskerze anfragen", knopf2="Unsere Hochzeitskerzen", wahl=["Hochzeit"], wissen="Gut zu wissen rund um die Hochzeitskerze",
    wa="Hallo Monika und Armin, wir interessieren uns für eine Hochzeitskerze.\n\nEure Namen:\nHochzeitsdatum:\nWünsche (Farben, Symbole):",
    cta_title="Eure Hochzeitskerze anfragen", cta_text="Schickt uns eure Namen, das Hochzeitsdatum und eure Wünsche. Wir melden uns mit einem Vorschlag.",
    hinweis=_hinweis("was ihr im Traugespräch mit eurer Pfarrerin oder eurem Pfarrer besprecht."))

# Quellen Hochzeit, abgerufen im Dezember 2026
Q_H_AUGSBURG = ("Bistum Augsburg, Ehe- und Familienseelsorge: Symbole bei der Trauung", "https://hochzeit-kirchlich.de/symbole-bei-der-trauung/")
Q_H_STEIERMARK = ("Katholische Kirche Steiermark: 11 Symbole der Liebe", "https://www.katholische-kirche-steiermark.at/portal/glaubenfeiern/glaubenfeiern/sakramente/ehe/artikelehe/article/649.html")
Q_H_AACHEN = ("Bistum Aachen: Auf dem Weg zur kirchlichen Trauung (PDF)", "https://www.bistum-aachen.de/export/sites/Bistum-Aachen/portal-bistum-aachen/familienarbeit/.galleries/downloads/Auf-dem-Weg-zur-kirchlichen-Trauung-00003.pdf")
Q_H_REGENSBURG = ("Bistum Regensburg: Ehe – Wir heiraten! (PDF)", "https://bistum-regensburg.de/fileadmin/user_upload/240722_Broschuere_Ehe-wir-heiraten.pdf")
Q_H_EV = ("evangelisch.de: Der evangelische Traugottesdienst", "https://www.evangelisch.de/inhalte/113543/23-06-2023/der-evangelische-traugottesdienst")
Q_H_EV_PLANUNG = ("evangelisch.de: Hinweise und Tipps zur Planung der kirchlichen Trauung", "https://www.evangelisch.de/inhalte/113493/16-12-2012/hinweise-und-tipps-zur-planung-der-kirchlichen-trauung")

RATGEBER.append(dict(
    thema="hochzeit",
    slug="hochzeitskerze-bedeutung",
    kurz="Hochzeitskerze: Bedeutung und Ablauf",
    title="Hochzeitskerze: Bedeutung, Ablauf und Gestaltung | Kerzenküche",
    desc="Was bedeutet die Hochzeitskerze, wann wird sie in der Kirche angezündet, und was steht darauf? Was kirchliche Seiten dazu sagen, kurz erklärt.",
    h1="Die Hochzeitskerze: <em>Bedeutung und Ablauf.</em>",
    lead="Die Hochzeitskerze, auch Traukerze oder Brautkerze genannt, ist kein Pflichtteil der Trauung, aber ein Brauch mit langer Geschichte. Hier steht, was sie bedeutet, wann sie angezündet wird und was üblicherweise darauf steht.",
    bild=("hochzeitskerze-blaetterkranz-quer", "Hochzeitskerze mit Namen, Datum und Blätterkranz in Blaugrün und Gold", 1500, 1200),
    text="""
                    <div class="box"><p><strong>Kurz gesagt:</strong> Die Hochzeitskerze ist ein freiwilliger Brauch. In katholischen Trauungen zündet das Paar sie meist nach dem Eheversprechen an der Osterkerze an. Sie steht für die Liebe, die hell und warm macht, und für Gottes Begleitung auf dem gemeinsamen Weg. Üblich sind die Namen, das Hochzeitsdatum und Symbole wie Ringe, Kreuz oder Tauben.</p></div>

                    <h2>Gehört die Hochzeitskerze fest zur Trauung?</h2>
                    <p>Nein. In den Abläufen der katholischen und der evangelischen Trauung, wie kirchliche Seiten sie beschreiben, kommt die Kerze nicht als fester Schritt vor. Eine Broschüre des Bistums Regensburg führt sie ausdrücklich als Möglichkeit auf. Die Ehe- und Familienseelsorge im Bistum Augsburg zählt sie zu den Symbolen, die ihr im Traugespräch besprecht, und schreibt, dass die Kerze seit dem Mittelalter zur Trauungsfeier gehört.</p>
                    <p>Für evangelische Trauungen haben wir keine eigene Regelung gefunden. Das Portal evangelisch.de weist darauf hin, dass der Ablauf viele Variationen kennt. Ob und wie eine Traukerze dazugehört, klärt ihr deshalb am besten direkt mit eurer Pfarrerin oder eurem Pfarrer.</p>

                    <h2>Was bedeutet die Hochzeitskerze?</h2>
                    <p>Die kirchlichen Seiten, die wir gelesen haben, deuten sie ähnlich:</p>
                    <ul>
                        <li><strong>Liebe:</strong> Eine brennende Kerze macht hell und wärmt, und sie gibt dabei etwas von sich her. So beschreiben es das Bistum Aachen und die Katholische Kirche Steiermark.</li>
                        <li><strong>Christus als Licht:</strong> Wird die Kerze an der Osterkerze entzündet, erinnert sie an Jesus Christus, der das Paar begleiten und stärken will.</li>
                        <li><strong>Gottes Begleitung:</strong> Das Bistum Augsburg nennt sie ein Symbol für Gottes Begleitung auf dem Eheweg.</li>
                        <li><strong>Gebet:</strong> Die Flamme steht auch für die Gebete, die für das Paar zum Himmel steigen.</li>
                    </ul>

                    <h2>Wann und woran wird sie angezündet?</h2>
                    <p>Das ist nicht einheitlich. Die Quellen nennen mehrere Wege:</p>
                    <ul>
                        <li><strong>Nach dem Eheversprechen:</strong> Das Paar zündet die Kerze gemeinsam an. Das Bistum Regensburg nennt dafür die Stelle nach der Bestätigung der Vermählung und vor dem Trauungssegen.</li>
                        <li><strong>An der Osterkerze:</strong> Diesen Weg nennen die meisten Quellen. Das Bistum Aachen nennt als Alternative eine Altarkerze.</li>
                        <li><strong>Schon beim Einzug:</strong> Nach dem Bistum Augsburg kann die Kerze auch beim Einzug in die Kirche getragen werden und während der Feier brennen.</li>
                        <li><strong>Mit den Taufkerzen:</strong> Manche Paare bringen ihre eigenen Taufkerzen mit. Das stellt eine Verbindung zwischen Taufe und Eheschließung her.</li>
                    </ul>
                    <p>In den kirchlichen Texten zündet das Paar die Kerze selbst an. Wenn ihr es anders möchtet, sprecht es im Traugespräch an.</p>

                    <h2>Was steht auf einer Hochzeitskerze?</h2>
                    <p>Das Bistum Augsburg beschreibt die typische Hochzeitskerze so: die Namen der Brautleute, das Datum der Trauung und christliche Symbole wie ein Kreuz, zwei weiße Tauben und zwei goldene Ringe. Die Ringe stehen für die Zusammengehörigkeit des Paares. Das Bistum Aachen deutet den Ring als Zeichen für eine Liebe ohne Anfang und Ende.</p>
                    <p>Ihr könnt auch ein eigenes Zeichen wählen. Manche Paare nehmen ein Motiv, das sich auf Einladung, Liedheft und Tischkarten wiederfindet. Unsere <a href="/hochzeitskerzen/">Hochzeitskerzen</a> gestalten wir mit euren Namen und eurem Datum.</p>

                    <h2>Wer besorgt die Hochzeitskerze?</h2>
                    <p>In der Regel das Paar selbst. Die Checkliste des Bistums Aachen führt die Hochzeitskerze unter den Dingen, die ihr zur Trauung mitbringt. Das Bistum Augsburg schreibt, dass viele Paare ihre Kerze selbst gestalten oder sie mit Namen und Datum anfertigen lassen.</p>
                    <p>In evangelischen Gemeinden lohnt die Frage, ob die Gemeinde zur Trauung etwas überreicht. evangelisch.de nennt das als Punkt für die Vorbereitung.</p>

                    <h2>Und nach der Hochzeit?</h2>
                    <p>Die Kerze ist nicht nur für einen Tag gedacht. Die kirchlichen Seiten nennen mehrere Anlässe, sie wieder anzuzünden:</p>
                    <ul>
                        <li><strong>Am Hochzeitstag</strong> und bei Familienfesten, als Erinnerung an die Trauung.</li>
                        <li><strong>In schwierigen Zeiten:</strong> Manche Paare zünden sie an, wenn es etwas zu besprechen gibt.</li>
                        <li><strong>Bei der Taufe der Kinder:</strong> Die Katholische Kirche Steiermark beschreibt, dass an der Hochzeitskerze später die Taufkerzen der Kinder entzündet werden können.</li>
                    </ul>
                    <p>Bittet am Hochzeitstag jemanden, die Kerze nach dem Gottesdienst mitzunehmen.</p>

                    <h2>Standesamt und freie Trauung</h2>
                    <p>Zu Kerzen bei standesamtlichen oder freien Trauungen haben wir keine verlässliche Quelle gefunden. Wenn ihr dort eine Kerze anzünden möchtet, sprecht es vorher mit dem Standesamt oder mit eurer Rednerin oder eurem Redner ab.</p>
""",
    faq=[
        ("Ist die Hochzeitskerze Pflicht?",
         "Nein. Sie ist ein freiwilliger Brauch. Ob und wie sie in den Gottesdienst kommt, besprecht ihr im Traugespräch."),
        ("Was ist der Unterschied zwischen Hochzeitskerze, Traukerze und Brautkerze?",
         "Keiner. Die drei Wörter meinen dieselbe Kerze."),
        ("Wer zündet die Hochzeitskerze an?",
         "In den kirchlichen Beschreibungen zündet das Paar sie gemeinsam an, meist an der Osterkerze."),
        ("Wann sollten wir die Hochzeitskerze bestellen?",
         "Am besten einige Wochen vor der Hochzeit, damit genug Zeit für Absprache und Handarbeit bleibt. Wenn es knapp wird, fragt trotzdem."),
    ],
    quellen=[Q_H_AUGSBURG, Q_H_AACHEN, Q_H_REGENSBURG, Q_H_STEIERMARK, Q_H_EV, Q_H_EV_PLANUNG],
))


# ==========================================================================
# Kommunion und Konfirmation
# ==========================================================================
THEMEN["kommunion"] = dict(
    seite="kommunion-konfirmation", name="Kommunion und Konfirmation", gruppe="Kommunion und Konfirmation", eyebrow="Ratgeber Kommunion und Konfirmation",
    knopf="Kerze anfragen", knopf2="Unsere Kommunionkerzen", wahl=["Kommunion", "Konfirmation"], wissen="Gut zu wissen rund um Kommunion- und Konfirmationskerze",
    wa="Hallo Monika und Armin, ich interessiere mich für eine Kerze zur Kommunion oder Konfirmation.\n\nName des Kindes:\nDatum:\nWünsche (Farben, Symbole):",
    cta_title="Eure Kerze anfragen", cta_text="Schickt uns den Namen, das Datum und eure Wünsche. Wir melden uns mit einem Vorschlag.",
    hinweis=_hinweis("was eure Gemeinde in der Vorbereitung mit euch bespricht."))

# Quellen Kommunion und Konfirmation, abgerufen im Dezember 2026
Q_K_BONI = ("Bonifatiuswerk: Auf dem Weg zur Erstkommunion (Broschüre, PDF)", "https://www.bonifatiuswerk.de/fileadmin/user_upload/bonifatiuswerk/download/infomat_int/Broschuere_Auf_dem_Weg_zur_Erstkommunion_web.pdf")
Q_K_FEST = ("katholisch.de: Ein Fest des Glaubens (Erstkommunion)", "https://katholisch.de/artikel/103-ein-fest-des-glaubens")
Q_K_CHECK = ("katholisch.de: Checkliste Erstkommunion", "https://katholisch.de/artikel/102-checkliste-erstkommunion")
Q_K_KISSLEGG = ("Seelsorgeeinheit Kißlegg (Diözese Rottenburg-Stuttgart): Erstkommunion", "https://se-kisslegg.drs.de/personen/pasorales/erstkommunion.html")
Q_K_JUELICH = ("Pfarrei Heilig Geist Jülich: Fragen und Antworten zur Kommunionkerze (PDF)", "https://www.heilig-geist-juelich.de/wp-content/uploads/2025/09/FAQ-Kommunionkerze.pdf")
Q_K_SYMBOLE = ("katholisch.de: Kreuz, Lamm, IHS und Co.", "https://katholisch.de/artikel/25746-kreuz-lamm-ihs-und-co-motive-fuer-den-blumenteppich-an-fronleichnam")
Q_K_FISCH = ("katholisch.de: Symbole – Das Kreuz mit dem Fisch", "https://katholisch.de/artikel/1827-symbole-das-kreuz-mit-dem-fisch")
Q_K_OSTERKERZE = ("katholisch.de: Die Bedeutung der Osterkerze", "https://katholisch.de/artikel/12960-die-bedeutung-der-osterkerze")
Q_K_EKD = ("EKD: Konfirmation – Basiswissen Glauben", "https://www.ekd.de/Konfirmation-Basiswissen-Glauben-11035.htm")
Q_K_EKHN = ("EKHN: Checkliste zur Konfirmation", "https://www.ekhn.de/themen/konfirmation/konfi-news/checkliste-fuer-ein-unvergessliches-familienfest-zur-konfirmation")
Q_K_SONNTAG = ("Sonntagsblatt: Was ist die Konfirmation?", "https://www.sonntagsblatt.de/artikel/kirche/was-ist-die-konfirmation-herkunft-bedeutung-und-geschichte-der-feier")

RATGEBER.append(dict(
    thema="kommunion",
    slug="kommunionkerze-bedeutung",
    kurz="Kommunionkerze: Bedeutung, Symbole und Ablauf",
    title="Kommunionkerze: Bedeutung, Symbole und Ablauf | Kerzenküche",
    desc="Braucht mein Kind eine eigene Kommunionkerze oder reicht die Taufkerze? Wer besorgt sie, was bedeuten Kelch, Fisch und Kreuz? Mit Quellen erklärt.",
    h1="Die Kommunionkerze: <em>Bedeutung und Symbole.</em>",
    lead="Zur Erstkommunion gehört in vielen Gemeinden eine Kerze. Manche Kinder bekommen eine neue, andere bringen ihre Taufkerze mit. Hier steht, was die Kerze bedeutet, wer sie besorgt und welche Symbole passen.",
    bild=("kommunionkerze-holy-communion", "Kommunionkerze „Holy Communion“ in Rosa und Lila", 1200, 1500),
    text="""
                    <div class="box"><p><strong>Kurz gesagt:</strong> Eine feste Vorschrift zur Kommunionkerze gibt es nicht. Je nach Gemeinde wird eine neue Kerze gestaltet oder die Taufkerze noch einmal verwendet. Sie brennt in vielen Gemeinden, wenn die Kinder ihr Taufversprechen erneuern, und erinnert daran, dass Christus das Licht der Welt ist. Fragt früh nach, wie es eure Gemeinde handhabt.</p></div>

                    <h2>Neue Kerze oder Taufkerze?</h2>
                    <p>Beides kommt vor. Das Bonifatiuswerk beschreibt in seiner Broschüre zur Erstkommunion, dass manchmal eigens eine Kerze gestaltet und manchmal die Taufkerze noch einmal verwendet wird. In unserer Diözese Rottenburg-Stuttgart schreibt zum Beispiel die Seelsorgeeinheit Kißlegg, dass entweder die Rückseite der Taufkerze gestaltet oder eine neue Kerze genommen werden kann.</p>
                    <p>Der Grund für die Verbindung zur Taufe: Bei der Taufe haben Eltern und Paten den Glauben für das Kind bekannt. Bei der Erstkommunion sagen die Kinder selbst Ja dazu. katholisch.de schreibt, dass diese Verbindung auch durch die weißen Kleider und die Kerzen sichtbar wird.</p>

                    <h2>Was bedeutet die Kommunionkerze?</h2>
                    <p>Sie erinnert an die zentrale Botschaft des christlichen Glaubens: Christus ist das Licht der Welt. So fasst es das Bonifatiuswerk zusammen. Wie die Taufkerze wird sie in vielen Gemeinden an der Osterkerze entzündet.</p>

                    <h2>Wann brennt sie im Gottesdienst?</h2>
                    <p>Das regelt jede Gemeinde selbst. Eine Pfarrei im Bistum Aachen beschreibt den Ablauf so: Die Kinder ziehen mit ihren Kerzen in die Kirche ein, die Kerzen stehen während der Messe sichtbar im Altarraum, und sie brennen, wenn die Kinder ihr Taufversprechen erneuern. Wie die Kinder die Kerze tragen und abstellen, wird meist bei der Probe geübt.</p>

                    <h2>Wer besorgt die Kommunionkerze?</h2>
                    <p>Auch das ist von Ort zu Ort verschieden. In den Quellen finden sich drei Wege:</p>
                    <ul>
                        <li><strong>Die Familie kümmert sich selbst.</strong> So bittet es zum Beispiel die Seelsorgeeinheit Kißlegg.</li>
                        <li><strong>Die Pfarrei bestellt Kerzen für alle Kinder</strong>, und die Familien verzieren sie.</li>
                        <li><strong>Die Kinder gestalten ihre Kerze gemeinsam</strong> in der Vorbereitungsgruppe. katholisch.de nennt das als häufigen Weg.</li>
                    </ul>
                    <p>Fragt deshalb bei der Anmeldung oder beim ersten Elternabend nach, bevor ihr eine Kerze bestellt. Wenn mehrere Familien zusammen bestellen möchten, hilft unsere Seite zur <a href="/sammelbestellung/">Sammelbestellung</a>.</p>

                    <h2>Worauf ihr bei der Kerze achten solltet</h2>
                    <ul>
                        <li><strong>Größe:</strong> Euer Kind soll die Kerze gut tragen können. Die Seelsorgeeinheit Kißlegg macht keine Vorgaben zu Größe und Form. Andere Gemeinden können das anders halten.</li>
                        <li><strong>Platz zum Halten:</strong> Eine Pfarrei rät, unten etwa eine Kinderhand breit frei zu lassen und oben einige Zentimeter, damit die Verzierung beim Abbrennen nicht gleich verschwindet.</li>
                        <li><strong>Ständer:</strong> Fragt, ob die Kerze im Gottesdienst in einen Ständer gestellt wird und was dafür nötig ist.</li>
                        <li><strong>Name und Datum:</strong> Prüft die Schreibweise und das Datum der Feier, bevor ihr bestellt.</li>
                    </ul>

                    <h2>Symbole und was sie bedeuten</h2>
                    <p>Auf die Kommunionkerze gehören Motive, die mit dem Fest zu tun haben. Diese Deutungen stehen bei katholisch.de:</p>
                    <ul>
                        <li><strong>Kreuz:</strong> das wichtigste christliche Zeichen. Es steht für Tod und Auferstehung Jesu.</li>
                        <li><strong>Kelch, Brot und Trauben:</strong> Sie erinnern an das Letzte Abendmahl, bei dem Jesus mit seinen Jüngern Brot und Wein geteilt hat.</li>
                        <li><strong>Fisch:</strong> ein Erkennungszeichen der frühen Christen. Das griechische Wort für Fisch ergibt ein kurzes Glaubensbekenntnis.</li>
                        <li><strong>Taube:</strong> ein Zeichen für den Heiligen Geist.</li>
                        <li><strong>Lamm:</strong> seit alter Zeit ein Bild für Christus.</li>
                        <li><strong>IHS:</strong> die ersten drei Buchstaben des Namens Jesu in griechischer Schrift.</li>
                        <li><strong>Alpha und Omega:</strong> der erste und der letzte Buchstabe des griechischen Alphabets, als Zeichen für Anfang und Ende.</li>
                    </ul>
                    <p>Beliebt sind außerdem Regenbogen, Sonne und Lebensbaum. Auf unseren <a href="/kommunion-konfirmation/">Kommunionkerzen</a> seht ihr zum Beispiel Kelch, Fische, Kreuz und Regenbogen.</p>

                    <h2>Wann ist die Erstkommunion?</h2>
                    <p>Traditionell am Weißen Sonntag, dem ersten Sonntag nach Ostern. Festgeschrieben ist der Termin nicht, viele Gemeinden feiern an einem anderen Sonntag der Osterzeit. Die Kinder sind in der Regel in der dritten Klasse.</p>

                    <h2>Und die Konfirmationskerze?</h2>
                    <p>In der evangelischen Kirche ist die Kerze zur Konfirmation ein verbreiteter Brauch, aber kein fester Bestandteil. Die EKD schreibt, dass Konfirmandinnen und Konfirmanden oft eine Kerze gestalten oder geschenkt bekommen und dass sie im Gottesdienst an der Osterkerze entzündet wird. Als Erinnerung an die Taufe bringen viele auch ihre Taufkerze mit.</p>
                    <p>Ob eine Kerze dazugehört, hängt von der Gemeinde ab. Für Württemberg haben wir dazu keine eigene Regelung gefunden. Fragt am besten im Pfarramt oder im Konfirmandenunterricht nach. Konfirmiert wird meist mit etwa 14 Jahren im Frühjahr, den Termin legt die Kirchengemeinde fest.</p>

                    <h2>Nach dem Fest</h2>
                    <p>Die Kerze kommt mit zur Familienfeier und kann dort in der Mitte des Tisches stehen. Das Bonifatiuswerk regt an, sie jedes Jahr am Jahrestag der Erstkommunion wieder anzuzünden.</p>
""",
    faq=[
        ("Braucht mein Kind eine eigene Kommunionkerze?",
         "Das hängt von der Gemeinde ab. Manche Gemeinden verwenden die Taufkerze noch einmal, andere wünschen eine neue Kerze oder bestellen sie für alle Kinder. Fragt bei der Anmeldung nach."),
        ("Wer kauft die Kommunionkerze?",
         "Je nach Gemeinde die Familie selbst oder die Pfarrei für alle Kinder. In manchen Gruppen gestalten die Kinder ihre Kerze gemeinsam."),
        ("Welche Symbole passen auf eine Kommunionkerze?",
         "Motive, die mit dem Fest zu tun haben: Kreuz, Kelch, Brot und Trauben, Fisch oder Taube. Dazu kommen der Name des Kindes und das Datum der Feier."),
        ("Gibt es auch Kerzen zur Konfirmation?",
         "Ja, als verbreiteten Brauch. Nach der EKD gestalten Konfirmandinnen und Konfirmanden oft eine Kerze oder bekommen sie geschenkt. Ob das bei euch üblich ist, weiß euer Pfarramt."),
        ("Wann sollten wir bestellen?",
         "Am besten einige Wochen vor dem Fest. Rund um Ostern ist bei uns viel zu tun, meldet euch deshalb früh. Wenn es knapp wird, fragt trotzdem."),
    ],
    quellen=[Q_K_BONI, Q_K_FEST, Q_K_CHECK, Q_K_KISSLEGG, Q_K_JUELICH, Q_K_SYMBOLE, Q_K_FISCH, Q_K_OSTERKERZE, Q_K_EKD, Q_K_EKHN, Q_K_SONNTAG],
))


# ==========================================================================
# Trauer und Gedenken
# ==========================================================================
THEMEN["trauer"] = dict(
    seite="trauerkerzen", name="Trauerkerzen", gruppe="Trauer und Gedenken", eyebrow="Ratgeber Trauer und Gedenken",
    knopf="Gedenkkerze anfragen", knopf2="Unsere Trauerkerzen", wahl=["Trauer"], wissen="Gut zu wissen rund um die Gedenkkerze",
    wa="Hallo Monika und Armin, ich möchte eine Gedenkkerze anfragen.\n\nName:\nLebensdaten:\nWünsche (Farben, Symbole):",
    cta_title="Eine Gedenkkerze anfragen", cta_text="Schreibt uns den Namen, die Lebensdaten und was euch wichtig ist. Wir melden uns in Ruhe mit einem Vorschlag.",
    hinweis=("Dieser Ratgeber beschreibt verbreitete Bräuche und fasst zusammen, was die unten genannten kirchlichen Seiten dazu sagen. "
             "Abläufe und Gewohnheiten unterscheiden sich von Gemeinde zu Gemeinde. Was bei einer Trauerfeier möglich ist, besprecht ihr mit eurem Pfarramt und dem Bestattungshaus. "
             "Der Text ersetzt keine Trauerbegleitung."))

# Quellen Trauer, abgerufen im Dezember 2026
Q_T_DBK = ("Deutsche Bischofskonferenz: Die kirchliche Begräbnisfeier. Pastorale Einführung (Arbeitshilfen 232, PDF)", "https://www.erzbistum-koeln.de/export/sites/ebkportal/publikationen/.content/.galleries/downloads/glaube-spiritualitaet/kirchliche-begraebnisfeier.pdf")
Q_T_OSTERKERZE = ("katholisch.de: Die Bedeutung der Osterkerze", "https://www.katholisch.de/artikel/12960-die-bedeutung-der-osterkerze")
Q_T_LICHTER = ("katholisch.de: Lichter für die Toten (Allerheiligen und Allerseelen)", "https://www.katholisch.de/kirche-erklaert/feiertage-und-feste/allerheiligen-und-allerseelen/lichter-fuer-die-toten")
Q_T_SYMBOLE = ("Erzbistum Köln: Symbole in der Bestattungskultur", "https://www.erzbistum-koeln.de/seelsorge_und_glaube/abschied-und-trost/tod-bestattung/kirchliches-begraebnis/symbole-in-der-bestattungskultur/index.html")
Q_T_DOMRADIO = ("Domradio: Was Anker und Zapfen als Grabsymbole bedeuten", "https://www.domradio.de/artikel/was-anker-und-zapfen-als-grabsymbole-bedeuten")
Q_T_BAYERN = ("Evangelisch-Lutherische Kirche in Bayern: Was passiert nach der Bestattung?", "https://bestattung.bayern-evangelisch.de/kirchliche-bestattung/was-passiert-nach-der-bestattung.php")
Q_T_ELKWUE = ("Evangelische Landeskirche in Württemberg: Gottesdienstbuch Bestattung, Abschiedssegen (PDF)", "https://www.elk-wue.de/fileadmin/Downloads/Glauben/Feiern/Bestattungsagende/Gottesdienstbuch_Bestattung_S._19-32_Abschiedssegen.pdf")
Q_T_DRS = ("Diözese Rottenburg-Stuttgart: Der Trauer Raum geben", "https://www.drs.de/aktuelles/der-trauer-raum-geben/")
Q_T_LINZ = ("Diözese Linz: Sternenkinder. Leitfaden für Gedenkstätten (PDF)", "https://dioezese-linz.at/dl/ttKpJKJknLKMLJqx4KJK/Leitfaden_Sternenkinder_pdf")
Q_T_LICHT = ("katholisch.de: Licht bringt Geborgenheit", "https://www.katholisch.de/artikel/1852-licht-bringt-geborgenheit")
Q_T_GEDENKTAGE = ("Erzbistum Köln: Kirchliche Gedenktage (Sechswochenamt, Jahrgedächtnis)", "https://www.erzbistum-koeln.de/seelsorge_und_glaube/abschied-und-trost/erinnern-gedenken/kirchliche-gedenktage/index.html")
Q_T_WCL = ("evangelisch.de: Weltweiter Gedenktag für verstorbene Kinder", "https://www.evangelisch.de/inhalte/179606/13-12-2020/weltweiter-gedenktag-angehoerige-erinnern-verstorbenen-kinder-sternenkinder-worldwide-candle-light")

RATGEBER.append(dict(
    thema="trauer",
    slug="gedenkkerze-bedeutung",
    kurz="Gedenkkerze: Bedeutung, Symbole und Gedenktage",
    title="Trauerkerze und Gedenkkerze: Bedeutung, Symbole, Gedenktage | Kerzenküche",
    desc="Warum zünden wir für Verstorbene eine Kerze an? Was das Licht bedeutet, welche Symbole passen und an welchen Tagen der Toten gedacht wird.",
    h1="Die Gedenkkerze: <em>ein Licht zur Erinnerung.</em>",
    lead="Für einen Menschen, der fehlt, eine Kerze anzuzünden, ist eines der ältesten Zeichen des Gedenkens. Hier steht, was das Licht im christlichen Verständnis bedeutet, welche Symbole dazu passen und an welchen Tagen der Verstorbenen gedacht wird.",
    bild=("trauerkerze-fuer-immer-in-unserem-herzen-quer", "Trauerkerze mit goldenem Kreuz: „Für immer in unserem Herzen“", 1500, 1200),
    text="""
                    <div class="box"><p><strong>Kurz gesagt:</strong> Im christlichen Verständnis steht das Kerzenlicht für die Hoffnung, dass der Tod nicht das Ende ist. Bei kirchlichen Begräbnisfeiern brennt deshalb die Osterkerze. Eine persönliche Gedenkkerze mit dem Namen bringt dieses Licht nach Hause. Was darauf steht und wann ihr sie anzündet, entscheidet ihr selbst.</p></div>

                    <h2>Was bedeutet das Licht?</h2>
                    <p>In der katholischen Begräbnisfeier hat die Osterkerze einen festen Platz. Die Deutsche Bischofskonferenz schreibt, dass sie gut sichtbar aufgestellt werden soll, weil sie den Zusammenhang von Taufe, Sterben und Auferstehen zeigt. Steht der Sarg in der Kirche, steht die Osterkerze bei ihm. katholisch.de deutet sie als Zeichen für Christus, der den Tod überwunden hat.</p>
                    <p>Auch die evangelische Kirche kennt dieses Zeichen. Das Gottesdienstbuch der württembergischen Landeskirche sieht vor, dass bei einer Verstorbenen oder einem Verstorbenen eine Kerze angezündet werden kann, etwa die Taufkerze oder eine Osterkerze. Es nennt ihr Licht ein Zeichen für das Osterlicht und das Licht des ewigen Lebens.</p>
                    <p>Dass Lichter an Gräbern stehen, ist sehr alt. Nach katholisch.de wurden schon in der Antike Lampen an Gräbern aufgehängt. Die Grablichter von heute knüpfen daran an.</p>

                    <h2>Eine Kerze mit dem Namen</h2>
                    <p>Ein Beispiel aus unserer Diözese zeigt, was eine persönliche Kerze bedeuten kann. Bei Gedenkfeiern einer Klinikseelsorge in der Diözese Rottenburg-Stuttgart zündeten Angehörige für ihre Verstorbenen eine Kerze an der Osterkerze an. Die Kerzen trugen den Namen und durften mit nach Hause genommen werden. Der Seelsorger beschreibt das als Brücke zwischen der Feier und dem Ort, an dem die Angehörigen leben.</p>
                    <p>Eine feste Regel, was auf einer Gedenkkerze steht, gibt es nicht. Wir gestalten unsere <a href="/trauerkerzen/">Trauerkerzen</a> mit dem Namen, den Lebensdaten und einem Symbol, das zu dem Menschen passt. Alles Weitere besprechen wir in Ruhe mit euch.</p>

                    <h2>Symbole und was sie bedeuten</h2>
                    <p>Diese Deutungen stammen vom Erzbistum Köln und aus einem Beitrag von Domradio über Grabsymbole:</p>
                    <ul>
                        <li><strong>Kreuz:</strong> das wichtigste christliche Zeichen. Es steht für die Hoffnung, dass der Tod ein Tor zu neuem Leben ist.</li>
                        <li><strong>Engel:</strong> Sie gelten als Boten und Tröster. Dahinter steht die Vorstellung, dass Engel die Verstorbenen begleiten.</li>
                        <li><strong>Baum:</strong> Er verliert im Winter die Blätter und treibt im Frühling neu aus. So steht er für den Glauben an neues Leben.</li>
                        <li><strong>Rose:</strong> ein Zeichen für eine Liebe, die den Tod überdauert.</li>
                        <li><strong>Ähren:</strong> Sie erinnern an das Wort Jesu vom Weizenkorn (Johannes 12,24).</li>
                        <li><strong>Schmetterling:</strong> ein altes Zeichen für die Verwandlung in neues Leben.</li>
                        <li><strong>Alpha und Omega:</strong> der erste und der letzte Buchstabe des griechischen Alphabets, als Zeichen für Anfang und Vollendung.</li>
                    </ul>
                    <p>Ihr müsst kein kirchliches Symbol wählen. Manchmal passt ein Zeichen besser, das an ein Hobby, an die Heimat oder an eine gemeinsame Erinnerung denken lässt.</p>

                    <h2>Tage des Gedenkens</h2>
                    <ul>
                        <li><strong>Allerheiligen und Allerseelen (1. und 2. November):</strong> In der katholischen Kirche ist Allerseelen der Gedenktag für die Verstorbenen. Die Gräber werden geschmückt und gesegnet, auf den Friedhöfen brennen Lichter.</li>
                        <li><strong>Ewigkeitssonntag, auch Totensonntag:</strong> Evangelische Gemeinden gedenken der Verstorbenen am Sonntag vor dem ersten Advent. In vielen Gottesdiensten werden die Namen verlesen und Kerzen für sie angezündet.</li>
                        <li><strong>Sechswochenamt und Jahrgedächtnis:</strong> Nach altem katholischem Brauch kommen Angehörige sechs Wochen nach dem Tod und nach einem Jahr noch einmal zu einem Gottesdienst zusammen.</li>
                        <li><strong>Zweiter Sonntag im Dezember:</strong> Am weltweiten Gedenktag für verstorbene Kinder stellen Angehörige um 19 Uhr eine brennende Kerze ins Fenster.</li>
                    </ul>
                    <p>Manche zünden ihre Kerze auch am Geburtstag oder am Todestag an, oder einfach dann, wenn sie an den Menschen denken. Dafür gibt es keine Vorgabe.</p>

                    <h2>Für Sternenkinder</h2>
                    <p>Als Sternenkinder werden Kinder bezeichnet, die in der Schwangerschaft, bei der Geburt oder kurz danach sterben. Ein Leitfaden der Diözese Linz nennt das Anzünden einer Kerze als eine Form, Trauer und Hoffnung auszudrücken, und regt an, an Allerseelen auch für diese Kinder ein Licht anzuzünden. Als Gedenktage nennt er den 15. Oktober und den zweiten Sonntag im Dezember.</p>

                    <h2>Warum ein kleines Ritual gut tun kann</h2>
                    <p>Kirchliche Trauerbegleiter beschreiben Rituale als etwas, das Halt geben kann. Der Leitfaden der Diözese Linz spricht davon, dass sie der Trauer einen Rahmen setzen, und davon, dass schlichte, wiederholbare Handlungen wie das Anzünden einer Kerze das Gefühl geben können, etwas tun zu können.</p>
                    <p>Derselbe Leitfaden betont, dass niemand zu einem Ritual gedrängt werden darf. Jeder Mensch trauert anders. Wenn die Trauer sehr schwer wird, sind Seelsorge und Trauerbegleitung für euch da.</p>

                    <h2>Bei der Trauerfeier</h2>
                    <p>Ob eine persönliche Kerze bei der Trauerfeier brennen kann, hängt vom Ort ab. Fragt das Pfarramt und das Bestattungshaus, bevor ihr sie mitbringt. Zu Hause sollte die Kerze auf einer festen, feuerfesten Unterlage stehen und nie unbeaufsichtigt brennen.</p>
""",
    faq=[
        ("Was ist der Unterschied zwischen Trauerkerze und Gedenkkerze?",
         "Die Wörter werden meist gleich verwendet. Beide meinen eine Kerze, die an einen verstorbenen Menschen erinnert."),
        ("Was steht auf einer Gedenkkerze?",
         "Eine feste Regel gibt es nicht. Wir gestalten sie mit dem Namen, den Lebensdaten und einem Symbol. Was dazu passt, besprechen wir mit euch."),
        ("Kann ich eine Gedenkkerze verschenken?",
         "Ja. Fragt vorher nach der genauen Schreibweise des Namens und den Daten. Wenn ihr unsicher seid, ob die Familie ein religiöses Symbol möchte, wählt ein schlichtes Motiv."),
        ("Wie schnell ist eine Gedenkkerze fertig?",
         "Das hängt davon ab, wie viel gerade in der Werkstatt ansteht. Ruft am besten kurz an, wenn es eilt. Wir sagen euch ehrlich, was möglich ist."),
    ],
    quellen=[Q_T_DBK, Q_T_OSTERKERZE, Q_T_LICHT, Q_T_LICHTER, Q_T_GEDENKTAGE, Q_T_ELKWUE, Q_T_DRS, Q_T_SYMBOLE, Q_T_DOMRADIO, Q_T_BAYERN, Q_T_LINZ, Q_T_WCL],
))
