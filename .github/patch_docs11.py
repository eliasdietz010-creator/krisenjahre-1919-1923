# -*- coding: utf-8 -*-
def rep(s, old, new, tag):
    n = s.count(old)
    print('REP ' + tag + ' count=' + str(n))
    if n != 1:
        raise SystemExit('FAIL ' + tag)
    return s.replace(old, new, 1)

site = open('index.html', encoding='utf-8').read()
site = rep(site, 'Word: Fassung 10 mit vollständigem Prompt-Protokoll', 'Word: Fassung 11 mit vollständigem Prompt-Protokoll', 'site_fassung')
site = rep(site, 'Die Prompts 1, 2, 7–13 und 15–21 sind die Originalformulierungen', 'Die Prompts 1, 2, 7–13 und 15–22 sind die Originalformulierungen', 'site_promptnote')
old_end = """</tbody></table>
</section>

<section class='block' id='pruefung'>"""
new_end = """<tr><td class='n'>22</td><td>„Der text geht bei manchen über das bild“</td><td>Textspalte auf den Karten 02 und 04 (Foto rechts) auf die Breite neben dem Foto begrenzt; kein Text mehr über dem Bild; Fassung 11</td></tr>
</tbody></table>
</section>

<section class='block' id='pruefung'>"""
site = rep(site, old_end, new_end, 'site_promptrow')

open('index.html', 'w', encoding='utf-8', newline='').write(site)
print('SITE_WRITTEN')

doc = open('Antworten-und-Prompts.doc', encoding='utf-8').read()
doc = rep(doc, 'Geschichte · Schulprojekt · Stand: 15. Dezember 2026 · Fassung 10', 'Geschichte · Schulprojekt · Stand: 15. Dezember 2026 · Fassung 11', 'doc_meta')
old_a = """<p><b>18.</b> (Ein-Blatt-Poster)</p>
<div class='prompt'>„Mach bitte aus den 2 Blättern ein richtiges plakat keine tabelle und 1 blatt“</div>
"""
new_a = old_a + """<p><b>19.</b> (Textüberlauf auf Karten)</p>
<div class='prompt'>„Der text geht bei manchen über das bild“</div>
"""
doc = rep(doc, old_a, new_a, 'doc_teilA')
doc = rep(doc, 'In der Tabelle in Teil C sind die letzten acht Nachrichten als Nr. 14–21 geführt;', 'In der Tabelle in Teil C sind die letzten neun Nachrichten als Nr. 14–22 geführt;', 'doc_teilA_note')
doc = rep(doc, 'Antwort 18 beschreibt das Ein-Blatt-Poster mit Karten statt Tabelle.', 'Antwort 18 beschreibt das Ein-Blatt-Poster mit Karten statt Tabelle. Antwort 19 behebt den Textüberlauf auf den Karten mit Foto rechts (Fassung 11).', 'doc_teilBintro')
old_c = """

<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>"""
new_c = """

<h3>Antwort 19 – Textspalte neben dem Foto (Fassung 11)</h3>
<div class='answer'>
<p>Die Ursache war ein Rechenfehler im Layout: Bei den Karten mit Foto auf der rechten Seite (02 Politische Morde und 04 Hyperinflation) bekam die Textspalte die volle Kartenbreite. Deshalb lief die Schrift unter das Foto.</p>
<p>Jetzt ist die Textbreite auf allen fünf Karten gleich berechnet: Kartenbreite minus beide Ränder, minus Fotobreite und 10 pt Abstand. Der Text endet damit immer 10 pt vor dem Foto, auch wenn das Foto rechts steht.</p>
<p><b>Geprüft:</b> Build auf Render: <i>PDF_PAGES=1</i>, <i>POSTER_CHECK_FIT=OK</i>, <i>POSTER_CHECK_CARDS=OK</i>; alle fünf Karten melden <i>TEXT_GAP=10</i> und <i>TEXT_BOTTOM_OK=OK</i>. Die Karten 02 und 04 sind jetzt genauso hoch gefüllt wie die anderen (Textunterkante 311 bzw. 481 pt, Kartenunterkante 320 bzw. 498 pt). Zahlenband, Legende und Fußzeile bleiben an derselben Stelle. Eine Sichtprüfung am Bildschirm war nicht möglich, weil der Computer in diesem Durchgang nicht erreichbar war.</p>
</div>

<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>"""
doc = rep(doc, old_c, new_c, 'doc_antwort19')
old_t = """<tr><td>21</td><td>„Mach bitte aus den 2 Blättern ein richtiges plakat keine tabelle und 1 blatt“</td><td>Ein-Blatt-Poster mit fünf freien Krisen-Karten und Fotos statt Matrix-Tabelle; zweite Seite entfernt; Fassung 10</td></tr>
</table>"""
new_t = """<tr><td>21</td><td>„Mach bitte aus den 2 Blättern ein richtiges plakat keine tabelle und 1 blatt“</td><td>Ein-Blatt-Poster mit fünf freien Krisen-Karten und Fotos statt Matrix-Tabelle; zweite Seite entfernt; Fassung 10</td></tr>
<tr><td>22</td><td>„Der text geht bei manchen über das bild“</td><td>Textspalte auf Karten 02 und 04 (Foto rechts) begrenzt; Text endet 10 pt vor dem Foto; Fassung 11</td></tr>
</table>"""
doc = rep(doc, old_t, new_t, 'doc_teilC')

open('Antworten-und-Prompts.doc', 'w', encoding='utf-8', newline='').write(doc)
print('DOC_WRITTEN')
print('FERTIG')
