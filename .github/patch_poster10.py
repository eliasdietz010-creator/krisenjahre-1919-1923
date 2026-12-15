# -*- coding: utf-8 -*-
import re


def rep(s, old, new, name):
    n = s.count(old)
    print('REP ' + name + ' count=' + str(n))
    if n != 1:
        raise SystemExit('FAIL ' + name + ' count=' + str(n))
    return s.replace(old, new, 1)


js = open('build-pdf.js', encoding='utf-8').read()

NEW_KRISEN = '''const KRISEN = [
  {
    n: '01', d: '13.–17. MÄRZ 1920', t: 'Kapp-Putsch', img: 'kapp',
    u: 'Offiziere und Freikorps verachten die Republik; die Reichswehr steht den Putschisten näher als der Regierung.',
    v: 'Kapp ruft sich am 13. März 1920 in Berlin zum Reichskanzler aus. Die Regierung flieht, ein Generalstreik bricht den Putsch.',
    f: 'Nach vier Tagen ist der Putsch vorbei; es folgt der Ruhraufstand. Die Republik bleibt, die Rechte eine Gefahr.',
    kern: '» Der Putsch scheitert am Generalstreik – die Freikorps bleiben bewaffnet.'
  },
  {
    n: '02', d: '1919–1922', t: 'Politische Morde', img: 'kiMorde', extraImg: 'rathenau',
    u: 'Rechtsradikale Geheimbünde wie die „Organisation Consul“ kämpfen mit Attentaten gegen die Demokratie.',
    v: 'Morde an Erzberger (1921), Gareis (1921) und Rathenau (1922); die Täter entkommen oder erhalten milde Strafen.',
    f: 'Republikschutzgesetz 1922. Gumbel zählt 354 Morde von rechts – die meisten bleiben ungesühnt.',
    kern: '» Die Reparationen bleiben offen – Frankreich greift zu.'
  },
  {
    n: '03', d: 'AB 11. JANUAR 1923', t: 'Ruhrbesetzung', img: 'ruhr',
    u: 'Das Reich bleibt mit den Reparationen (132 Mrd. Goldmark) im Rückstand; Frankreich und Belgien greifen zu.',
    v: 'Am 11. Januar 1923 besetzen französische und belgische Truppen das Ruhrgebiet. Die Regierung ruft zum passiven Widerstand auf.',
    f: 'Der Ruhrkampf lähmt die Wirtschaft und wird mit der Notenpresse bezahlt. Im September 1923 bricht die Regierung ihn ab.',
    kern: '» Der Staat druckt immer mehr Geld – die Preise laufen davon.'
  },
  {
    n: '04', d: '1923', t: 'Hyperinflation', img: 'geld',
    u: 'Kriegsschulden, Reparationen und passiver Widerstand: Der Staat druckt immer mehr Geld statt Steuern zu erheben.',
    v: 'Der Dollar steigt von 18.000 Mark (Januar 1923) auf 4,2 Billionen (20. November); ein Brot kostet 201 Milliarden Mark.',
    f: 'Sparer verlieren ihr Vermögen, Schuldner und Spekulanten gewinnen. Die Rentenmark stoppt im November die Inflation.',
    kern: '» Die Krise macht radikale Lösungen mehrheitsfähig.'
  },
  {
    n: '05', d: '8./9. NOVEMBER 1923', t: 'Hitlerputsch', img: 'putsch',
    u: 'Die 1920 in München gegründete NSDAP will die Republik stürzen – mit Teilen von Reichswehr und bayerischer Landespolizei.',
    v: 'Am 8./9. November 1923 ruft Hitler im Bürgerbräukeller die „nationale Revolution“ aus; die Polizei stoppt den Marsch zur Feldherrnhalle.',
    f: '16 Putschisten und 4 Polizisten sterben. NSDAP verboten, Hitler fünf Jahre Festungshaft (nach neun Monaten frei).',
    kern: '» Der Putsch scheitert – die NSDAP setzt auf Propaganda statt Gewalt.'
  }
];
'''
rx = re.compile(r"const KRISEN = \[.*?\n\];\n", re.S)
print('REP krisen count=' + str(len(rx.findall(js))))
if len(rx.findall(js)) != 1:
    raise SystemExit('FAIL krisen')
js = rx.sub(lambda m: NEW_KRISEN, js, count=1)

NEW_POSTER = '''/* --------------------------------------------------------------- Plakat */
function measureCard(doc, c, idx, w, opts) {
  opts = opts || {};
  const wide = !!opts.wide;
  const p = 8;
  const photoW = wide ? 164 : 84;
  const photoH = wide ? 80 : 61;
  const photoRight = !wide && (idx === 1 || idx === 3);
  const txOff = photoRight ? p : p + photoW + 10;
  const tw = w - txOff - p;
  const bodySize = wide ? 7.1 : 6.7;
  const labelSize = 5.2;
  const labelH = 7.0;
  const blockGap = 2.6;
  const headerH = 24;
  const pts = [['URSACHEN', c.u], ['VERLAUF', c.v], ['FOLGEN', c.f]];
  let textH = 0;
  pts.forEach(function (pt, i) {
    doc.font('Helvetica').fontSize(bodySize);
    textH += labelH + doc.heightOfString(pt[1], { width: tw, lineGap: 1.0 });
    if (i < pts.length - 1) textH += blockGap;
  });
  let kernH = 0;
  if (c.kern) {
    doc.font('Times-Italic').fontSize(wide ? 7.4 : 6.5);
    kernH = 3.0 + doc.heightOfString(c.kern, { width: tw, lineGap: 0.8 });
  }
  let mediaH = photoH;
  if (c.extraImg) mediaH = photoH + 7 + 30 + 9;
  const contentH = textH + kernH;
  const innerH = Math.max(mediaH, contentH);
  const h = p + headerH + 3 + innerH + p;
  return { wide: wide, p: p, photoW: photoW, photoH: photoH, photoRight: photoRight, tw: tw, bodySize: bodySize, labelSize: labelSize, labelH: labelH, blockGap: blockGap, headerH: headerH, angle: opts.angle || 0, titleStart: wide ? 14.2 : 12.2, h: h, contentH: contentH, mediaH: mediaH };
}

function drawCard(doc, c, idx, x, y, w, h, imgs, m) {
  const p = m.p;
  doc.save();
  doc.roundedRect(x + 1.6, y + 2.2, w, h, 3).fillOpacity(0.14).fill('#241E17');
  doc.restore();
  doc.roundedRect(x, y, w, h, 3).fill(C.paper2);
  doc.save();
  doc.roundedRect(x, y, w, h, 3).clip();
  doc.rect(x, y, w, 3).fill(C.red);
  doc.restore();
  doc.roundedRect(x, y, w, h, 3).lineWidth(0.6).strokeColor(C.line).stroke();

  doc.roundedRect(x + p, y + p + 1.5, 20, 15, 2).fill(C.red);
  doc.font(F.stamp).fontSize(7.4).fillColor('#FFFFFF')
    .text(c.n, x + p, y + p + 5.2, { width: 20, align: 'center', lineBreak: false, characterSpacing: 0.4 });
  const titleMax = w - 2 * p - 27;
  const tSize = fitText(doc, F.row, c.t.toUpperCase(), titleMax, m.titleStart, 8.5);
  doc.font(F.row).fontSize(tSize).fillColor(C.ink)
    .text(c.t.toUpperCase(), x + p + 27, y + p + 0.2, { width: titleMax, lineBreak: false, characterSpacing: 0.3 });
  doc.font(F.label).fontSize(m.wide ? 5.5 : 5.1).fillColor(C.red)
    .text(c.d, x + p + 27, y + p + 14.8, { width: titleMax, lineBreak: false, characterSpacing: 0.7 });

  const bodyY = y + p + m.headerH + 2;
  const photoX = m.photoRight ? x + w - p - m.photoW : x + p;
  const b = BILDER[c.img];
  photoPlate(doc, imgs[c.img], photoX, bodyY, m.photoW, m.photoH, m.angle, b && b.kind === 'ARCHIV' ? 'ARCHIV' : 'KI-BILD', b ? b.anchor : 0.5);

  if (c.extraImg) {
    const exW = 46, exH = 30;
    const exX = m.photoRight ? x + w - p - exW : x + p;
    const exY = bodyY + m.photoH + 7;
    const eb = BILDER[c.extraImg];
    photoPlate(doc, imgs[c.extraImg], exX, exY, exW, exH, -1.4, 'ARCHIV', eb ? eb.anchor : 0.5);
    doc.font(F.small).fontSize(4.4).fillColor(C.muted)
      .text('Walther Rathenau, 1922', exX - 2, exY + exH + 3.5, { width: exW + 6, align: 'center', lineBreak: false });
  }

  const tx = m.photoRight ? x + p : x + p + m.photoW + 10;
  const tw = m.tw;
  const pts = [['URSACHEN', c.u], ['VERLAUF', c.v], ['FOLGEN', c.f]];
  let ty = bodyY;
  pts.forEach(function (pt, i) {
    doc.font(F.label).fontSize(m.labelSize).fillColor(C.red)
      .text(pt[0], tx, ty, { characterSpacing: 0.8, lineBreak: false });
    ty += m.labelH;
    doc.font('Helvetica').fontSize(m.bodySize).fillColor(C.ink)
      .text(pt[1], tx, ty, { width: tw, lineGap: 1.0 });
    ty += doc.heightOfString(pt[1], { width: tw, lineGap: 1.0 });
    if (i < pts.length - 1) ty += m.blockGap;
  });
  if (c.kern) {
    ty += 3.0;
    doc.font('Times-Italic').fontSize(m.wide ? 7.4 : 6.5).fillColor(C.red)
      .text(c.kern, tx, ty, { width: tw, lineGap: 0.8 });
    ty += doc.heightOfString(c.kern, { width: tw, lineGap: 0.8 });
  }
  console.log('CARD' + c.n + ' y=' + Math.round(y) + ' h=' + Math.round(h) + ' right=' + Math.round(x + w) + ' textBottom=' + Math.round(ty) + ' cardBottom=' + Math.round(y + h));
  return y + h;
}

function posterPage(doc, imgs) {
  doc.rect(0, 0, W, H).fill(C.paper);
  doc.rect(0, 0, W, 6).fill(C.red);

  doc.font(F.label).fontSize(6.8).fillColor(C.red)
    .text('WEIMARER REPUBLIK · KRISENJAHRE', M, 15, { characterSpacing: 1.4, lineBreak: false });
  doc.font(F.small).fontSize(6.6).fillColor(C.muted)
    .text('GESCHICHTE · PLAKAT · 2026', 0, 15.4, { width: W - M, align: 'right', characterSpacing: 1.2, lineBreak: false });
  hair(doc, M, W - M, 28, C.line, 0.6);

  const headSize = fitText(doc, F.head, 'Krisenjahre 1919–1923', CW, 44, 26);
  doc.font(F.head).fontSize(headSize).fillColor(C.ink)
    .text('Krisenjahre ', M, 31, { lineBreak: false, continued: true });
  doc.fillColor(C.red).text('1919–1923', { lineBreak: false });
  const headH = doc.heightOfString('Krisenjahre', { lineBreak: false });
  const ruleY = 31 + headH + 2;
  hair(doc, M, W - M, ruleY, C.ink, 1.1);

  const sub = 'Fünf Krisen brachten die junge Republik an den Rand – jede mit Ursachen, Verlauf und Folgen. Die Karten folgen dem Verlauf der Jahre; die roten Merksätze zeigen, wie eine Krise die nächste vorbereitet.';
  doc.font('Helvetica').fontSize(8.0).fillColor(C.muted).text(sub, M, ruleY + 5, { width: CW, lineGap: 1.6 });
  const subH = doc.heightOfString(sub, { width: CW, lineGap: 1.6 });

  /* Zeitstrahl */
  const tlY = ruleY + 5 + subH + 10;
  const colW = CW / ZEITSTRAHL.length;
  hair(doc, M, W - M, tlY, C.ink, 0.8);
  for (let i = 0; i < ZEITSTRAHL.length - 1; i++) {
    arrowRight(doc, M + (i + 1) * colW - 11, tlY, 7, C.red, 0.7);
  }
  ZEITSTRAHL.forEach(function (item, i) {
    const cx = M + i * colW + colW / 2;
    doc.save();
    doc.translate(cx, tlY);
    doc.rotate(45);
    doc.rect(-2.1, -2.1, 4.2, 4.2).fill(C.red);
    doc.restore();
    doc.font(F.label).fontSize(5).fillColor(C.red)
      .text(item[0], cx - colW / 2 + 3, tlY - 9.4, { width: colW - 6, align: 'center', characterSpacing: 0.5, lineBreak: false });
    doc.font('Times-Roman').fontSize(6.7).fillColor(C.ink)
      .text(item[1], cx - colW / 2 + 3, tlY + 5.0, { width: colW - 6, align: 'center' });
  });

  /* Karten */
  const cardsTop = tlY + 24;
  hair(doc, M, W - M, cardsTop - 7, C.line, 0.5);
  const gap = 16;
  const cardW = (CW - gap) / 2;
  const xL = M, xR = M + cardW + gap;
  const angles = [-1.2, 1.3, -1.0, 1.2, -0.7];

  let rowY = cardsTop;
  const m1 = measureCard(doc, KRISEN[0], 0, cardW, { angle: angles[0] });
  const m2 = measureCard(doc, KRISEN[1], 1, cardW, { angle: angles[1] });
  const h1 = Math.max(m1.h, m2.h);
  drawCard(doc, KRISEN[0], 0, xL, rowY, cardW, h1, imgs, m1);
  drawCard(doc, KRISEN[1], 1, xR, rowY, cardW, h1, imgs, m2);
  rowY += h1 + 11;

  const m3 = measureCard(doc, KRISEN[2], 2, cardW, { angle: angles[2] });
  const m4 = measureCard(doc, KRISEN[3], 3, cardW, { angle: angles[3] });
  const h2 = Math.max(m3.h, m4.h);
  drawCard(doc, KRISEN[2], 2, xL, rowY, cardW, h2, imgs, m3);
  drawCard(doc, KRISEN[3], 3, xR, rowY, cardW, h2, imgs, m4);
  rowY += h2 + 11;

  const m5 = measureCard(doc, KRISEN[4], 4, CW, { wide: true, angle: angles[4] });
  drawCard(doc, KRISEN[4], 4, M, rowY, CW, m5.h, imgs, m5);
  const cardsBottom = rowY + m5.h;

  /* Zahlenband */
  const bandTop = cardsBottom + 9;
  tornBand(doc, M, bandTop, CW, 15, 4711, C.band, 'DER ABSTURZ IN ZAHLEN', 'ALLE WERTE GEPRÜFT · BROT LOGARITHMISCH');
  const numTop = bandTop + 22;

  const aX = M, aW = 176;
  doc.font(F.label).fontSize(5.5).fillColor(C.red)
    .text('BROT (BERLIN)', aX, numTop, { characterSpacing: 0.9, lineBreak: false });
  doc.font(F.small).fontSize(4.6).fillColor(C.muted)
    .text('LOG-SKALA', 0, numTop + 0.7, { width: aX + aW, align: 'right', characterSpacing: 0.8, lineBreak: false });
  hair(doc, aX, aX + aW, numTop + 8.5, C.line, 0.5);
  const aLogMin = Math.log10(0.1), aLogMax = Math.log10(201e9);
  const brotRows = [['Dez. 1919', '0,80 Mark', 0.8], ['Januar 1923', '250 Mark', 250], ['20. Nov. 1923', '201 Mrd.', 201e9]];
  brotRows.forEach(function (r, i) {
    const ry = numTop + 12.5 + i * 11;
    doc.font(F.small).fontSize(6.2).fillColor(C.ink).text(r[0], aX, ry, { width: 54, lineBreak: false });
    doc.font(F.num).fontSize(6.8).fillColor(C.ink).text(r[1], aX + 56, ry - 0.2, { width: 58, lineBreak: false });
    doc.rect(aX + 116, ry + 1.2, 58, 3.2).fill('#DCD0B6');
    const bw = Math.max(1.2, 58 * (Math.log10(r[2]) - aLogMin) / (aLogMax - aLogMin));
    doc.rect(aX + 116, ry + 1.2, bw, 3.2).fill(C.red);
  });

  const bX = M + 190, bW = 196;
  doc.font(F.label).fontSize(5.5).fillColor(C.red)
    .text('1 US-DOLLAR', bX, numTop, { characterSpacing: 0.9, lineBreak: false });
  doc.font(F.small).fontSize(4.6).fillColor(C.muted)
    .text('0 – 4,2 BIO. MARK', 0, numTop + 0.7, { width: bX + bW, align: 'right', characterSpacing: 0.8, lineBreak: false });
  hair(doc, bX, bX + bW, numTop + 8.5, C.line, 0.5);
  const kTop = numTop + 12, kH = 22, kMax = 4.2e12;
  function kursY(v) { return kTop + kH - Math.max(0.7, v / kMax * kH); }
  hair(doc, bX, bX + bW, kTop, C.soft, 0.4);
  hair(doc, bX, bX + bW, kTop + kH, C.line, 0.5);
  const kurs = [[bX + 4, 18000], [bX + 100, 6.3e11], [bX + bW - 3, 4.2e12]];
  doc.lineWidth(1).strokeColor(C.red);
  doc.moveTo(kurs[0][0], kursY(kurs[0][1]));
  doc.lineTo(kurs[1][0], kursY(kurs[1][1]));
  doc.lineTo(kurs[2][0], kursY(kurs[2][1]));
  doc.stroke();
  kurs.forEach(function (p) { doc.circle(p[0], kursY(p[1]), 1.7).fill(C.red); });
  doc.font(F.small).fontSize(4.5).fillColor(C.muted);
  doc.text('Jan. 1923', bX, kTop + kH + 2.6, { lineBreak: false });
  doc.text('12.11.', bX + 88, kTop + kH + 2.6, { lineBreak: false });
  doc.text('20.11.', bX + 164, kTop + kH + 2.6, { lineBreak: false });
  doc.font(F.small).fontSize(4.8).fillColor(C.ink);
  doc.text('18.000', bX, kTop + kH + 7.2, { lineBreak: false });
  doc.text('630 Mrd.', bX + 88, kTop + kH + 7.2, { lineBreak: false });
  doc.text('4,2 Bio.', bX + 164, kTop + kH + 7.2, { lineBreak: false });

  const dX = M + 400, dW = CW - 400;
  doc.font(F.label).fontSize(5.5).fillColor(C.red)
    .text('POLITISCHE MORDE 1919–1922', dX, numTop, { characterSpacing: 0.7, lineBreak: false });
  hair(doc, dX, dX + 120, numTop + 8.5, C.line, 0.5);
  const dCols = 30, dPitch = 2.0, dRad = 0.9, dTop = numTop + 12;
  for (let i = 0; i < 354; i++) {
    const dc = i % dCols, dr = Math.floor(i / dCols);
    doc.circle(dX + dc * dPitch + dRad + 0.4, dTop + dr * dPitch + dRad, dRad).fill(C.red);
  }
  const dH = Math.ceil(354 / dCols) * dPitch;
  doc.font(F.num).fontSize(8.6).fillColor(C.ink).text('354', dX + 66, dTop - 1.5, { lineBreak: false });
  doc.font(F.small).fontSize(4.6).fillColor(C.muted).text('von rechts', dX + 67, dTop + 7.4, { lineBreak: false });
  const lY = dTop + dH + 4;
  for (let i = 0; i < 22; i++) doc.circle(dX + i * dPitch + dRad + 0.4, lY + dRad, dRad).fill(C.muted);
  doc.font(F.small).fontSize(5.4).fillColor(C.ink).text('22 von links', dX + 47, lY - 2, { lineBreak: false });
  doc.font(F.small).fontSize(4.6).fillColor(C.muted).text('326 davon ungesühnt', dX, lY + 8.6, { lineBreak: false });

  const bandNote = 'Preise: Deutscher Bundestag (Brot Dez. 1919 / Jan. 1923 / Nov. 1923) · Kurse: Deutsche Bundesbank, Statistisches Reichsamt · Zeitachse schematisch.';
  doc.font('Helvetica').fontSize(4.9).fillColor(C.muted).text(bandNote, aX, numTop + 53, { width: 386, lineGap: 0.8 });
  const noteH = doc.heightOfString(bandNote, { width: 386, lineGap: 0.8 });

  const quote = 'Vier Jahre Krise – die Republik steht noch, aber sie hat zwei Minister und das Vertrauen der Sparer verloren.';
  const quoteY = numTop + 53 + noteH + 8;
  doc.font('Times-Italic').fontSize(9.4).fillColor(C.ink)
    .text(quote, M, quoteY, { width: CW - 112, lineGap: 1 });
  const quoteH = doc.heightOfString(quote, { width: CW - 112, lineGap: 1 });
  drawStamp(doc, W - M - 94, quoteY - 4, 94, 29, -6, 'GEPRÜFT', '15. DEZ. 2026 · QUELLEN');

  const legY = quoteY + quoteH + 9;
  doc.font(F.label).fontSize(5.0).fillColor(C.red)
    .text('BILDER IM PLAKAT', M, legY, { characterSpacing: 1.0, lineBreak: false });
  let lx = M + 76;
  function legendChip(label, fill, txt) {
    doc.font(F.stamp).fontSize(4.8);
    const chW = doc.widthOfString(label) + 8;
    doc.rect(lx, legY - 2, chW, 8.6).fill(fill);
    doc.fillColor('#FFFFFF').text(label, lx, legY - 0.3, { width: chW, align: 'center', lineBreak: false, characterSpacing: 0.5 });
    doc.font('Helvetica').fontSize(5.2).fillColor(C.muted);
    doc.text(txt, lx + chW + 4, legY, { lineBreak: false });
    lx += chW + 8 + doc.widthOfString(txt) + 14;
  }
  legendChip('ARCHIV', C.band, 'zeitgenössische Aufnahme');
  legendChip('KI-BILD', C.red, 'Rekonstruktion, kein Beweis');

  const footY = H - 46;
  hair(doc, M, W - M, footY - 6, C.line, 0.5);
  doc.font('Helvetica').fontSize(5.0).fillColor(C.muted)
    .text('Quellen: Deutscher Bundestag, „Hyperinflation 1923“ · Deutsches Historisches Museum, LeMO · Historisches Lexikon Bayerns · Bundesarchiv (Bild 146-1972-033-17, 183-L40010, 183-R09876, 102-00104, 119-1426, CC BY-SA 3.0 DE) · E. J. Gumbel, „Vier Jahre politischer Mord“ (1922) · KI-Illustration: Freebuff. Alle Links: krisenjahre-1919-1923.onrender.com',
      M, footY, { width: 400, lineGap: 1.1 });
  doc.font(F.small).fontSize(5.0).fillColor(C.muted)
    .text('1 BLATT · S. 36–37, 39', 0, footY, { width: W - M, align: 'right', characterSpacing: 0.7, lineBreak: false });

  console.log('POSTER_HEAD_SIZE=' + headSize);
  console.log('POSTER_CARDS_TOP=' + Math.round(cardsTop));
  console.log('POSTER_CARDS_BOTTOM=' + Math.round(cardsBottom));
  console.log('POSTER_BAND_TOP=' + Math.round(bandTop));
  console.log('POSTER_QUOTE_Y=' + Math.round(quoteY));
  console.log('POSTER_LEGEND_TOP=' + Math.round(legY));
  console.log('POSTER_FOOT_TOP=' + Math.round(footY - 6));
  console.log('POSTER_CONTENT_BOTTOM=' + Math.round(legY + 10));
  console.log('POSTER_CHECK_FIT=' + (legY + 10 < footY - 6 ? 'OK' : 'TIGHT'));
  console.log('POSTER_CHECK_CARDS=' + (cardsBottom < bandTop ? 'OK' : 'OVERLAP'));
}

'''
rx2 = re.compile(r"/\* -+ Seite 1 \*/.*?/\* -+ Main \*/", re.S)
print('REP poster_block count=' + str(len(rx2.findall(js))))
if len(rx2.findall(js)) != 1:
    raise SystemExit('FAIL poster_block')
js = rx2.sub(lambda m: NEW_POSTER + '/* --------------------------------------------------------------------- Main */', js, count=1)
js = rep(js, '  pageOne(doc, imgs);\n  pageTwo(doc, imgs);', '  posterPage(doc, imgs);', 'main_call')

open('build-pdf.js', 'w', encoding='utf-8', newline='').write(js)
print('BUILD_WRITTEN')
print('FERTIG')
