from pathlib import Path
p = Path('build-pdf.js')
s = p.read_text(encoding='utf-8')
log = []
def rep(name, old, new):
    global s
    n = s.count(old)
    log.append('REP ' + name + ' count=' + str(n))
    if n == 1:
        s = s.replace(old, new)
def replace_between(name, start_marker, end_marker, new):
    global s
    i = s.find(start_marker)
    j = -1
    if i != -1:
        j = s.find(end_marker, i + len(start_marker))
    log.append('BETWEEN ' + name + ' i=' + str(i) + ' j=' + str(j))
    if i != -1 and j != -1:
        s = s[:i] + new + s[j:]
rep('tornpath', r'''    const n = Math.max(3, Math.round(len / 7.2));
    for (let i = 0; i <= n; i++) {
      if (i === 0 && pts.length) continue;
      const t = i / n;
      let amp = rnd() * 4.8 - 1.2;
      if (rnd() < 0.14) amp += 3.0 + rnd() * 4.8;''', r'''    const n = Math.max(4, Math.round(len / 5.4));
    for (let i = 0; i <= n; i++) {
      if (i === 0 && pts.length) continue;
      const t = i / n;
      let amp = rnd() * 6.0 - 1.6;
      if (rnd() < 0.2) amp += 3.2 + rnd() * 5.6;''')
NEW_DRAW = r'''function drawClipping(doc, buf, x, y, w, h, deg, seed, meta, opt) {
  opt = opt || {};
  const padt = opt.padTop === undefined ? 9 : opt.padTop;
  const padx = 9;
  const iw = w - 2 * padx;
  const ih = opt.photoH || 100;
  const rnd = mulberry32(seed + 7);
  const pts = tornPath(w, h, seed);
  const age = '#E8D8B4';
  const ageDark = '#8A6B3F';

  doc.save();
  doc.translate(x, y);
  doc.rotate(deg);

  doc.save();
  doc.translate(2.0, 3.0);
  tracePath(doc, pts);
  doc.fillOpacity(0.16).fill('#241E17');
  doc.restore();
  doc.save();
  doc.translate(3.8, 5.6);
  tracePath(doc, pts);
  doc.fillOpacity(0.09).fill('#241E17');
  doc.restore();

  tracePath(doc, pts);
  doc.fill(age);

  tracePath(doc, pts);
  doc.save();
  doc.fillOpacity(0.55).lineWidth(0.8).strokeColor('#B89F72').stroke();
  doc.restore();

  doc.save();
  tracePath(doc, pts);
  doc.clip();

  // Abgenutzte Raender: dunkle, unruhige Kante mit mehreren Strichen
  tracePath(doc, pts);
  doc.save();
  doc.opacity(0.32).lineWidth(3.4).strokeColor(ageDark).stroke();
  doc.opacity(0.42).lineWidth(1.5).strokeColor('#5E4A2C').stroke();
  doc.restore();

  // Gilb- und Wasserflecken auf dem Papier
  for (let i = 0; i < 8; i++) {
    const sx = rnd() * w, sy = rnd() * h, sr = 7 + rnd() * 24;
    doc.circle(sx, sy, sr).fillOpacity(0.035 + rnd() * 0.05).fill(ageDark);
  }
  doc.fillOpacity(1);
  doc.save();
  doc.opacity(0.22).lineWidth(1.2).strokeColor(ageDark);
  doc.circle(w * 0.74, h * 0.2, 15 + rnd() * 6).stroke();
  doc.restore();

  // Knicke und Falzlinien
  const crease1 = [w * 0.34, 0, w * 0.62, h];
  const crease2 = [0, h * 0.72, w, h * 0.58];
  [crease1, crease2].forEach(function (c) {
    doc.save();
    doc.opacity(0.28).lineWidth(0.55).strokeColor('#9D8458');
    doc.moveTo(c[0], c[1]).lineTo(c[2], c[3]).stroke();
    doc.opacity(0.35).lineWidth(0.45).strokeColor('#FFF8E6');
    doc.moveTo(c[0] + 0.7, c[1] + 0.8).lineTo(c[2] + 0.7, c[3] + 0.8).stroke();
    doc.restore();
  });

  // Stockflecken (Foxing) und Schmutzspuren
  for (let i = 0; i < 48; i++) {
    const fx = 4 + rnd() * (w - 8), fy = 3 + rnd() * (h - 6);
    const fr = 0.35 + rnd() * 1.35;
    doc.circle(fx, fy, fr).fillOpacity(0.06 + rnd() * 0.16).fill(rnd() < 0.3 ? '#6B5434' : '#9A7B4A');
  }
  doc.fillOpacity(1);

  // Ausgefranste Raender: kleine Einrisse und Ausbrueche
  for (let i = 0; i < 12; i++) {
    const px = rnd() * w, top = rnd() < 0.5, py = top ? 0 : h;
    const dir = top ? 1 : -1;
    doc.polygon([px, py], [px + 2 + rnd() * 4, py + dir * (2.5 + rnd() * 2)], [px - 1.5 - rnd() * 3, py + dir * (3 + rnd() * 2.5)])
      .fillOpacity(0.55).fill('#CDBA92');
  }
  doc.fillOpacity(1);

  tracePath(doc, pts);
  doc.lineWidth(1.2).strokeColor('#E2D0A6').stroke();

  doc.rect(padx, padt, iw, ih).fill(C.imgBg);
  if (buf) drawCover(doc, buf, padx, padt, iw, ih);
  else missingFrame(doc, padx, padt, iw, ih);
  // Gealterter Abzug: warme Gilb-Schicht und abgeriebene Kanten
  doc.rect(padx, padt, iw, ih).fillOpacity(0.13).fill('#8B6A3C');
  doc.rect(padx, padt, iw, ih).fillOpacity(0.05).fill('#F5E7C6');
  doc.fillOpacity(1);
  doc.rect(padx, padt, iw, ih).lineWidth(0.4).strokeColor('#7A6846').stroke();
  doc.rect(padx - 1.6, padt - 1.6, iw + 3.2, ih + 3.2).lineWidth(0.5).strokeColor('#C9B68C').stroke();

  // Staubspuren ueber dem ganzen Ausschnitt
  for (let i = 0; i < 30; i++) {
    const dx = 2 + rnd() * (w - 4), dy = 2 + rnd() * (h - 4);
    const dr = 0.25 + rnd() * 0.7;
    doc.circle(dx, dy, dr).fillOpacity(0.05 + rnd() * 0.1).fill('#5B4A30');
  }
  doc.fillOpacity(1);

  const stampTxt = meta.kind === 'KI' ? 'KI-BILD' : 'ARCHIV';
  doc.font(F.stamp).fontSize(5.4).fillColor('#FFFFFF');
  const sw = doc.widthOfString(stampTxt) + 10;
  const sx = padx + iw - sw - 4;
  doc.rect(sx, padt + 4, sw, 9.5).fillOpacity(0.9).fill(meta.kind === 'KI' ? C.red : C.band);
  doc.fillOpacity(1).text(stampTxt, sx, padt + 5.6, { width: sw, align: 'center', characterSpacing: 0.8, lineBreak: false });

  let ty = padt + ih + 9;
  doc.font(F.label).fontSize(5.4).fillColor(C.red)
    .text('NR. ' + meta.n + ' · ' + meta.d, padx + 3, ty, { characterSpacing: 0.8, lineBreak: false });
  ty += 7.8;
  const tSize = fitText(doc, F.name, meta.t, iw - 6, meta.big ? 15 : 13, 8);
  doc.font(F.name).fontSize(tSize).fillColor(C.ink)
    .text(meta.t, padx + 3, ty, { width: iw - 6, lineBreak: false });
  ty += meta.big ? 17 : 15;
  doc.font('Times-Roman').fontSize(meta.big ? 7.4 : 6.9).fillColor(C.muted)
    .text(meta.c, padx + 3, ty, { width: iw - 6, lineGap: 1 });
  ty += doc.heightOfString(meta.c, { width: iw - 6, lineGap: 1 }) + 4;
  doc.font(F.small).fontSize(4.9).fillColor(C.muted)
    .text(meta.credit, padx + 3, ty, { width: iw - 6, lineBreak: false });

  for (let i = 0; i < 14; i++) {
    const p = pts[Math.floor(rnd() * pts.length)];
    const a = rnd() * Math.PI * 2;
    const l = 1 + rnd() * 2.4;
    doc.moveTo(p[0], p[1]).lineTo(p[0] + Math.cos(a) * l, p[1] + Math.sin(a) * l)
      .lineWidth(0.5).strokeColor('#FBF6EA').stroke();
  }

  doc.restore();
  doc.restore();
}
'''
replace_between('drawClipping', r'''function drawClipping(doc, buf, x, y, w, h, deg, seed, meta, opt) {''', r'''function pageTwo(doc, imgs) {''', NEW_DRAW + '\n')
rep('intro', r'''    .text('Vier Archivfotos aus dem Bundesarchiv und eine KI-Illustration – als Zeitungsausschnitte aufs Papier gelegt. '
      + 'Was diese Bilder zeigen und was nicht, steht im Kasten unten.', M, 76, { width: 470, lineGap: 1.6 });''', r'''    .text('Vier Archivfotos aus dem Bundesarchiv und eine KI-Illustration – als gealterte, abgenutzte Zeitungsausschnitte aufs Papier gelegt. '
      + 'Die Zeichen im Bild sind unten erklärt.', M, 76, { width: 470, lineGap: 1.6 });''')
rep('box', r'''  const boxY = maxBottom + 16;
  const boxH = 58;
  doc.rect(M, boxY, CW, boxH).fill(C.tint);
  doc.rect(M, boxY, 3, boxH).fill(C.red);
  doc.font(F.label).fontSize(6.1).fillColor(C.red)
    .text('HINWEIS ZUR QUELLENKRITIK', M + 12, boxY + 8, { characterSpacing: 1.2, lineBreak: false });
  doc.font('Helvetica').fontSize(6.8).fillColor(C.ink)
    .text('Die Archivfotos sind zeitgenössische Aufnahmen, aber Ausschnitte ohne Zusammenhang: Wer, wo, wann – das steht nur in der Bildunterschrift. '
      + 'Die KI-Illustration ist eine Rekonstruktion und kein Beweis. Beim fünften Ausschnitt gehört die eingedruckte Bildzeile zum historischen Abdruck der 1930er-Jahre. Für den Vortrag zählen die belegten Fakten von Seite 1.',
      M + 12, boxY + 18, { width: CW - 26, lineGap: 1.2 });

  // Legende der Bildzeichen
  const legY = boxY + boxH + 15;''', r'''  // Legende der Bildzeichen (der frühere Quellenkritik-Kasten ist entfernt)
  const legY = maxBottom + 24;''')
rep('checks', r'''  console.log('PAGE2_CLIP_MAX_BOTTOM=' + Math.round(maxBottom));
  console.log('PAGE2_CLIP_MAX_RIGHT=' + Math.round(maxRight));
  console.log('PAGE2_WIDE_TOP=' + Math.round(wideY) + ' BOTTOM=' + Math.round(wideY + wideH));
  console.log('PAGE2_BOX_TOP=' + Math.round(boxY) + ' BOTTOM=' + Math.round(boxY + boxH));
  console.log('PAGE2_FOOT_TOP=' + Math.round(footY - 6));
  console.log('PAGE2_CHECK_BOX_FOOTER=' + (boxY + boxH < footY - 6 ? 'OK' : 'OVERLAP'));
  console.log('PAGE2_CHECK_RIGHT_MARGIN=' + (maxRight <= W - M + 2 ? 'OK' : 'OVERFLOW'));
  console.log('PAGE2_CHECK_GAP=' + Math.round(footY - 6 - (boxY + boxH)));''', r'''  console.log('PAGE2_CLIP_MAX_BOTTOM=' + Math.round(maxBottom));
  console.log('PAGE2_CLIP_MAX_RIGHT=' + Math.round(maxRight));
  console.log('PAGE2_WIDE_TOP=' + Math.round(wideY) + ' BOTTOM=' + Math.round(wideY + wideH));
  console.log('PAGE2_LEGEND_TOP=' + Math.round(legY));
  console.log('PAGE2_FOOT_TOP=' + Math.round(footY - 6));
  console.log('PAGE2_CHECK_LEGEND_FOOTER=' + (legY + 10 < footY - 6 ? 'OK' : 'OVERLAP'));
  console.log('PAGE2_CHECK_RIGHT_MARGIN=' + (maxRight <= W - M + 2 ? 'OK' : 'OVERFLOW'));
  console.log('PAGE2_CHECK_GAP=' + Math.round(footY - 6 - (legY + 10)));''')
p.write_text(s, encoding='utf-8')
for line in log:
    print(line)
print('FERTIG')
