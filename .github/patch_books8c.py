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
html = rep(html, 'Word: Fassung 7 mit vollständigem Prompt-Protokoll', 'Word: Fassung 8 mit vollständigem Prompt-Protokoll', 'site_fassung')
html = rep(html,
    'Alle Links zuletzt geprüft am 15. Dezember 2026. Mit * markierte Angaben sind zusätzlich mit dem Lehrbuch abzugleichen.',
    'Alle Links zuletzt geprüft am 15. Dezember 2026. Mit dem Lehrbuch abgeglichen: S. 36–37 und 39 (Kapitel „Weimarer Republik – Die erste deutsche Demokratie“); die übrigen Angaben sind mit den unten verlinkten Online-Quellen belegt.',
    'site_quellen_note')
html = rep(html,
    '<li>*<b>Lehrbuch</b> – Reparationen (132 Mrd. Goldmark, Londoner Ultimatum 1921), Kapp-Putsch, Hitlerputsch, Attentate: <em>Seitenzahl hier ergänzen</em>.</li>',
    '<li><b>Lehrbuch Geschichte</b> – S. 36–37 und 39, Kapitel „Weimarer Republik – Die erste deutsche Demokratie“: S. 36 „Die Hyperinflation 1923“ (M 1 Münchner Lebensmittelpreise 1922/23; M 2 Bericht der Zeitzeugin Dorothea Günther); S. 37 „Reparationen als gefährlicher Konfliktstoff“, „Die Hyperinflation von 1923“, „Kurswechsel und Währungsreform“; S. 39 „Der Hitlerputsch 1923“ („Der Putsch“, „Das Strafverfahren und die Urteile“).</li>',
    'site_lehrbuch_li')
html = rep(html,
    'Die Prompts 1, 2, 7–13 und 15–18 sind die Originalformulierungen',
    'Die Prompts 1, 2, 7–13 und 15–19 sind die Originalformulierungen',
    'site_promptnote')
html = rep(html,
    'ausgefranste Ränder; Fassung 7</td></tr>',
    'ausgefranste Ränder; Fassung 7</td></tr>\n<tr><td class=\'n\'>19</td><td>„Lehrbuchseiten zum abgleichen und bestätigen der fakten“</td><td>Lehrbuch-Abgleich S. 36–37 und 39: Hyperinflation, Reparationen, Währungsreform und Hitlerputsch bestätigt; Kapp-Putsch, Attentate und 132 Mrd. Goldmark stehen nicht auf diesen Seiten; Fassung 8</td></tr>',
    'site_promptrow')
html = rep(html,
    'Die Aufgabe verlangt, das KI-Ergebnis mit Lehrbuch und geeigneten Texten aus dem Internet zu prüfen. Letzte Prüfung aller Angaben und Links: 15. Dezember 2026.',
    'Die Aufgabe verlangt, das KI-Ergebnis mit Lehrbuch und geeigneten Texten aus dem Internet zu prüfen. Geprüft mit dem Lehrbuch S. 36–37 und 39 und mit den unten verlinkten Internetquellen; letzte Prüfung: 15. Dezember 2026.',
    'site_pruefnote')
new_checks = '''<div class='check'><b>Mit dem Lehrbuch bestätigt (S. 36–37, 39)</b>
<ul>
<li><b>Hyperinflation (S. 37):</b> Die Inflation begann 1914 und hatte die Währung bis Kriegsende um 50 % entwertet; der passive Widerstand im Ruhrgebiet wurde mit staatlichen Zuschüssen finanziert, das Geld dadurch nahezu vollständig entwertet. Ursache und Verlauf des Plakats stimmen.</li>
<li><b>Folgen (S. 37):</b> Sparer verloren ihr Vermögen; Schuldner und Spekulanten galten als Gewinner. Die bürgerlichen Mittelschichten wandten sich von der Republik ab. Das Plakat nennt Sparer und Schuldner; „Spekulanten“ ergänzt.</li>
<li><b>Währungsreform (S. 37):</b> Im September 1923 beendete die Regierung Stresemann (SPD, Zentrum, DDP, DVP) den passiven Widerstand; die Rentenmark wurde Mitte November 1923 mit dem Kurs 1 Billion Papiermark eingeführt. Bestätigt: 15. November 1923 und 1 : 1 Billion.</li>
<li><b>Reparationen und Ruhrbesetzung (S. 37):</b> Frankreichs Ministerpräsident Poincaré lehnte eine Milderung ab und ließ Anfang 1923 das Ruhrgebiet besetzen; die Reichsregierung rief zum passiven Widerstand auf. Bestätigt; das Lehrbuch nennt nur französische Truppen, belgische Truppen sind online belegt.</li>
<li><b>Hitlerputsch (S. 39):</b> Die NSDAP wurde 1920 in München gegründet und putschte mit rechtsradikalen, teils konservativen und völkisch-nationalen Verbänden sowie Teilen von Reichswehr und bayerischer Landespolizei. Am 9. November 1923 erklärte Hitler die Reichsregierung für abgesetzt und rief zum „Marsch nach Berlin“ auf; die bayerische Polizei zerschlug den Putsch. Bestätigt: 8./9. November 1923, München, Feldherrnhalle; Urteil fünf Jahre Festungshaft, Entlassung nach neun Monaten; NSDAP verboten und 1925 neu gegründet.</li>
<li><b>Preise und Alltag (S. 36):</b> Die Tabelle M 1 nennt Münchner Lebensmittelpreise 1922/23 (1 kg Roggenbrot: August 1922 16,40 Mark, Januar 1923 300 Mark); M 2 beschreibt tägliche Auszahlung des Gehalts und sofortiges Einkaufen. Das Plakat nennt Berliner Brotpreise (0,80 Mark Dezember 1919, 250 Mark Januar 1923, 201 Mrd. Mark November 1923) – kein Widerspruch, weil Stadt, Ware und Zeitpunkt anders sind.</li>
</ul></div>
<div class='check'><b>Nicht auf den vorliegenden Lehrbuchseiten – weiter nur online belegt</b>
<ul>
<li>Reparationen: 132 Milliarden Goldmark (Londoner Ultimatum 1921).</li>
<li>Kapp-Putsch: 13.–17. März 1920, Generalstreik, Haltung der Reichswehr.</li>
<li>Zeitstrahl: Weimarer Verfassung 11.8.1919, Mord an Erzberger 26.8.1921, Mord an Rathenau 24.6.1922; Attentate und Gumbels Mordstatistik (354 : 22).</li>
<li>Dollarkurs 18.000 Mark (Januar 1923), 630 Mrd. Mark (12.11.1923), 4,2 Billionen Mark (20.11.1923) und der genaue Termin der Rentenmark (15.11.1923); das Lehrbuch bestätigt nur „Mitte November 1923“.</li>
<li>Die genauen Todeszahlen des Hitlerputsches (16 Putschisten und 4 Polizisten) und Hitlers Entlassungsdatum 20.12.1924 sind online belegt (bpb, LeMO, Historisches Lexikon Bayerns); das Lehrbuch nennt fünf Jahre Haft und Entlassung nach neun Monaten.</li>
<li>Diese Punkte sind online belegt (siehe oben). Falls das Lehrbuch sie an anderer Stelle behandelt, können die Seitenzahlen noch ergänzt werden.</li>
</ul></div>
</section>'''
html = resub(html, r"<div class='check'><b>Noch mit dem Lehrbuch abzugleichen</b>.*?</ul></div>\s*</section>", new_checks, 'site_checkbox')

doc = open('Antworten-und-Prompts.doc', encoding='utf-8').read()
doc = rep(doc, 'Stand: 15. Dezember 2026 · Fassung 7', 'Stand: 15. Dezember 2026 · Fassung 8', 'doc_meta')
doc = rep(doc,
    "<p class='small'>In der Tabelle in Teil C sind die letzten fünf Nachrichten als Nr. 14–18 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>",
    "<p><b>16.</b> (Lehrbuch-Abgleich)</p>\n<div class='prompt'>„Lehrbuchseiten zum abgleichen und bestätigen der fakten“</div>\n<p class='small'>In der Tabelle in Teil C sind die letzten sechs Nachrichten als Nr. 14–19 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>",
    'doc_teilA')
doc = rep(doc,
    'Die Antworten 6–11 beschreiben den früheren Kasten zur Quellenkritik; seit Antwort 15 ist er entfernt.</p>',
    'Die Antworten 6–11 beschreiben den früheren Kasten zur Quellenkritik; seit Antwort 15 ist er entfernt. Antwort 16 ergänzt den Abgleich mit dem Lehrbuch (S. 36–37 und 39).</p>',
    'doc_teilBintro')
answer16 = '''<h3>Antwort 16 – Abgleich mit dem Lehrbuch (S. 36–37 und 39)</h3>
<div class='answer'>
<p>Die drei Lehrbuchseiten sind geprüft. Sie bestätigen die Angaben des Plakats zu Hyperinflation, Reparationen, Währungsreform und Hitlerputsch. Kapp-Putsch, Attentate, Zeitstrahl und die 132 Milliarden Goldmark stehen nicht auf diesen Seiten; sie bleiben mit den Online-Quellen belegt.</p>
<p><b>Bestätigt (S. 36–37):</b></p>
<ul>
<li>Die Inflation begann 1914 und hatte die Währung bis Kriegsende um 50 % entwertet; die Finanzierung des passiven Widerstands mit staatlichen Zuschüssen führte zur nahezu vollständigen Entwertung (S. 37).</li>
<li>Sparer verloren ihr Vermögen, Schuldner und Spekulanten galten als Gewinner; die Mittelschichten wandten sich von der Republik ab (S. 37).</li>
<li>Im September 1923 beendete die Regierung Stresemann (SPD, Zentrum, DDP, DVP) den passiven Widerstand. Die Rentenmark wurde Mitte November 1923 eingeführt; der Wechselkurs wurde auf eine Billion Papiermark festgelegt (S. 37).</li>
<li>Poincaré lehnte eine Milderung der Reparationen ab und ließ Anfang 1923 das Ruhrgebiet besetzen; die Reichsregierung rief zum passiven Widerstand auf, die Besatzungsmacht ging mit Ausweisungen, Verhaftungen und Beschlagnahmungen vor (S. 37).</li>
<li>M 1 zeigt Münchner Lebensmittelpreise 1922/23: 1 kg Roggenbrot kostete im August 1922 16,40 Mark und im Januar 1923 300 Mark. M 2 berichtet von täglicher Gehaltsauszahlung und sofortigem Einkaufen (S. 36).</li>
</ul>
<p><b>Bestätigt (S. 39):</b> Die NSDAP wurde 1920 in München gegründet und putschte mit rechtsradikalen, teils konservativen und völkisch-nationalen Verbänden sowie Teilen der Reichswehr und der bayerischen Landespolizei. Hitler erklärte am 9. November 1923 die Reichsregierung für abgesetzt und rief zum „Marsch nach Berlin“ auf (M 3); die bayerische Polizei zerschlug den Putsch an der Feldherrnhalle. Das Gericht verurteilte Hitler wegen Hochverrats zu fünf Jahren Festungshaft; er kam nach neun Monaten frei (20.12.1924). Die NSDAP wurde verboten und 1925 neu gegründet.</p>
<p><b>Kein Widerspruch bei den Brotpreisen:</b> Das Plakat nennt Berliner Preise (0,80 Mark Dezember 1919, 250 Mark Januar 1923, 201 Milliarden Mark November 1923), die Tabelle M 1 Münchner Preise für 1 kg Roggenbrot (Januar 1923: 300 Mark). Stadt, Ware und Zeitpunkt sind verschieden. Das Lehrbuch nennt bei der Ruhrbesetzung nur französische Truppen; die belgische Beteiligung ist online belegt.</p>
<p><b>Nicht auf S. 36–37 und 39:</b> 132 Milliarden Goldmark und das Londoner Ultimatum 1921, der Kapp-Putsch 13.–17. März 1920, die Attentate (Erzberger 26.8.1921, Rathenau 24.6.1922), die Weimarer Verfassung (11.8.1919), Gumbels 354 zu 22 Morde sowie die Dollarkurse (18.000 Mark, 630 Mrd. Mark, 4,2 Billionen Mark). Diese Angaben sind weiter nur online belegt (Bundestag, LeMO, Bundesarchiv, bpb, Gumbel).</p>
<p><b>Eingetragen:</b> Quellenabschnitt und Prüfung auf der Website und in dieser Word-Datei nennen jetzt das Lehrbuch mit den Seiten 36–37 und 39; der Platzhalter „Seitenzahl ergänzen“ ist entfernt. Neue Fassung: 8.</p>
</div>

'''
doc = rep(doc, "<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", answer16 + "<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", 'doc_teilB')
doc = resub(doc, r"</table>\s*<h2>Teil D · Quellen</h2>", "<tr><td>19</td><td>„Lehrbuchseiten zum abgleichen und bestätigen der fakten“</td><td>Lehrbuch-Abgleich S. 36–37 und 39; Hyperinflation, Reparationen, Währungsreform und Hitlerputsch bestätigt; Fassung 8</td></tr>\n</table>\n\n<h2>Teil D · Quellen</h2>", 'doc_teilC')
doc = rep(doc,
    'Mit * markierte Angaben sind zusätzlich mit dem Lehrbuch abzugleichen; dort fehlen noch die Seitenzahlen.',
    'Mit dem Lehrbuch abgeglichen (S. 36–37 und 39): Hyperinflation, Reparationen, Währungsreform und Hitlerputsch. Kapp-Putsch, Attentate, 132 Mrd. Goldmark und Zeitstrahl stehen nicht auf diesen Seiten und sind weiter nur online belegt.',
    'doc_teilDintro')
doc = rep(doc,
    '<li>*<b>Lehrbuch</b> – Reparationen (132 Mrd. Goldmark, Londoner Ultimatum 1921), Kapp-Putsch, Hitlerputsch, Attentate: Seitenzahl ergänzen.</li>',
    '<li><b>Lehrbuch Geschichte</b> – S. 36–37 und 39, Kapitel „Weimarer Republik – Die erste deutsche Demokratie“: S. 36 „Die Hyperinflation 1923“ (M 1 Münchner Lebensmittelpreise 1922/23; M 2 Bericht der Zeitzeugin Dorothea Günther); S. 37 „Reparationen als gefährlicher Konfliktstoff“, „Die Hyperinflation von 1923“, „Kurswechsel und Währungsreform“; S. 39 „Der Hitlerputsch 1923“ („Der Putsch“, „Das Strafverfahren und die Urteile“).</li>',
    'doc_lehrbuch_li')
doc = rep(doc,
    '<li>Lehrbuchseiten in der Quellenzeile nachtragen; die Angaben sind online belegt (siehe Teil D).</li>',
    '<li>Lehrbuchseiten für Kapp-Putsch, Attentate, 132 Mrd. Goldmark und Zeitstrahl ergänzen, falls das Buch sie an anderer Stelle behandelt; die Seiten 36–37 und 39 sind eingetragen und bestätigen Hyperinflation, Reparationen, Währungsreform und Hitlerputsch.</li>',
    'doc_offen')

open('index.html', 'w', encoding='utf-8', newline='').write(html)
open('Antworten-und-Prompts.doc', 'w', encoding='utf-8', newline='').write(doc)
print('SITE_WRITTEN')
print('DOC_WRITTEN')
print('FERTIG')
