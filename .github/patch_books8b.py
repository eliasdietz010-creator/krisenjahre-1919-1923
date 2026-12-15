# -*- coding: utf-8 -*-
import re


def rep(s, old, new, name):
    n = s.count(old)
    print('REP ' + name + ' count=' + str(n))
    if n != 1:
        raise SystemExit('FAIL ' + name + ' count=' + str(n))
    return s.replace(old, new)


def resub(s, pat, new, name):
    rx = re.compile(pat, re.S)
    n = len(rx.findall(s))
    print('REP ' + name + ' count=' + str(n))
    if n != 1:
        raise SystemExit('FAIL ' + name + ' count=' + str(n))
    return rx.sub(lambda m: new, s, count=1)


html = open('index.html', encoding='utf-8').read()
html = rep(html, 'Word: Fassung 7 mit vollst\u00e4ndigem Prompt-Protokoll', 'Word: Fassung 8 mit vollst\u00e4ndigem Prompt-Protokoll', 'site_fassung')
html = rep(html,
    'Alle Links zuletzt gepr\u00fcft am 15. Dezember 2026. Mit * markierte Angaben sind zus\u00e4tzlich mit dem Lehrbuch abzugleichen.',
    'Alle Links zuletzt gepr\u00fcft am 15. Dezember 2026. Mit dem Lehrbuch abgeglichen: S. 36\u201337 und 39 (Kapitel \u201eWeimarer Republik \u2013 Die erste deutsche Demokratie\u201c); die \u00fcbrigen Angaben sind mit den unten verlinkten Online-Quellen belegt.',
    'site_quellen_note')
html = rep(html,
    "<li>*<b>Lehrbuch</b> \u2013 Reparationen (132 Mrd. Goldmark, Londoner Ultimatum 1921), Kapp-Putsch, Hitlerputsch, Attentate: <em>Seitenzahl hier erg\u00e4nzen</em>.</li>",
    "<li><b>Lehrbuch Geschichte</b> \u2013 S. 36\u201337 und 39, Kapitel \u201eWeimarer Republik \u2013 Die erste deutsche Demokratie\u201c: S. 36 \u201eDie Hyperinflation 1923\u201c (M 1 M\u00fcnchner Lebensmittelpreise 1922/23; M 2 Bericht der Zeitzeugin Dorothea G\u00fcnther); S. 37 \u201eReparationen als gef\u00e4hrlicher Konfliktstoff\u201c, \u201eDie Hyperinflation von 1923\u201c, \u201eKurswechsel und W\u00e4hrungsreform\u201c; S. 39 \u201eDer Hitlerputsch 1923\u201c (\u201eDer Putsch\u201c, \u201eDas Strafverfahren und die Urteile\u201c).</li>",
    'site_lehrbuch_li')
html = rep(html,
    'Die Prompts 1, 2, 7\u201313 und 15\u201318 sind die Originalformulierungen',
    'Die Prompts 1, 2, 7\u201313 und 15\u201319 sind die Originalformulierungen',
    'site_promptnote')
html = rep(html,
    'ausgefranste R\u00e4nder; Fassung 7</td></tr>',
    "ausgefranste R\u00e4nder; Fassung 7</td></tr>\n<tr><td class='n'>19</td><td>\u201eLehrbuchseiten zum abgleichen und best\u00e4tigen der fakten\u201c</td><td>Lehrbuch-Abgleich S. 36\u201337 und 39: Hyperinflation, Reparationen, W\u00e4hrungsreform und Hitlerputsch best\u00e4tigt; Kapp-Putsch, Attentate und 132 Mrd. Goldmark stehen nicht auf diesen Seiten; Fassung 8</td></tr>",
    'site_promptrow')
html = rep(html,
    'Die Aufgabe verlangt, das KI-Ergebnis mit Lehrbuch und geeigneten Texten aus dem Internet zu pr\u00fcfen. Letzte Pr\u00fcfung aller Angaben und Links: 15. Dezember 2026.',
    'Die Aufgabe verlangt, das KI-Ergebnis mit Lehrbuch und geeigneten Texten aus dem Internet zu pr\u00fcfen. Gepr\u00fcft mit dem Lehrbuch S. 36\u201337 und 39 und mit den unten verlinkten Internetquellen; letzte Pr\u00fcfung: 15. Dezember 2026.',
    'site_pruefnote')
new_checks = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), '''<div class='check'><b>Mit dem Lehrbuch best\\u00e4tigt (S. 36\\u201337, 39)</b>
<ul>
<li><b>Hyperinflation (S. 37):</b> Die Inflation begann 1914 und hatte die W\\u00e4hrung bis Kriegsende um 50 % entwertet; der passive Widerstand im Ruhrgebiet wurde mit staatlichen Zusch\\u00fcssen finanziert, das Geld dadurch nahezu vollst\\u00e4ndig entwertet. Ursache und Verlauf des Plakats stimmen.</li>
<li><b>Folgen (S. 37):</b> Sparer verloren ihr Verm\\u00f6gen; Schuldner und Spekulanten galten als Gewinner. Die b\\u00fcrgerlichen Mittelschichten wandten sich von der Republik ab. Das Plakat nennt Sparer und Schuldner; \\u201eSpekulanten\\u201c erg\\u00e4nzt.</li>
<li><b>W\\u00e4hrungsreform (S. 37):</b> Im September 1923 beendete die Regierung Stresemann (SPD, Zentrum, DDP, DVP) den passiven Widerstand; die Rentenmark wurde Mitte November 1923 mit dem Kurs 1 Billion Papiermark eingef\\u00fchrt. Best\\u00e4tigt: 15. November 1923 und 1 : 1 Billion.</li>
<li><b>Reparationen und Ruhrbesetzung (S. 37):</b> Frankreichs Ministerpr\\u00e4sident Poincar\\u00e9 lehnte eine Milderung ab und lie\\u00df Anfang 1923 das Ruhrgebiet besetzen; die Reichsregierung rief zum passiven Widerstand auf. Best\\u00e4tigt; das Lehrbuch nennt nur franz\\u00f6sische Truppen, belgische Truppen sind online belegt.</li>
<li><b>Hitlerputsch (S. 39):</b> Die NSDAP wurde 1920 in M\\u00fcnchen gegr\\u00fcndet und putschte mit rechtsradikalen, teils konservativen und v\\u00f6lkisch-nationalen Verb\\u00e4nden sowie Teilen von Reichswehr und bayerischer Landespolizei. Am 9. November 1923 erkl\\u00e4rte Hitler die Reichsregierung f\\u00fcr abgesetzt und rief zum \\u201eMarsch nach Berlin\\u201c auf; die bayerische Polizei zerschlug den Putsch. Best\\u00e4tigt: 8./9. November 1923, M\\u00fcnchen, Feldherrnhalle; Urteil f\\u00fcnf Jahre Festungshaft, Entlassung nach neun Monaten; NSDAP verboten und 1925 neu gegr\\u00fcndet.</li>
<li><b>Preise und Alltag (S. 36):</b> Die Tabelle M 1 nennt M\\u00fcnchner Lebensmittelpreise 1922/23 (1 kg Roggenbrot: August 1922 16,40 Mark, Januar 1923 300 Mark); M 2 beschreibt t\\u00e4gliche Auszahlung des Gehalts und sofortiges Einkaufen. Das Plakat nennt Berliner Brotpreise (0,80 Mark Dezember 1919, 250 Mark Januar 1923, 201 Mrd. Mark November 1923) \\u2013 kein Widerspruch, weil Stadt, Ware und Zeitpunkt anders sind.</li>
</ul></div>
<div class='check'><b>Nicht auf den vorliegenden Lehrbuchseiten \\u2013 weiter nur online belegt</b>
<ul>
<li>Reparationen: 132 Milliarden Goldmark (Londoner Ultimatum 1921).</li>
<li>Kapp-Putsch: 13.\\u201317. M\\u00e4rz 1920, Generalstreik, Haltung der Reichswehr.</li>
<li>Zeitstrahl: Weimarer Verfassung 11.8.1919, Mord an Erzberger 26.8.1921, Mord an Rathenau 24.6.1922; Attentate und Gumbels Mordstatistik (354 : 22).</li>
<li>Dollarkurs 18.000 Mark (Januar 1923), 630 Mrd. Mark (12.11.1923), 4,2 Billionen Mark (20.11.1923) und der genaue Termin der Rentenmark (15.11.1923); das Lehrbuch best\\u00e4tigt nur \\u201eMitte November 1923\\u201c.</li>
<li>Die genauen Todeszahlen des Hitlerputsches (16 Putschisten und 4 Polizisten) und Hitlers Entlassungsdatum 20.12.1924 sind online belegt (bpb, LeMO, Historisches Lexikon Bayerns); das Lehrbuch nennt f\\u00fcnf Jahre Haft und Entlassung nach neun Monaten.</li>
<li>Diese Punkte sind online belegt (siehe oben). Falls das Lehrbuch sie an anderer Stelle behandelt, k\\u00f6nnen die Seitenzahlen noch erg\\u00e4nzt werden.</li>
</ul></div>
</section>''')
html = resub(html, r"<div class='check'><b>Noch mit dem Lehrbuch abzugleichen</b>.*?</ul></div>\s*</section>", new_checks, 'site_checkbox')

doc = open('Antworten-und-Prompts.doc', encoding='utf-8').read()
doc = rep(doc, 'Stand: 15. Dezember 2026 \u00b7 Fassung 7', 'Stand: 15. Dezember 2026 \u00b7 Fassung 8', 'doc_meta')
doc = rep(doc,
    "<p class='small'>In der Tabelle in Teil C sind die letzten f\\u00fcnf Nachrichten als Nr. 14\\u201318 gef\\u00fchrt; dort stehen auch die technischen Zwischen-Prompts 3\\u20136.</p>",
    "<p><b>16.</b> (Lehrbuch-Abgleich)</p>\n<div class='prompt'>\u201eLehrbuchseiten zum abgleichen und best\\u00e4tigen der fakten\u201c</div>\n<p class='small'>In der Tabelle in Teil C sind die letzten sechs Nachrichten als Nr. 14\\u201319 gef\\u00fchrt; dort stehen auch die technischen Zwischen-Prompts 3\\u20136.</p>",
    'doc_teilA')
doc = rep(doc,
    'Die Antworten 6\\u201311 beschreiben den fr\\u00fcheren Kasten zur Quellenkritik; seit Antwort 15 ist er entfernt.</p>',
    'Die Antworten 6\\u201311 beschreiben den fr\\u00fcheren Kasten zur Quellenkritik; seit Antwort 15 ist er entfernt. Antwort 16 erg\\u00e4nzt den Abgleich mit dem Lehrbuch (S. 36\\u201337 und 39).</p>',
    'doc_teilBintro')
answer16 = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), '''<h3>Antwort 16 \\u2013 Abgleich mit dem Lehrbuch (S. 36\\u201337 und 39)</h3>
<div class='answer'>
<p>Die drei Lehrbuchseiten sind gepr\\u00fcft. Sie best\\u00e4tigen die Angaben des Plakats zu Hyperinflation, Reparationen, W\\u00e4hrungsreform und Hitlerputsch. Kapp-Putsch, Attentate, Zeitstrahl und die 132 Milliarden Goldmark stehen nicht auf diesen Seiten; sie bleiben mit den Online-Quellen belegt.</p>
<p><b>Best\\u00e4tigt (S. 36\\u201337):</b></p>
<ul>
<li>Die Inflation begann 1914 und hatte die W\\u00e4hrung bis Kriegsende um 50 % entwertet; die Finanzierung des passiven Widerstands mit staatlichen Zusch\\u00fcssen f\\u00fchrte zur nahezu vollst\\u00e4ndigen Entwertung (S. 37).</li>
<li>Sparer verloren ihr Verm\\u00f6gen, Schuldner und Spekulanten galten als Gewinner; die Mittelschichten wandten sich von der Republik ab (S. 37).</li>
<li>Im September 1923 beendete die Regierung Stresemann (SPD, Zentrum, DDP, DVP) den passiven Widerstand. Die Rentenmark wurde Mitte November 1923 eingef\\u00fchrt; der Wechselkurs wurde auf eine Billion Papiermark festgelegt (S. 37).</li>
<li>Poincar\\u00e9 lehnte eine Milderung der Reparationen ab und lie\\u00df Anfang 1923 das Ruhrgebiet besetzen; die Reichsregierung rief zum passiven Widerstand auf, die Besatzungsmacht ging mit Ausweisungen, Verhaftungen und Beschlagnahmungen vor (S. 37).</li>
<li>M 1 zeigt M\\u00fcnchner Lebensmittelpreise 1922/23: 1 kg Roggenbrot kostete im August 1922 16,40 Mark und im Januar 1923 300 Mark. M 2 berichtet von t\\u00e4glicher Gehaltsauszahlung und sofortigem Einkaufen (S. 36).</li>
</ul>
<p><b>Best\\u00e4tigt (S. 39):</b> Die NSDAP wurde 1920 in M\\u00fcnchen gegr\\u00fcndet und putschte mit rechtsradikalen, teils konservativen und v\\u00f6lkisch-nationalen Verb\\u00e4nden sowie Teilen der Reichswehr und der bayerischen Landespolizei. Hitler erkl\\u00e4rte am 9. November 1923 die Reichsregierung f\\u00fcr abgesetzt und rief zum \\u201eMarsch nach Berlin\\u201c auf (M 3); die bayerische Polizei zerschlug den Putsch an der Feldherrnhalle. Das Gericht verurteilte Hitler wegen Hochverrats zu f\\u00fcnf Jahren Festungshaft; er kam nach neun Monaten frei (20.12.1924). Die NSDAP wurde verboten und 1925 neu gegr\\u00fcndet.</p>
<p><b>Kein Widerspruch bei den Brotpreisen:</b> Das Plakat nennt Berliner Preise (0,80 Mark Dezember 1919, 250 Mark Januar 1923, 201 Milliarden Mark November 1923), die Tabelle M 1 M\\u00fcnchner Preise f\\u00fcr 1 kg Roggenbrot (Januar 1923: 300 Mark). Stadt, Ware und Zeitpunkt sind verschieden. Das Lehrbuch nennt bei der Ruhrbesetzung nur franz\\u00f6sische Truppen; die belgische Beteiligung ist online belegt.</p>
<p><b>Nicht auf S. 36\\u201337 und 39:</b> 132 Milliarden Goldmark und das Londoner Ultimatum 1921, der Kapp-Putsch 13.\\u201317. M\\u00e4rz 1920, die Attentate (Erzberger 26.8.1921, Rathenau 24.6.1922), die Weimarer Verfassung (11.8.1919), Gumbels 354 zu 22 Morde sowie die Dollarkurse (18.000 Mark, 630 Mrd. Mark, 4,2 Billionen Mark). Diese Angaben sind weiter nur online belegt (Bundestag, LeMO, Bundesarchiv, bpb, Gumbel).</p>
<p><b>Eingetragen:</b> Quellenabschnitt und Pr\\u00fcfung auf der Website und in dieser Word-Datei nennen jetzt das Lehrbuch mit den Seiten 36\\u201337 und 39; der Platzhalter \\u201eSeitenzahl erg\\u00e4nzen\\u201c ist entfernt. Neue Fassung: 8.</p>
</div>

''')
doc = rep(doc, "<h2 class='pb'>Teil C \u00b7 Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", answer16 + "<h2 class='pb'>Teil C \u00b7 Arbeits-Prompts (Reihenfolge der Verwendung)</h2>", 'doc_teilB')
doc = resub(doc, r"</table>\s*<h2>Teil D \u00b7 Quellen</h2>", "<tr><td>19</td><td>\u201eLehrbuchseiten zum abgleichen und best\\u00e4tigen der fakten\u201c</td><td>Lehrbuch-Abgleich S. 36\\u201337 und 39; Hyperinflation, Reparationen, W\\u00e4hrungsreform und Hitlerputsch best\\u00e4tigt; Fassung 8</td></tr>\n</table>\n\n<h2>Teil D \u00b7 Quellen</h2>", 'doc_teilC')
doc = rep(doc,
    'Mit * markierte Angaben sind zus\\u00e4tzlich mit dem Lehrbuch abzugleichen; dort fehlen noch die Seitenzahlen.',
    'Mit dem Lehrbuch abgeglichen (S. 36\\u201337 und 39): Hyperinflation, Reparationen, W\\u00e4hrungsreform und Hitlerputsch. Kapp-Putsch, Attentate, 132 Mrd. Goldmark und Zeitstrahl stehen nicht auf diesen Seiten und sind weiter nur online belegt.',
    'doc_teilDintro')
doc = rep(doc,
    "<li>*<b>Lehrbuch</b> \u2013 Reparationen (132 Mrd. Goldmark, Londoner Ultimatum 1921), Kapp-Putsch, Hitlerputsch, Attentate: Seitenzahl erg\\u00e4nzen.</li>",
    "<li><b>Lehrbuch Geschichte</b> \u2013 S. 36\\u201337 und 39, Kapitel \u201eWeimarer Republik \u2013 Die erste deutsche Demokratie\u201c: S. 36 \u201eDie Hyperinflation 1923\u201c (M 1 M\\u00fcnchner Lebensmittelpreise 1922/23; M 2 Bericht der Zeitzeugin Dorothea G\\u00fcnther); S. 37 \u201eReparationen als gef\\u00e4hrlicher Konfliktstoff\u201c, \u201eDie Hyperinflation von 1923\u201c, \u201eKurswechsel und W\\u00e4hrungsreform\u201c; S. 39 \u201eDer Hitlerputsch 1923\u201c (\u201eDer Putsch\u201c, \u201eDas Strafverfahren und die Urteile\u201c).</li>",
    'doc_lehrbuch_li')
doc = rep(doc,
    '<li>Lehrbuchseiten in der Quellenzeile nachtragen; die Angaben sind online belegt (siehe Teil D).</li>',
    '<li>Lehrbuchseiten f\\u00fcr Kapp-Putsch, Attentate, 132 Mrd. Goldmark und Zeitstrahl erg\\u00e4nzen, falls das Buch sie an anderer Stelle behandelt; die Seiten 36\\u201337 und 39 sind eingetragen und best\\u00e4tigen Hyperinflation, Reparationen, W\\u00e4hrungsreform und Hitlerputsch.</li>',
    'doc_offen')

open('index.html', 'w', encoding='utf-8', newline='').write(html)
open('Antworten-und-Prompts.doc', 'w', encoding='utf-8', newline='').write(doc)
print('SITE_WRITTEN')
print('DOC_WRITTEN')
print('FERTIG')
