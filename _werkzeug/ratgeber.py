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

RATGEBER = [
    dict(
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
