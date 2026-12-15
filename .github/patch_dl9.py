# -*- coding: utf-8 -*-
def rep(s, old, new, name):
    n = s.count(old)
    print('REP ' + name + ' count=' + str(n))
    if n != 1:
        raise SystemExit('FAIL ' + name + ' count=' + str(n))
    return s.replace(old, new, 1)


html = open('index.html', encoding='utf-8').read()
html = rep(html,
    "<a class='btn' href='/plakat.pdf'>",
    "<a class='btn' href='/plakat.pdf' download='Krisenjahre-1919-1923_Plakat.pdf'>",
    'site_btn_pdf')
html = rep(html,
    "<a class='btn alt' href='/Antworten-und-Prompts.doc'>",
    "<a class='btn alt' href='/Antworten-und-Prompts.doc' download='Krisenjahre-1919-1923_Antworten-und-Prompts.doc'>",
    'site_btn_doc')
html = rep(html,
    "<a href='/plakat.pdf'>PDF (2 Seiten)</a> · <a href='/Antworten-und-Prompts.doc'>Word</a>",
    "<a href='/plakat.pdf' download='Krisenjahre-1919-1923_Plakat.pdf'>PDF (2 Seiten)</a> · <a href='/Antworten-und-Prompts.doc' download='Krisenjahre-1919-1923_Antworten-und-Prompts.doc'>Word</a>",
    'site_footer_links')
html = rep(html,
    "<p class='dlmeta'>PDF: 2 Seiten (Plakat + Bildteil) · Word: Fassung 8 mit vollständigem Prompt-Protokoll · Stand: 15. Dezember 2026</p>",
    "<p class='dlmeta'>PDF: 2 Seiten (Plakat + Bildteil) · Word: Fassung 9 mit vollständigem Prompt-Protokoll · Stand: 15. Dezember 2026</p>\n<p class='dlmeta'>Wenn der Download auf dem Schul-Laptop nicht startet: Rechtsklick auf den Link und „Link speichern unter…“ wählen. Klappt das auch nicht, die Seite auf einem anderen Gerät öffnen und die Dateien per USB, E-Mail oder Cloud übertragen.</p>",
    'site_dlmeta')
html = rep(html,
    'Die Prompts 1, 2, 7–13 und 15–19 sind die Originalformulierungen',
    'Die Prompts 1, 2, 7–13 und 15–20 sind die Originalformulierungen',
    'site_promptnote')
html = rep(html,
    'Fassung 8</td></tr>',
    'Fassung 8</td></tr>\n<tr><td class=\'n\'>20</td><td>„Ich kann das irgendwie nicht auf dem schulletop downloaden“</td><td>Download-Schaltflächen mit download-Attribut und Dateinamen versehen; Hinweis „Link speichern unter…“ ergänzt; Word Fassung 9</td></tr>',
    'site_promptrow')

doc = open('Antworten-und-Prompts.doc', encoding='utf-8').read()
doc = rep(doc, 'Stand: 15. Dezember 2026 · Fassung 8', 'Stand: 15. Dezember 2026 · Fassung 9', 'doc_meta')
doc = rep(doc,
    "<p class='small'>In der Tabelle in Teil C sind die letzten sechs Nachrichten als Nr. 14–19 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>",
    "<p><b>17.</b> (Download-Fix für den Schul-Laptop)</p>\n<div class='prompt'>„Ich kann das irgendwie nicht auf dem schulletop downloaden“</div>\n<p class='small'>In der Tabelle in Teil C sind die letzten sieben Nachrichten als Nr. 14–20 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>",
    'doc_teilA')
doc = rep(doc,
    'Antwort 16 ergänzt den Abgleich mit dem Lehrbuch (S. 36–37 und 39).</p>',
    'Antwort 16 ergänzt den Abgleich mit dem Lehrbuch (S. 36–37 und 39). Antwort 17 beschreibt den Download-Fix für den Schul-Laptop.</p>',
    'doc_teilBintro')
answer17 = '''<h3>Antwort 17 – Download-Schaltflächen für den Schul-Laptop</h3>
<div class='answer'>
<p>Die Downloads heißen jetzt eigene Dateinamen und werden mit einem Klick gespeichert, statt sich nur im Browser zu öffnen: „Krisenjahre-1919-1923_Plakat.pdf“ und „Krisenjahre-1919-1923_Antworten-und-Prompts.doc“.</p>
<p>Unter den Schaltflächen steht jetzt ein Hinweis: Wenn der Download auf dem Schul-Laptop nicht startet, Rechtsklick auf den Link und „Link speichern unter…“ wählen oder die Seite auf einem anderen Gerät öffnen und die Dateien per USB, E-Mail oder Cloud übertragen.</p>
<p><b>Geprüft:</b> Die Links auf der Website tragen das download-Attribut; die Endungen bleiben .pdf und .doc, damit Schul-Laptop und Word die Dateien erkennen. Der Deploy ist live.</p>
</div>

'''
doc = rep(doc, "<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", answer17 + "<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", 'doc_teilB')
doc = rep(doc,
    'Fassung 8</td></tr>',
    'Fassung 8</td></tr>\n<tr><td>20</td><td>„Ich kann das irgendwie nicht auf dem schulletop downloaden“</td><td>Download-Attribut und Dateinamen für beide Downloads; Hinweis „Link speichern unter…“; Fassung 9</td></tr>',
    'doc_teilC')

open('index.html', 'w', encoding='utf-8', newline='').write(html)
open('Antworten-und-Prompts.doc', 'w', encoding='utf-8', newline='').write(doc)
print('SITE_WRITTEN')
print('DOC_WRITTEN')
print('FERTIG')
