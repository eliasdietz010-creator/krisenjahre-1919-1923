from pathlib import Path
log = []
def rep(name, old, new):
    global s
    n = s.count(old)
    log.append('REP ' + name + ' count=' + str(n))
    if n == 1:
        s = s.replace(old, new)
def insert_before(name, marker, text):
    global s
    n = s.count(marker)
    log.append('INSERT ' + name + ' count=' + str(n))
    if n == 1:
        s = s.replace(marker, text + marker)

# Website
p = Path('index.html')
s = p.read_text(encoding='utf-8')
rep('site_downloads', r'''als gerissene Zeitungsausschnitte, dazu Bildunterschriften, ein Hinweis zur Quellenkritik und die Legende der Bildzeichen.''', r'''als gealterte, abgenutzte Zeitungsausschnitte (Gilb, Stockflecken, Knicke, ausgefranste Ränder), dazu Bildunterschriften und die Legende der Bildzeichen.''')
rep('site_dlmeta', r'''<p class='dlmeta'>PDF: 2 Seiten (Plakat + Bildteil) · Word: Fassung 6 mit vollständigem Prompt-Protokoll · Stand: 15. Dezember 2026</p>''', r'''<p class='dlmeta'>PDF: 2 Seiten (Plakat + Bildteil) · Word: Fassung 7 mit vollständigem Prompt-Protokoll · Stand: 15. Dezember 2026</p>''')
rep('site_promptnote', r'''Die Prompts 1, 2, 7–13 und 15–17 sind die Originalformulierungen der Schülerin bzw. des Schülers.''', r'''Die Prompts 1, 2, 7–13 und 15–18 sind die Originalformulierungen der Schülerin bzw. des Schülers.''')
rep('site_promptrow', r'''</tbody></table>''', r'''<tr><td class='n'>18</td><td>„Mach Hinweis zur Quellenkritik raus wen es nicht direkt in der Aufgabe steht mach ausserdem mach das Blatt (das abgerisse mit den bildern ) abgenutzter und alter“</td><td>Kasten „Hinweis zur Quellenkritik“ von Seite 2 entfernt (nicht Teil der Aufgabenstellung); Zeitungsausschnitte gealtert: Gilb, Stockflecken, Knicke, ausgefranste Ränder; Fassung 7</td></tr>
</tbody></table>''')
rep('site_pruefung', r'''„LOG-SKALA“).</li>''', r'''„LOG-SKALA“).</li>
<li>Der Kasten „Hinweis zur Quellenkritik“ ist von Seite 2 entfernt, weil die Aufgabenstellung ihn nicht verlangt; die Legende der Bildzeichen bleibt, und die Bildnachweise stehen weiter auf Seite 2.</li>''')
p.write_text(s, encoding='utf-8')

# Word
p = Path('Antworten-und-Prompts.doc')
s = p.read_text(encoding='utf-8')
rep('doc_meta', r'''<p class='meta'>Geschichte · Schulprojekt · Stand: 15. Dezember 2026 · Fassung 6</p>''', r'''<p class='meta'>Geschichte · Schulprojekt · Stand: 15. Dezember 2026 · Fassung 7</p>''')
rep('doc_teilA', r'''<p class='small'>In der Tabelle in Teil C sind die letzten vier Nachrichten als Nr. 14–17 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>''', r'''<p><b>15.</b> (Quellenkritik-Kasten und gealterte Ausschnitte)</p>
<div class='prompt'>„Mach Hinweis zur Quellenkritik raus wen es nicht direkt in der Aufgabe steht mach ausserdem mach das Blatt (das abgerisse mit den bildern ) abgenutzter und alter“</div>
<p class='small'>In der Tabelle in Teil C sind die letzten fünf Nachrichten als Nr. 14–18 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>''')
rep('doc_teilBintro', r'''Antwort 13 beschreibt das Zahlenband mit logarithmischem Dollarkurs; Antwort 14 ersetzt ihn durch die lineare Achse von 0 bis 4,2 Billionen Mark.</p>''', r'''Antwort 13 beschreibt das Zahlenband mit logarithmischem Dollarkurs; Antwort 14 ersetzt ihn durch die lineare Achse von 0 bis 4,2 Billionen Mark. Die Antworten 6–11 beschreiben den früheren Kasten zur Quellenkritik; seit Antwort 15 ist er entfernt.</p>''')
ANTWORT15 = r'''<h3>Antwort 15 – Quellenkritik-Kasten entfernt, Ausschnitte gealtert</h3>
<div class='answer'>
<p>Der Kasten „Hinweis zur Quellenkritik“ auf Seite 2 ist entfernt. Die Aufgabenstellung verlangt ihn nicht; sie fordert die Krisen mit Ursachen, Verlauf und Folgen, das vollständige Prompt-Protokoll und die Prüfung mit Lehrbuch und Internetquellen. Die Legende der Bildzeichen bleibt: <b>ARCHIV</b>, <b>KI-BILD</b> und <b>BILDTEXT 1933</b>.</p>
<p><b>Gealterte Zeitungsausschnitte:</b></p>
<ul>
<li>Papier in Gilbton statt Weiß, mit warmen Wasserflecken, einem Fleckenring und Stockflecken (Foxing).</li>
<li>Unruhigere, ausgefranste Reißkanten mit dunklerer Randlinie und kleinen Ausrissen.</li>
<li>Zwei Knick- und Falzlinien, Staubspuren und ein leichter Gilb-Schleier über den Fotos; die Bildunterschriften bleiben lesbar.</li>
</ul>
<p><b>Geprüft:</b> Der Build auf Render ist durchgelaufen: <i>FONTS_OK=4/4</i>, <i>IMAGES_OK=6/6</i>, <i>PDF_PAGES=2</i>, <i>PAGE1_CHECK_FIT=OK</i>, <i>PAGE2_CHECK_LEGEND_FOOTER=OK</i>, <i>PAGE2_CHECK_RIGHT_MARGIN=OK</i>; die Legende sitzt bei 693 pt, die Fußzeile bei 790 pt (87 pt Luft). Der Deploy ist live. Eine Sichtprüfung am Bildschirm war nicht möglich, weil der Computer in diesem Durchgang nicht erreichbar war.</p>
</div>

'''
insert_before('doc_teilB', r'''<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>''', ANTWORT15)
rep('doc_teilC', r'''</table>''', r'''<tr><td>18</td><td>„Mach Hinweis zur Quellenkritik raus wen es nicht direkt in der Aufgabe steht mach ausserdem mach das Blatt (das abgerisse mit den bildern ) abgenutzter und alter“</td><td>Kasten „Hinweis zur Quellenkritik“ entfernt; Zeitungsausschnitte gealtert (Gilb, Stockflecken, Knicke, ausgefranste Ränder); Fassung 7</td></tr>
</table>''')
rep('doc_bildnachweis', r'''als gerissene Zeitungsausschnitte; jeder Ausschnitt trägt den Stempel''', r'''als gealterte, gerissene Zeitungsausschnitte; jeder Ausschnitt trägt den Stempel''')
p.write_text(s, encoding='utf-8')
for line in log:
    print(line)
print('FERTIG')
