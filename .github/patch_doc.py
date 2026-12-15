from pathlib import Path
p = Path('Antworten-und-Prompts.doc')
s = p.read_text(encoding='utf-8')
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
def replace_tail(name, marker, new):
    global s
    i = s.find(marker)
    log.append('TAIL ' + name + ' pos=' + str(i))
    if i != -1:
        s = s[:i] + new
rep('meta', r'''<p class='meta'>Geschichte · Schulprojekt · Stand: 8. Dezember 2026 · Fassung 5</p>''', r'''<p class='meta'>Geschichte · Schulprojekt · Stand: 15. Dezember 2026 · Fassung 6</p>''')
rep('teilA', r'''<p class='small'>In der Tabelle in Teil C sind diese beiden Nachrichten als Nr. 14 und Nr. 15 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>''', r'''<p><b>13.</b> (Bildmittel im Zahlenband)</p>
<div class='prompt'>„Kannst du noch ein paar verschiedene Bildmittel mit reinpacken, Anschaulichkeit her?“</div>
<p><b>14.</b> (Dollarkurs im Zahlenband)</p>
<div class='prompt'>„Bei den Absturz in Zahlen macht nur das 1 US-Dollar Logs Scalar. Das macht nicht so Sinn, das bitte fixen, weil der Strich geht ja nicht weiter nach oben, der bleibt dann einfach so. Sonst ist alles gut, aber fix das bitte.“</div>
<p class='small'>In der Tabelle in Teil C sind die letzten vier Nachrichten als Nr. 14–17 geführt; dort stehen auch die technischen Zwischen-Prompts 3–6.</p>''')
rep('teilBintro', r'''<p class='small'>Antwort 6 und 9 beschreiben den Stand von Fassung 3 – damals waren alle fünf Bilder KI-Illustrationen. Seit Antwort 11 besteht Seite 2 aus vier Archivfotos aus dem Bundesarchiv und einer KI-Illustration.</p>''', r'''<p class='small'>Antwort 6 und 9 beschreiben den Stand von Fassung 3 – damals waren alle fünf Bilder KI-Illustrationen. Seit Antwort 11 besteht Seite 2 aus vier Archivfotos aus dem Bundesarchiv und einer KI-Illustration. Antwort 13 beschreibt das Zahlenband mit logarithmischem Dollarkurs; Antwort 14 ersetzt ihn durch die lineare Achse von 0 bis 4,2 Billionen Mark.</p>''')
TEILB_NEU = r'''<h3>Antwort 13 – Zahlenband mit drei Schaubildern</h3>
<div class='answer'>
<p>Die Bilanzleiste ist jetzt ein Zahlenband „Der Absturz in Zahlen“ mit drei Schaubildern statt einer Tabelle:</p>
<ul>
<li><b>Brotpreis (Berlin):</b> drei Balken für Dezember 1919 (0,80 Mark), Januar 1923 (250 Mark) und 20. November 1923 (201 Mrd. Mark), logarithmisch gestaucht, damit alle drei Werte sichtbar bleiben.</li>
<li><b>1 US-Dollar:</b> eine Kurve mit den Punkten Januar 1923 (18.000 Mark), 12. November 1923 (630 Mrd. Mark) und 20. November 1923 (4,2 Billionen Mark).</li>
<li><b>Politische Morde 1919–1922:</b> 354 rote Punkte für die Morde von rechts, 22 graue für die von links, darunter „326 davon ungesühnt“ (Gumbel).</li>
</ul>
<p>Die Bandüberschrift „Der Absturz in Zahlen“ nennt, dass alle Werte geprüft sind; darunter stehen die Quellen der Preise und Kurse. Auf Seite 2 kam eine Legende der Bildzeichen hinzu: <b>ARCHIV</b> (zeitgenössische Aufnahme), <b>KI-BILD</b> (Rekonstruktion, kein Beweis) und <b>BILDTEXT 1933</b> (gehört zum historischen Abdruck).</p>
<p><b>Geprüft:</b> Die Build-Prüfungen für Seite 1 und Seite 2 waren OK (<i>PAGE1_CHECK_FIT=OK</i>), das PDF hat weiterhin zwei Seiten. Zwei Fehler im Band sind behoben: eine doppelt deklarierte Variable und unsichtbare Legenden-Chips, deren Schrift die Hintergrundfarbe geerbt hatte.</p>
</div>

<h3>Antwort 14 – Dollarkurs linear von 0 bis 4,2 Billionen Mark</h3>
<div class='answer'>
<p>Die Dollar-Kurve hatte eine logarithmische Achse. Dadurch wirkte sie flach und der Strich reichte nicht bis an die Oberkante des Feldes. Jetzt ist die Achse linear:</p>
<ul>
<li>Neue Skala 0 bis 4,2 Billionen Mark, beschriftet mit „0 – 4,2 BIO. MARK“; die Kurve steigt bis zur oberen Begrenzungslinie, der Endpunkt sitzt am rechten Rand.</li>
<li>Die Kopfzeile des Bandes heißt jetzt „ALLE WERTE GEPRÜFT · BROT LOGARITHMISCH“; die Brot-Balken bleiben logarithmisch, denn sie umfassen Werte von 0,80 Mark bis 201 Milliarden Mark.</li>
<li>Die drei Datenpunkte und ihre Beschriftungen bleiben: Januar 1923 18.000 Mark, 12.11. 630 Mrd. Mark, 20.11. 4,2 Bio. Mark.</li>
</ul>
<p><b>Geprüft:</b> <i>PAGE1_CHECK_FIT=OK</i>, die Prüfungen auf Seite 2 OK, <i>PDF_PAGES=2</i>. Der Build wurde per GitHub hochgeladen (Commit ee8a41f), neu veröffentlicht und die Live-PDF mit dem lokalen Build verglichen: beide Seiten sind byte-gleich (<i>P1_IDENTISCH</i>, <i>P2_IDENTISCH</i>).</p>
</div>

'''
insert_before('teilB', r'''<h2 class='pb'>Teil C · Arbeits-Prompts (Reihenfolge der Verwendung)</h2>''', TEILB_NEU)
TEILC_ROWS = r'''<tr><td>16</td><td>„Kannst du noch ein paar verschiedene Bildmittel mit reinpacken, Anschaulichkeit her?“</td><td>Zahlenband als drei Schaubilder (Brot-Balken, Dollarkurs-Kurve, Punktraster 354 : 22), Legende der Bildzeichen auf Seite 2</td></tr>
<tr><td>17</td><td>„Bei den Absturz in Zahlen macht nur das 1 US-Dollar Logs Scalar. Das macht nicht so Sinn, das bitte fixen, weil der Strich geht ja nicht weiter nach oben, der bleibt dann einfach so. Sonst ist alles gut, aber fix das bitte.“</td><td>Dollarkurs linear 0–4,2 Billionen Mark; Kurve steigt bis zur Oberkante; Brot-Balken bleiben logarithmisch; Fassung 6</td></tr>
'''
rep('teilC', r'''</table>''', TEILC_ROWS + r'''</table>''')
TAIL = r'''<h2>Teil D · Quellen</h2>
<p class='small'>Alle Links und Zahlen wurden zuletzt am 15. Dezember 2026 geprüft. Online bestätigt: Dollarkurs 4,2 Billionen Papiermark am 20.11.1923 und 630 Mrd. Mark am 12.11.1923; Rentenmark ab 15.11.1923 (1 : 1 Billion); Brotpreise 0,80 Mark (Dez. 1919), 250 Mark (Jan. 1923) und 201 Mrd. Mark (Nov. 1923); Dollarkurs Januar 1923 rund 18.000 Mark; 354 zu 22 Morde, 326 davon von rechts ungesühnt; Reparationen 132 Mrd. Mark (Londoner Ultimatum 1921); Kapp-Putsch 13.–17.3.1920; Hitlerputsch 8./9.11.1923 mit 16 toten Putschisten und 4 toten Polizisten; Haftentlassung Hitlers am 20.12.1924. Mit * markierte Angaben sind zusätzlich mit dem Lehrbuch abzugleichen; dort fehlen noch die Seitenzahlen.</p>
<ul>
<li><b>Deutscher Bundestag</b>, „Hyperinflation in Deutschland 1923“, 10.10.2023 – Brotpreise Dezember 1919 bis November 1923 (0,80 Mark Dezember 1919; 250 Mark Januar 1923; 201 Milliarden Mark November 1923); Rentenmark ab 15.11.1923, 1 Billion Papiermark = 1 Rentenmark, 1 Dollar = 4,20 Rentenmark.<br><span class='small'>https://www.bundestag.de/parlament/geschichte/100-jahre-weimar/hyperinflation-970722</span></li>
<li><b>Deutsches Historisches Museum, LeMO</b>, „Inflation 1923“ – Dollar-Kurs 4,2 Billionen Papiermark = 4,20 Rentenmark; Grundkapital der Rentenbank; Währungsreform am 15. November 1923.<br><span class='small'>https://www.dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/inflation</span></li>
<li><b>DHM, LeMO</b>, Jahreschronik 1923 – Rentenmark ab 15.11.1923, Kursfestsetzung 20.11.1923, Dollar am 18.1.1923 bei 23.000 Mark.<br><span class='small'>https://www.dhm.de/lemo/jahreschronik/1923</span></li>
<li><b>Bundesarchiv, Akten der Reichskanzlei</b>, Kabinettssitzung 3.12.1923 – Dollar am 12.11.1923 = 630 Mrd., am 20.11.1923 = 4200 Mrd. = 4,2 Bill. Papiermark = 1 Dollar; 1 Bill. Papiermark = 1 Rentenmark.<br><span class='small'>https://aktenreichskanzlei.bundesarchiv.de/resources/pdf/ma1-D4.pdf</span></li>
<li><b>Hessische Lehrkräfteakademie</b>, „15. November 1923: 100. Jahrestag der Einführung der Rentenmark“ – Umtausch 1 : 1 Billion.<br><span class='small'>https://hlz.hessen.de/themen/detailansicht/15-november-1923-100-jahrestag-der-einfuehrung-der-rentenmark</span></li>
<li><b>Historisches Lexikon Bayerns</b>, „Währungsreform 1923/24“ – Ende der Inflation am 15. November 1923.<br><span class='small'>https://www.historisches-lexikon-bayerns.de/Lexikon/Artikel_44822</span></li>
<li><b>Historisches Lexikon Bayerns</b>, „Inflation, 1914–1923“ – 1 US-Dollar am 20.11.1923 = 4,2 Billionen Mark; 1 kg Roggenbrot in Berlin am 3.1.1923 = 163 Mark, am 19.11.1923 = 233 Mrd. Mark.<br><span class='small'>https://www.historisches-lexikon-bayerns.de/Lexikon/Artikel_44730</span></li>
<li><b>LWL EDU_Westfalen</b>, „Teuerungszahlen“ – Dollarkurs im Januar 1923 1 : 18.000, im November 1923 1 : 4,2 Billionen.<br><span class='small'>https://eduwestfalen.lwl.org/lernressource/teuerungszahlen</span></li>
<li><b>E. J. Gumbel</b>, „Vier Jahre politischer Mord“ (1922) – 354 Morde von rechts, 22 von links (1919–1922), 326 der rechten Morde ungesühnt.<br><span class='small'>https://www.gutenberg.org/files/39667/39667-h/39667-h.htm</span></li>
<li><b>HDWR</b>, „Trauma 23. Deutschlands Hyperinflation vor 100 Jahren“ (PDF) – Rentenmark, 1 Rentenmark = 1 Billion Papiermark = 4,20 Dollar.<br><span class='small'>https://www.hdwr.de/wp-content/uploads/20240212_HDWR_Hyperinflation_Dokumentation_DE.pdf</span></li>
<li><b>Bundesarchiv</b>, „Kapp-Lüttwitz-Putsch“ – Kapp ruft sich am 13.3.1920 zum Reichskanzler aus, Lüttwitz wird Reichswehrminister; Generalstreik, Flucht am 17.3.1920.<br><span class='small'>https://weimar.bundesarchiv.de/WEIMAR/DE/Content/Dokumente-zur-Zeitgeschichte/1920-03-13_kapp-putsch.html</span></li>
<li><b>DHM, LeMO</b>, „Lüttwitz-Kapp-Putsch 1920“ – Auflösung der Marinebrigade Ehrhardt, Besetzung des Berliner Regierungsviertels am 13.3.1920.<br><span class='small'>https://www.dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/luettwitz-kapp-putsch-1920</span></li>
<li><b>DHM, LeMO</b>, „Reparationen“ – 132 Milliarden Mark, Londoner Ultimatum 1921.<br><span class='small'>https://www.dhm.de/lemo/kapitel/weimarer-republik/aussenpolitik/reparationen</span></li>
<li><b>DHM, LeMO</b>, „Hitler-Putsch 1923“ – 16 Demonstranten und 4 Polizisten getötet; NSDAP reichsweit verboten; fünf Jahre Festungshaft.<br><span class='small'>https://www.dhm.de/lemo/kapitel/weimarer-republik/innenpolitik/hitler</span></li>
<li><b>Bundeszentrale für politische Bildung</b>, „26. Februar 1924: Prozess wegen Hochverrats gegen Hitler“ – 4 Polizisten und 16 Putschisten getötet; mildes Urteil, Entlassung im Dezember 1924.<br><span class='small'>https://www.bpb.de/kurz-knapp/hintergrund-aktuell/545843/26-februar-1924-prozess-wegen-hochverrats-gegen-hitler</span></li>
<li><b>Bundeszentrale für politische Bildung</b>, „Kampf um die Republik 1919–1923“ – Reparationen, passiver Widerstand, Rentenmark (1 Billion Papiermark = 1 Rentenmark, 4,2 Rentenmark = 1 Dollar), Kapp-Putsch.<br><span class='small'>https://www.bpb.de/themen/erster-weltkrieg-weimar/weimarer-republik/275837/kampf-um-die-republik-1919-1923</span></li>
<li><b>Historisches Lexikon Bayerns</b>, „Hitlerputsch (8./9. November 1923)“ – 20 Tote am Odeonsplatz, Hitlers Entlassung am 20.12.1924.<br><span class='small'>https://www.historisches-lexikon-bayerns.de/Lexikon/Hitlerputsch_(8./9._November_1923)</span></li>
<li><b>Bundesarchiv</b>, „Politische Morde in der Weimarer Republik“ und „Unterzeichnung der Weimarer Verfassung“ – Mord an Erzberger am 26.8.1921, Mord an Rathenau am 24.6.1922; Verfassung vom 11.8.1919.<br><span class='small'>https://weimar.bundesarchiv.de/WEIMAR/DE/Content/Virtuelle-Ausstellungen/Nach-dem-grossen-Krieg/2022-08-18_politische-morde.html</span></li>
<li><b>Deutsche Bundesbank / Statistisches Reichsamt</b> – im Zahlenband des Plakats als Kursquelle genannt (Zeitachse schematisch); die einzelnen Kurswerte sind über Bundesarchiv, LeMO und LWL belegt.</li>
<li><b>Bildnachweis PDF</b> – fünf zeitgenössische Fotos aus dem Bundesarchiv (alle CC BY-SA 3.0 DE): Bild 146-1972-033-17 (Otto Haeckel, Kapp-Putsch), Bild 183-L40010 (Walther Rathenau), Bild 183-R09876 (Ruhrbesetzung), Bild 102-00104 (Georg Pahl, Inflation), Bild 119-1426 (Odeonsplatz); dazu eine KI-Illustration (Freebuff, 8. Dezember 2026). Seite 1 zeigt alle fünf Archivfotos, Seite 2 vier davon und die KI-Illustration als gerissene Zeitungsausschnitte; jeder Ausschnitt trägt den Stempel „ARCHIV“ oder „KI-BILD“.<br><span class='small'>https://commons.wikimedia.org/wiki/Category:Bundesarchiv</span></li>
<li>*<b>Lehrbuch</b> – Reparationen (132 Mrd. Goldmark, Londoner Ultimatum 1921), Kapp-Putsch, Hitlerputsch, Attentate: Seitenzahl ergänzen.</li>
</ul>

<h2>Teil E · Offene Punkte vor der Abgabe</h2>
<ul>
<li>Namen und Klasse im Fuß des Plakats ergänzen.</li>
<li>Lehrbuchseiten in der Quellenzeile nachtragen; die Angaben sind online belegt (siehe Teil D).</li>
<li>PDF von der Website laden (2 Seiten: Plakat + Bildteil) und beide Seiten ausdrucken; dabei die Reißkanten und den Beschnitt der fünf Motive prüfen.</li>
<li>Im Zahlenband die Skalen erklären können: Brot-Balken logarithmisch, Dollarkurs linear von 0 bis 4,2 Billionen Mark, Mordstatistik als Punktraster (354 : 22).</li>
<li>Jede Person übt jede Krise anhand der Zeile: Datum, Ursachen, Verlauf, Folgen.</li>
<li>Beim Vortrag klarstellen: Die Archivfotos sind zeitgenössische Aufnahmen, die KI-Illustration ist eine Rekonstruktion – keine Quelle, sondern eine Veranschaulichung.</li>
</ul>

</body>
</html>
'''
replace_tail('teilDE', r'''<h2>Teil D · Quellen</h2>''', TAIL)
p.write_text(s, encoding='utf-8')
for line in log:
    print(line)
print('FERTIG')
