from pathlib import Path
p = Path('index.html')
s = p.read_text(encoding='utf-8')
log = []
def section(marker, new):
    global s
    n = s.count(marker)
    log.append('SECTION count=' + str(n) + ' ' + marker)
    if n != 1:
        return
    i = s.find(marker)
    j = s.find('</section>', i)
    if j == -1:
        log.append('KEIN ENDE ' + marker)
        return
    s = s[:i] + new + s[j + len('</section>'):]
def rep(name, old, new):
    global s
    n = s.count(old)
    log.append('REP ' + name + ' count=' + str(n))
    if n == 1:
        s = s.replace(old, new)
NEW_DOWNLOADS = r'''<section class='block' id='downloads'>
<h2 class='sec'>Downloads</h2>
<p class='note'>Das Plakat-PDF hat <b>zwei Seiten</b>: Seite 1 ist das A4-Plakat mit Zeitstrahl, Krisenmatrix, je einem Foto pro Krise, Pfeil-Ketten zwischen den Krisen und einem Zahlenband mit drei Schaubildern – Brotpreis-Balken (logarithmisch), Dollarkurs-Kurve (linear von 0 bis 4,2 Billionen Mark) und Mordstatistik als Punktraster (354 : 22). Seite 2 ist der Bildteil mit vier Archivfotos aus dem Bundesarchiv und einer KI-Illustration als gerissene Zeitungsausschnitte, dazu Bildunterschriften, ein Hinweis zur Quellenkritik und die Legende der Bildzeichen. Die Word-Datei enthält alle Prompts, Antworten und Quellen.</p>
<div class='dl'>
<a class='btn' href='/plakat.pdf'>Plakat als PDF herunterladen (2 Seiten, A4)</a>
<a class='btn alt' href='/Antworten-und-Prompts.doc'>Word-Datei mit Prompts und Antworten</a>
</div>
<p class='dlmeta'>PDF: 2 Seiten (Plakat + Bildteil) · Word: Fassung 6 mit vollständigem Prompt-Protokoll · Stand: 15. Dezember 2026</p>
</section>'''
NEW_QUELLEN = r'''<section class='block' id='quellen'>
<h2 class='sec'>Quellen</h2>
<p class='note'>Alle Links zuletzt geprüft am 15. Dezember 2026. Mit * markierte Angaben sind zusätzlich mit dem Lehrbuch abzugleichen.</p>
<ul class='src'>
<li><b>Deutscher Bundestag</b> – „Hyperinflation in Deutschland 1923“, 10.10.2023: Brotpreise vom Dezember 1919 bis November 1923 (0,80 Mark im Dezember 1919; 250 Mark im Januar 1923; 201 Milliarden Mark im November 1923); Rentenmark ab 15.11.1923, 1 Billion Papiermark = 1 Rentenmark, 1 Dollar = 4,20 Rentenmark.<br><a href='https://www.bundestag.de/parlament/geschichte/100-jahre-weimar/hyperinflation-970722' rel='noopener'>bundestag.de/parlament/geschichte/100-jahre-weimar/hyperinflation-970722</a></li>
<li><b>Deutsches Historisches Museum, LeMO</b> – „Inflation 1923“: Dollar-Kurs 4,2 Billionen Papiermark = 4,20 Rentenmark; Grundkapital der Rentenbank; Währungsreform am 15. November 1923.<br><a href='https://www.dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/inflation' rel='noopener'>dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/inflation</a></li>
<li><b>DHM, LeMO</b> – Jahreschronik 1923: Ausgabe der Rentenmark ab 15.11.1923, Festsetzung des Dollar-Kurses am 20.11.1923, Dollar am 18.1.1923 bei 23.000 Mark.<br><a href='https://www.dhm.de/lemo/jahreschronik/1923' rel='noopener'>dhm.de/lemo/jahreschronik/1923</a></li>
<li><b>Bundesarchiv, Akten der Reichskanzlei</b> – Kabinettssitzung vom 3.12.1923: Dollar am 12.11.1923 = 630 Mrd. Mark, am 20.11.1923 = 4200 Mrd. = 4,2 Bill. Papiermark = 1 Dollar; 1 Bill. Papiermark = 1 Rentenmark.<br><a href='https://aktenreichskanzlei.bundesarchiv.de/resources/pdf/ma1-D4.pdf' rel='noopener'>aktenreichskanzlei.bundesarchiv.de (PDF)</a></li>
<li><b>Hessische Lehrkräfteakademie</b> – „15. November 1923: 100. Jahrestag der Einführung der Rentenmark“: Umtausch 1 : 1 Billion.<br><a href='https://hlz.hessen.de/themen/detailansicht/15-november-1923-100-jahrestag-der-einfuehrung-der-rentenmark' rel='noopener'>hlz.hessen.de</a></li>
<li><b>Historisches Lexikon Bayerns</b> – „Währungsreform 1923/24“: Ende der Inflation am 15. November 1923.<br><a href='https://www.historisches-lexikon-bayerns.de/Lexikon/Artikel_44822' rel='noopener'>historisches-lexikon-bayerns.de/Lexikon/Artikel_44822</a></li>
<li><b>Historisches Lexikon Bayerns</b> – „Inflation, 1914–1923“: 1 US-Dollar am 20.11.1923 = 4,2 Billionen Mark; 1 kg Roggenbrot in Berlin am 3.1.1923 = 163 Mark, am 19.11.1923 = 233 Mrd. Mark.<br><a href='https://www.historisches-lexikon-bayerns.de/Lexikon/Artikel_44730' rel='noopener'>historisches-lexikon-bayerns.de/Lexikon/Artikel_44730</a></li>
<li><b>LWL EDU_Westfalen</b> – „Teuerungszahlen“: Dollarkurs im Januar 1923 1 : 18.000, im November 1923 1 : 4,2 Billionen.<br><a href='https://eduwestfalen.lwl.org/lernressource/teuerungszahlen' rel='noopener'>eduwestfalen.lwl.org/lernressource/teuerungszahlen</a></li>
<li><b>E. J. Gumbel</b> – „Vier Jahre politischer Mord“ (1922): 354 politische Morde von rechts, 22 von links (1919–1922), 326 der rechten Morde ungesühnt.<br><a href='https://www.gutenberg.org/files/39667/39667-h/39667-h.htm' rel='noopener'>gutenberg.org/files/39667/39667-h/39667-h.htm</a></li>
<li><b>HDWR</b> – „Trauma 23. Deutschlands Hyperinflation vor 100 Jahren“ (Dokumentation, PDF): Rentenmark 15.11.1923, 1 Rentenmark = 1 Billion Papiermark = 4,20 Dollar.<br><a href='https://www.hdwr.de/wp-content/uploads/20240212_HDWR_Hyperinflation_Dokumentation_DE.pdf' rel='noopener'>hdwr.de (PDF)</a></li>
<li><b>Bundesarchiv</b> – „Kapp-Lüttwitz-Putsch“: Kapp ruft sich am 13.3.1920 zum Reichskanzler aus, Lüttwitz wird Reichswehrminister; der Generalstreik bricht den Putsch, Flucht am 17.3.1920.<br><a href='https://weimar.bundesarchiv.de/WEIMAR/DE/Content/Dokumente-zur-Zeitgeschichte/1920-03-13_kapp-putsch.html' rel='noopener'>weimar.bundesarchiv.de (Kapp-Putsch)</a></li>
<li><b>DHM, LeMO</b> – „Lüttwitz-Kapp-Putsch 1920“: Auflösung der Marinebrigade Ehrhardt, Besetzung des Berliner Regierungsviertels am 13.3.1920.<br><a href='https://www.dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/luettwitz-kapp-putsch-1920' rel='noopener'>dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/luettwitz-kapp-putsch-1920</a></li>
<li><b>DHM, LeMO</b> – „Reparationen“: 132 Milliarden Mark, Londoner Ultimatum 1921.<br><a href='https://www.dhm.de/lemo/kapitel/weimarer-republik/aussenpolitik/reparationen' rel='noopener'>dhm.de/lemo/kapitel/weimarer-republik/aussenpolitik/reparationen</a></li>
<li><b>DHM, LeMO</b> – „Hitler-Putsch 1923“: 16 Demonstranten und 4 Polizisten getötet, NSDAP reichsweit verboten, fünf Jahre Festungshaft.<br><a href='https://www.dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/hitler' rel='noopener'>dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/hitler</a></li>
<li><b>Bundeszentrale für politische Bildung</b> – „26. Februar 1924: Prozess wegen Hochverrats gegen Hitler“: 4 Polizisten und 16 Putschisten getötet; mildes Urteil, Entlassung im Dezember 1924.<br><a href='https://www.bpb.de/kurz-knapp/hintergrund-aktuell/545843/26-februar-1924-prozess-wegen-hochverrats-gegen-hitler' rel='noopener'>bpb.de (Prozess gegen Hitler)</a></li>
<li><b>Bundeszentrale für politische Bildung</b> – „Kampf um die Republik 1919–1923“: Reparationen, passiver Widerstand, Rentenmark (1 Billion Papiermark = 1 Rentenmark, 4,2 Rentenmark = 1 Dollar), Kapp-Putsch.<br><a href='https://www.bpb.de/themen/erster-weltkrieg-weimar/weimarer-republik/275837/kampf-um-die-republik-1919-1923' rel='noopener'>bpb.de (Kampf um die Republik)</a></li>
<li><b>Historisches Lexikon Bayerns</b> – „Hitlerputsch (8./9. November 1923)“: 20 Tote am Odeonsplatz, Hitlers Entlassung am 20.12.1924.<br><a href='https://www.historisches-lexikon-bayerns.de/Lexikon/Hitlerputsch_(8./9._November_1923)' rel='noopener'>historisches-lexikon-bayerns.de (Hitlerputsch)</a></li>
<li><b>Bundesarchiv</b> – „Politische Morde in der Weimarer Republik“: Mord an Erzberger am 26.8.1921, Mord an Rathenau am 24.6.1922; „Unterzeichnung der Weimarer Verfassung“: 11.8.1919.<br><a href='https://weimar.bundesarchiv.de/WEIMAR/DE/Content/Virtuelle-Ausstellungen/Nach-dem-grossen-Krieg/2022-08-18_politische-morde.html' rel='noopener'>weimar.bundesarchiv.de (Politische Morde)</a></li>
<li><b>Deutsche Bundesbank / Statistisches Reichsamt</b> – im Zahlenband des Plakats als Kursquelle genannt (Zeitachse schematisch); die einzelnen Kurswerte sind oben über Bundesarchiv, LeMO und LWL belegt.</li>
<li><b>Bundesarchiv / Wikimedia Commons</b> – Bildnachweis der PDF-Fotos: Bild 146-1972-033-17 (Otto Haeckel, Kapp-Putsch), Bild 183-L40010 (Walther Rathenau), Bild 183-R09876 (Ruhrbesetzung), Bild 102-00104 (Georg Pahl, Inflation), Bild 119-1426 (Odeonsplatz) – alle CC BY-SA 3.0 DE; dazu eine KI-Illustration (Freebuff, 8. Dezember 2026). Seite 1 zeigt alle fünf Archivfotos, Seite 2 vier davon und die KI-Illustration; jeder Ausschnitt ist mit „ARCHIV“ oder „KI-BILD“ gestempelt.<br><a href='https://commons.wikimedia.org/wiki/Category:Bundesarchiv' rel='noopener'>commons.wikimedia.org (Bundesarchiv-Bestand)</a></li>
<li>*<b>Lehrbuch</b> – Reparationen (132 Mrd. Goldmark, Londoner Ultimatum 1921), Kapp-Putsch, Hitlerputsch, Attentate: <em>Seitenzahl hier ergänzen</em>.</li>
</ul>
</section>'''
NEW_PRUEFUNG = r'''<section class='block' id='pruefung'>
<h2 class='sec'>Prüfung der Angaben</h2>
<p class='note'>Die Aufgabe verlangt, das KI-Ergebnis mit Lehrbuch und geeigneten Texten aus dem Internet zu prüfen. Letzte Prüfung aller Angaben und Links: 15. Dezember 2026.</p>
<div class='check'><b>Online bestätigt</b>
<ul>
<li>1 US-Dollar = 4,2 Billionen Papiermark = 4,20 Rentenmark am 20.11.1923 (Bundesarchiv, LeMO, bpb).</li>
<li>Dollarkurs: rund 18.000 Mark im Januar 1923 (LWL), 630 Mrd. Mark am 12.11.1923 und 4,2 Billionen Mark am 20.11.1923 (Bundesarchiv); LeMO nennt für den 18.1.1923 23.000 Mark.</li>
<li>Brotpreis: 201 Milliarden Mark im November 1923, 250 Mark im Januar 1923, 0,80 Mark im Dezember 1919 (Deutscher Bundestag).</li>
<li>Rentenmark ab 15.11.1923, 1 Rentenmark = 1 Billion Papiermark (LeMO, Hessische Lehrkräfteakademie, Bundesarchiv).</li>
<li>354 politische Morde von rechts, 22 von links, 1919–1922; 326 der Morde von rechts ungesühnt (Gumbel).</li>
<li>Reparationen: 132 Milliarden Mark, Londoner Ultimatum 1921 (LeMO, bpb).</li>
<li>Kapp-Putsch: 13.–17. März 1920; Kapp ruft sich zum Reichskanzler aus, Lüttwitz wird Reichswehrminister; der Generalstreik bricht den Putsch (Bundesarchiv, LeMO, bpb).</li>
<li>Hitlerputsch: 8./9. November 1923; 16 Putschisten und 4 Polizisten getötet; NSDAP-Verbot; fünf Jahre Festungshaft, Entlassung am 20.12.1924 (bpb, LeMO, Historisches Lexikon Bayerns).</li>
<li>Zeitstrahl: Weimarer Verfassung 11.8.1919, Mord an Erzberger 26.8.1921, Mord an Rathenau 24.6.1922 (Bundesarchiv).</li>
<li>Die PDF-Bilder sind fünf belegte Archivfotos aus dem Bundesarchiv (CC BY-SA 3.0 DE) und eine KI-Illustration; Seite 1 zeigt alle fünf Archivfotos, Seite 2 vier davon und die KI-Illustration; jeder Ausschnitt trägt den Stempel „ARCHIV“ oder „KI-BILD“, der Bildnachweis steht auf Seite 2.</li>
<li>Schaubilder im Zahlenband: Brot-Balken logarithmisch, Dollarkurs linear von 0 bis 4,2 Billionen Mark, Mordstatistik als Punktraster (354 rote, 22 graue Punkte); die Skalen sind im Band beschriftet („ALLE WERTE GEPRÜFT · BROT LOGARITHMISCH“, „0 – 4,2 BIO. MARK“, „LOG-SKALA“).</li>
</ul></div>
<div class='check'><b>Noch mit dem Lehrbuch abzugleichen</b>
<ul>
<li>Reparationen: 132 Milliarden Goldmark (Londoner Ultimatum 1921).</li>
<li>Kapp-Putsch: 13.–17. März 1920, Generalstreik, Haltung der Reichswehr.</li>
<li>Hitlerputsch: 8./9. November 1923, 16 Putschisten und 4 Polizisten getötet, fünf Jahre Festungshaft, Entlassung am 20.12.1924 nach neun Monaten.</li>
<li>Zeitstrahl: Weimarer Verfassung 11.8.1919, Mord an Erzberger 26.8.1921, Mord an Rathenau 24.6.1922.</li>
<li>Diese Punkte sind online belegt (siehe oben); im Lehrbuch fehlen noch die Seitenzahlen.</li>
</ul></div>
</section>'''
section(r'''<section class='block' id='downloads'>''', NEW_DOWNLOADS)
section(r'''<section class='block' id='quellen'>''', NEW_QUELLEN)
section(r'''<section class='block' id='pruefung'>''', NEW_PRUEFUNG)
rep('promptnote', r'''<p class='note'>Die Prompts sind in der Reihenfolge aufgeführt, in der sie verwendet wurden. Die Prompts 1, 2, 7–13 und 15 sind die Originalformulierungen der Schülerin bzw. des Schülers.</p>''', r'''<p class='note'>Die Prompts sind in der Reihenfolge aufgeführt, in der sie verwendet wurden. Die Prompts 1, 2, 7–13 und 15–17 sind die Originalformulierungen der Schülerin bzw. des Schülers.</p>''')
rep('promptrows', r'''</tbody></table>''', r'''<tr><td class='n'>16</td><td>„Kannst du noch ein paar verschiedene Bildmittel mit reinpacken, Anschaulichkeit her?“</td><td>Zahlenband mit drei Schaubildern: Brotpreis-Balken (logarithmisch), Dollarkurs-Kurve und Punktraster zu Gumbels Mordstatistik (354 : 22); Legende der Bildzeichen auf Seite 2</td></tr>
<tr><td class='n'>17</td><td>„Bei den Absturz in Zahlen macht nur das 1 US-Dollar Logs Scalar. Das macht nicht so Sinn, das bitte fixen, weil der Strich geht ja nicht weiter nach oben, der bleibt dann einfach so. Sonst ist alles gut, aber fix das bitte.“</td><td>Dollarkurs von logarithmisch auf linear 0–4,2 Billionen Mark umgestellt: Die Kurve steigt bis zur Oberkante; Brot-Balken bleiben logarithmisch</td></tr>
</tbody></table>''')
rep('footer', r'''Stand: 8. Dezember 2026</span>''', r'''Stand: 15. Dezember 2026</span>''')
p.write_text(s, encoding='utf-8')
for line in log:
    print(line)
print('FERTIG')
