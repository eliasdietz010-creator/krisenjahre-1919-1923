# -*- coding: utf-8 -*-
import re


def rep(s, old, new, name):
    n = s.count(old)
    print('REP ' + name + ' count=' + str(n))
    if n != 1:
        raise SystemExit('FAIL ' + name + ' count=' + str(n))
    return s.replace(old, new, 1)


def resub(s, pat, new, name):
    rx = re.compile(pat, re.S)
    n = len(rx.findall(s))
    print('REP ' + name + ' count=' + str(n))
    if n != 1:
        raise SystemExit('FAIL ' + name + ' count=' + str(n))
    return rx.sub(lambda m: new, s, count=1)


html = open('index.html', encoding='utf-8').read()
html = resub(html,
    r"<p class='note'>Das Plakat-PDF hat <b>zwei Seiten</b>:.*?</p>",
    "<p class='note'>Das Plakat ist ein <b>einzelnes A4-Blatt</b> mit Zeitstrahl oben, fünf freien Krisen-Karten (keine Tabelle) und einem Zahlenband mit drei Schaubildern – Brotpreis-Balken (logarithmisch), Dollarkurs-Kurve (linear von 0 bis 4,2 Billionen Mark) und Mordstatistik als Punktraster (354 : 22). Jede Karte hat ein Foto, Ursachen, Verlauf, Folgen und einen roten Merksatz. Die Bilder sind fünf Archivfotos aus dem Bundesarchiv und eine KI-Illustration zur Mordszene. Die Word-Datei enthält alle Prompts, Antworten und Quellen.</p>",
    'site_dlnote')
html = rep(html,
    '>Plakat als PDF herunterladen (2 Seiten, A4)</a>',
    '>Plakat als PDF herunterladen (1 Blatt, A4)</a>',
    'site_dlbtn')
html = rep(html,
    "<p class='dlmeta'>PDF: 2 Seiten (Plakat + Bildteil) · Word: Fassung 9 mit vollständigem Prompt-Protokoll · Stand: 15. Dezember 2026</p>",
    "<p class='dlmeta'>PDF: 1 Blatt (A4) · Word: Fassung 10 mit vollständigem Prompt-Protokoll · Stand: 15. Dezember 2026</p>",
    'site_dlmeta')
html = rep(html,
    ">PDF (2 Seiten)</a>",
    ">PDF (1 Blatt)</a>",
    'site_footer_pdf')
html = rep(html,
    'Die Prompts 1, 2, 7–13 und 15–20 sind die Originalformulierungen',
    'Die Prompts 1, 2, 7–13 und 15–21 sind die Originalformulierungen',
    'site_promptnote')
html = rep(html,
    'Word Fassung 9</td></tr>',
    'Word Fassung 9</td></tr>\n<tr><td class=\'n\'>21</td><td>„Mach bitte aus den 2 Blättern ein richtiges plakat keine tabelle und 1 blatt“</td><td>Ein-Blatt-Poster: fünf freie Krisen-Karten mit Fotos statt Matrix-Tabelle, zweite Seite entfernt, Zahlenband und Zeitstrahl auf einem A4-Blatt; Word Fassung 10</td></tr>',
    'site_promptrow')
html = rep(html,
    'Seite 1 zeigt alle fünf Archivfotos, Seite 2 vier davon und die KI-Illustration; jeder Ausschnitt ist mit „ARCHIV“ oder „KI-BILD“ gestempelt.',
    'Alle fünf Archivfotos und die KI-Illustration stehen auf dem einen A4-Blatt in den fünf Krisen-Karten; jeder Ausschnitt ist mit „ARCHIV“ oder „KI-BILD“ gestempelt.',
    'site_bildnachweis')
html = rep(html,
    'Die PDF-Bilder sind fünf belegte Archivfotos aus dem Bundesarchiv (CC BY-SA 3.0 DE) und eine KI-Illustration; Seite 1 zeigt alle fünf Archivfotos, Seite 2 vier davon und die KI-Illustration; jeder Ausschnitt trägt den Stempel „ARCHIV“ oder „KI-BILD“, der Bildnachweis steht auf Seite 2.',
    'Die PDF-Bilder sind fünf belegte Archivfotos aus dem Bundesarchiv (CC BY-SA 3.0 DE) und eine KI-Illustration; alle stehen auf dem einen A4-Blatt in den fünf Krisen-Karten; jeder Ausschnitt trägt den Stempel „ARCHIV“ oder „KI-BILD“, der Bildnachweis steht im Fuß.',
    'site_pruef_bilder')
html = rep(html,
    'Der Kasten „Hinweis zur Quellenkritik“ ist von Seite 2 entfernt, weil die Aufgabenstellung ihn nicht verlangt; die Legende der Bildzeichen bleibt, und die Bildnachweise stehen weiter auf Seite 2.',
    'Der Kasten „Hinweis zur Quellenkritik“ ist entfernt, weil die Aufgabenstellung ihn nicht verlangt; die Legende der Bildzeichen steht unten auf dem Plakat, und die Bildnachweise stehen im Fuß.',
    'site_pruef_kasten')

doc = open('Antworten-und-Prompts.doc', encoding='utf-8').read()
doc = rep(doc, 'Stand: 15. Dezember 2026 · Fassung 9', 'Stand: 15. Dezember 2026 · Fassung 10', 'doc_meta')
doc = rep(doc, 'Plakat: A4-PDF mit zwei Seiten, im Render-Build mit pdfkit gesetzt', 'Plakat: A4-PDF mit einem Blatt, im Render-Build mit pdfkit gesetzt', 'doc_intro')
doc = rep(doc,
    "<p class='small'>In der Tabelle in Teil C sind die letzten sieben Nachrichten als Nr. 14–20 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>",
    "<p><b>18.</b> (Ein-Blatt-Poster)</p>\n<div class='prompt'>„Mach bitte aus den 2 Blättern ein richtiges plakat keine tabelle und 1 blatt“</div>\n<p class='small'>In der Tabelle in Teil C sind die letzten acht Nachrichten als Nr. 14–21 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>",
    'doc_teilA')
doc = rep(doc,
    'Antwort 17 beschreibt den Download-Fix für den Schul-Laptop.</p>',
    'Antwort 17 beschreibt den Download-Fix für den Schul-Laptop. Antwort 18 beschreibt das Ein-Blatt-Poster mit Karten statt Tabelle.</p>',
    'doc_teilBintro')
answer18 = '''<h3>Antwort 18 – Ein Blatt, freie Karten statt Tabelle</h3>
<div class='answer'>
<p>Das PDF ist jetzt <b>ein einziges A4-Blatt</b>. Die zweite Bildseite und die Matrix-Tabelle sind entfernt.</p>
<p><b>Aufbau des Posters:</b></p>
<ul>
<li>Oben: Schlagzeile „Krisenjahre 1919–1923“, Untertitel und Zeitstrahl mit sechs Daten.</li>
<li>Mitte: fünf freie Krisen-Karten – Kapp-Putsch, Politische Morde, Ruhrbesetzung, Hyperinflation und Hitlerputsch. Jede Karte hat ein Foto bzw. eine KI-Illustration, eine rote Nummer, Titel, Datum und die Abschnitte Ursachen, Verlauf, Folgen sowie einen roten Merksatz. Die Fotos stehen abwechselnd links und rechts, die Hitlerputsch-Karte läuft über die volle Breite.</li>
<li>Unten: das Zahlenband „Der Absturz in Zahlen“ mit Brotpreis-Balken (logarithmisch), Dollarkurs-Kurve (linear 0–4,2 Billionen Mark) und Mordstatistik-Punktraster (354 : 22), Schlusszitat, Stempel „GEPRÜFT · 15. DEZ. 2026“, Legende ARCHIV / KI-BILD und Quellen.</li>
</ul>
<p><b>Bilder:</b> fünf Archivfotos aus dem Bundesarchiv (Kapp-Putsch, Rathenau-Porträt, Ruhrbesetzung, Hyperinflation, Odeonsplatz) und eine KI-Illustration zur Mordszene.</p>
<p><b>Geprüft:</b> Build auf Render: <i>FONTS_OK=4/4</i>, <i>IMAGES_OK=6/6</i>, <i>PDF_PAGES=1</i>, <i>POSTER_CHECK_FIT=OK</i>, <i>POSTER_CHECK_CARDS=OK</i>; Karten von 153 bis 645 pt, Band ab 654 pt, Legende 764 pt, Fußzeile 790 pt. Eine Sichtprüfung am Bildschirm war nicht möglich, weil der Computer in diesem Durchgang nicht erreichbar war.</p>
</div>

'''
doc = rep(doc, "<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", answer18 + "<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", 'doc_teilB')
doc = rep(doc,
    'Fassung 9</td></tr>',
    'Fassung 9</td></tr>\n<tr><td>21</td><td>„Mach bitte aus den 2 Blättern ein richtiges plakat keine tabelle und 1 blatt“</td><td>Ein-Blatt-Poster mit fünf freien Krisen-Karten und Fotos statt Matrix-Tabelle; zweite Seite entfernt; Fassung 10</td></tr>',
    'doc_teilC')
doc = rep(doc,
    'Seite 1 zeigt alle fünf Archivfotos, Seite 2 vier davon und die KI-Illustration als gealterte, gerissene Zeitungsausschnitte; jeder Ausschnitt trägt den Stempel „ARCHIV“ oder „KI-BILD“.',
    'Alle fünf Archivfotos und die KI-Illustration stehen auf dem einen A4-Blatt in den fünf Krisen-Karten; jeder Ausschnitt trägt den Stempel „ARCHIV“ oder „KI-BILD“.',
    'doc_bildnachweis')
doc = rep(doc,
    '<li>PDF von der Website laden (2 Seiten: Plakat + Bildteil) und beide Seiten ausdrucken; dabei die Reißkanten und den Beschnitt der fünf Motive prüfen.</li>',
    '<li>PDF von der Website laden (1 Blatt, A4) und ausdrucken; dabei die fünf Krisen-Karten, die Fotos und das Zahlenband prüfen.</li>',
    'doc_offen')

open('index.html', 'w', encoding='utf-8', newline='').write(html)
open('Antworten-und-Prompts.doc', 'w', encoding='utf-8', newline='').write(doc)
print('SITE_WRITTEN')
print('DOC_WRITTEN')
print('FERTIG')
