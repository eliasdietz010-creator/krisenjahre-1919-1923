const PDFDocument = require('pdfkit');
const fs = require('fs');
const path = require('path');

const W = 595.28, H = 841.89, M = 34;
const CW = W - 2 * M;

const C = {
  paper: '#F4EEE1', paper2: '#FFFCF3', ink: '#191410', red: '#8F1F18',
  muted: '#5B5347', line: '#C8BBA1', band: '#1B1611', tint: '#EDE4D1',
  imgBg: '#DFD3B9', soft: '#E3D8C0'
};

const UA = 'KrisenjahreSchulprojekt/1.0 (Schulprojekt Geschichte)';

/* ------------------------------------------------------------------ Schriften */
const FS = 'https://cdn.jsdelivr.net/npm/@fontsource';
const FONT_FILES = {
  abril: { file: 'abril.woff', url: FS + '/abril-fatface@5.2.5/files/abril-fatface-latin-400-normal.woff' },
  oswald4: { file: 'oswald400.woff', url: FS + '/oswald@5.2.5/files/oswald-latin-400-normal.woff' },
  oswald5: { file: 'oswald500.woff', url: FS + '/oswald@5.2.5/files/oswald-latin-500-normal.woff' },
  oswald6: { file: 'oswald600.woff', url: FS + '/oswald@5.2.5/files/oswald-latin-600-normal.woff' }
};

// Fallback bleiben die PDF-Standardschriften, falls ein Font nicht lädt.
const F = {
  head: 'Times-Bold', name: 'Times-Bold', label: 'Helvetica-Bold',
  num: 'Helvetica-Bold', small: 'Helvetica', stamp: 'Helvetica-Bold',
  row: 'Helvetica-Bold'
};

async function loadFonts(doc) {
  const ok = {};
  for (const key of Object.keys(FONT_FILES)) {
    const f = FONT_FILES[key];
    let buf = null;
    try {
      const p = path.join(__dirname, 'fonts', f.file);
      if (fs.existsSync(p)) buf = fs.readFileSync(p);
    } catch (e) { /* URL versuchen */ }
    if (!buf) {
      try {
        const r = await fetch(f.url, { headers: { 'User-Agent': UA } });
        if (r.ok) buf = Buffer.from(await r.arrayBuffer());
      } catch (e) { /* egal */ }
    }
    if (!buf) { console.log('FONT_FAIL ' + key); continue; }
    try {
      doc.registerFont('F' + key, buf);
      ok[key] = true;
      console.log('FONT_OK ' + key + ' ' + buf.length);
    } catch (e) {
      console.log('FONT_FAIL ' + key + ' ' + e.message);
    }
  }
  if (ok.abril) { F.head = 'Fabril'; F.name = 'Fabril'; }
  if (ok.oswald4) F.small = 'Foswald4';
  if (ok.oswald5) F.label = 'Foswald5';
  if (ok.oswald6) { F.num = 'Foswald6'; F.stamp = 'Foswald6'; F.row = 'Foswald6'; }
  console.log('FONTS_OK=' + Object.keys(ok).length + '/' + Object.keys(FONT_FILES).length);
}

function fitText(doc, font, str, maxW, start, min) {
  let s = start;
  doc.font(font).fontSize(s);
  while (s > min && doc.widthOfString(str) > maxW) {
    s = Math.round((s - 0.25) * 100) / 100;
    doc.font(font).fontSize(s);
  }
  return s;
}

/* ------------------------------------------------------------------ Bilder */
const BILDER = {
  kapp: {
    file: 'kapp.jpg',
    url: 'https://upload.wikimedia.org/wikipedia/commons/1/13/Bundesarchiv_Bild_146-1972-033-17%2C_Kapp-Putsch%2C_Panzerfahrzeug%2C_Berlin.jpg',
    kind: 'ARCHIV', credit: 'Bundesarchiv, Bild 146-1972-033-17 (Otto Haeckel)',
    url2: 'https://commons.wikimedia.org/wiki/Special:FilePath/' + encodeURIComponent('Bundesarchiv Bild 146-1972-033-17, Kapp-Putsch, Panzerfahrzeug, Berlin.jpg') + '?width=900'
  },
  rathenau: {
    file: 'morde.jpg',
    url: 'https://upload.wikimedia.org/wikipedia/commons/2/22/Bundesarchiv_Bild_183-L40010%2C_Walter_Rathenau.jpg',
    kind: 'ARCHIV', credit: 'Bundesarchiv, Bild 183-L40010', anchor: 0.02,
    url2: 'https://commons.wikimedia.org/wiki/Special:FilePath/' + encodeURIComponent('Bundesarchiv Bild 183-L40010, Walter Rathenau.jpg') + '?width=900'
  },
  ruhr: {
    file: 'ruhr.jpg',
    url: 'https://upload.wikimedia.org/wikipedia/commons/4/4a/Bundesarchiv_Bild_183-R09876%2C_Ruhrbesetzung.jpg',
    kind: 'ARCHIV', credit: 'Bundesarchiv, Bild 183-R09876',
    url2: 'https://commons.wikimedia.org/wiki/Special:FilePath/' + encodeURIComponent('Bundesarchiv Bild 183-R09876, Ruhrbesetzung.jpg') + '?width=900'
  },
  geld: {
    file: 'inflation.jpg',
    url: 'https://upload.wikimedia.org/wikipedia/commons/f/ff/Bundesarchiv_Bild_102-00104%2C_Inflation%2C_Tapezieren_mit_Geldscheinen.jpg',
    kind: 'ARCHIV', credit: 'Bundesarchiv, Bild 102-00104 (Georg Pahl)', anchor: 0.42,
    url2: 'https://commons.wikimedia.org/wiki/Special:FilePath/' + encodeURIComponent('Bundesarchiv Bild 102-00104, Inflation, Tapezieren mit Geldscheinen.jpg') + '?width=900'
  },
  putsch: {
    file: 'putsch.jpg',
    url: 'https://upload.wikimedia.org/wikipedia/commons/8/89/Bundesarchiv_Bild_119-1426%2C_Hitler-Putsch%2C_M%C3%BCnchen%2C_Odeonsplatz.jpg',
    kind: 'ARCHIV', credit: 'Bundesarchiv, Bild 119-1426',
    url2: 'https://commons.wikimedia.org/wiki/Special:FilePath/' + encodeURIComponent('Bundesarchiv Bild 119-1426, Hitler-Putsch, München, Odeonsplatz.jpg') + '?width=900'
  },
  kiMorde: {
    file: 'ki_morde.jpg',
    url: 'https://www.codebuff.com/api/v1/generate-image/dd53aa1e-2fc8-446f-80c8-0114f5be73aa.jpg',
    kind: 'KI', credit: 'KI-Illustration (Freebuff, 2026)'
  }
};

async function loadOne(key) {
  const b = BILDER[key];
  if (!b) return null;
  if (b.file) {
    const p = path.join(__dirname, 'bilder', b.file);
    try {
      if (fs.existsSync(p)) {
        const buf = fs.readFileSync(p);
        if (buf.length > 800) { console.log('IMAGE_LOCAL ' + key + ' ' + buf.length); return buf; }
      }
    } catch (e) { /* URL versuchen */ }
  }
  const sources = [b.url, b.url2].filter(Boolean);
  for (const src of sources) {
    for (let attempt = 0; attempt < 3; attempt++) {
      try {
        const r = await fetch(src, { headers: { 'User-Agent': UA } });
        if (!r.ok) throw new Error('HTTP ' + r.status);
        const buf = Buffer.from(await r.arrayBuffer());
        if (buf.length < 800) throw new Error('zu klein');
        console.log('IMAGE_URL ' + key + ' ' + buf.length);
        return buf;
      } catch (e) {
        console.log('IMAGE_RETRY ' + key + ' ' + e.message);
        await new Promise(function (res) { setTimeout(res, 350 * (attempt + 1)); });
      }
    }
  }
  console.log('IMAGE_FAIL ' + key);
  return null;
}

async function loadImages() {
  const out = {};
  for (const key of Object.keys(BILDER)) out[key] = await loadOne(key);
  console.log('IMAGES_OK=' + Object.keys(out).filter(function (k) { return !!out[k]; }).length + '/' + Object.keys(BILDER).length);
  return out;
}

/* --------------------------------------------------------------- Geometrie */
function mulberry32(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

// Gerissene Papierkante: unregelmäßige Schritte, tiefe Einrisse, feine Wackler.
function tornPath(w, h, seed) {
  const rnd = mulberry32(seed);
  const pts = [];

  function edge(x1, y1, x2, y2, ox, oy) {
    const len = Math.hypot(x2 - x1, y2 - y1);
    const n = Math.max(4, Math.round(len / 5.4));
    for (let i = 0; i <= n; i++) {
      if (i === 0 && pts.length) continue;
      const t = i / n;
      let amp = rnd() * 6.0 - 1.6;
      if (rnd() < 0.2) amp += 3.2 + rnd() * 5.6;
      if (i === 0 || i === n) amp = 0;
      pts.push([x1 + (x2 - x1) * t + ox * amp, y1 + (y2 - y1) * t + oy * amp]);
    }
  }

  edge(0, 0, w, 0, 0, -1);
  edge(w, 0, w, h, 1, 0);
  edge(w, h, 0, h, 0, 1);
  edge(0, h, 0, 0, -1, 0);
  return pts;
}

function tracePath(doc, pts) {
  doc.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) doc.lineTo(pts[i][0], pts[i][1]);
  doc.closePath();
}

function drawCover(doc, buf, x, y, w, h, anchorY) {
  const img = doc.openImage(buf);
  const s = Math.max(w / img.width, h / img.height);
  const dw = img.width * s, dh = img.height * s;
  const ay = anchorY === undefined ? 0.5 : anchorY;
  doc.save();
  doc.rect(x, y, w, h).clip();
  doc.image(buf, x + (w - dw) / 2, y + (h - dh) * ay, { width: dw, height: dh });
  doc.restore();
}

function missingFrame(doc, x, y, w, h) {
  doc.rect(x, y, w, h).fill(C.imgBg);
  doc.rect(x, y, w, h).lineWidth(0.5).strokeColor(C.line).stroke();
  doc.font('Helvetica').fontSize(5).fillColor(C.muted)
    .text('BILD NICHT GELADEN', x, y + h / 2 - 3, { width: w, align: 'center', lineBreak: false });
}

// Eingeklebtes Foto: weißer Rand, weicher Schatten, leichte Drehung.
function photoPlate(doc, buf, x, y, w, h, deg, label, anchorY) {
  const pad = 1.7;
  doc.save();
  doc.translate(x + w / 2, y + h / 2);
  doc.rotate(deg || 0);
  doc.save();
  doc.rect(-w / 2 + 1.7, -h / 2 + 2.3, w, h).fillOpacity(0.15).fill('#241E17');
  doc.restore();
  doc.rect(-w / 2, -h / 2, w, h).fill('#FFFFFF');
  if (buf) drawCover(doc, buf, -w / 2 + pad, -h / 2 + pad, w - 2 * pad, h - 2 * pad, anchorY);
  else missingFrame(doc, -w / 2 + pad, -h / 2 + pad, w - 2 * pad, h - 2 * pad);
  doc.rect(-w / 2, -h / 2, w, h).lineWidth(0.35).strokeColor('#B9AD94').stroke();
  if (label) {
    doc.font(F.stamp).fontSize(4.6).fillColor('#FFFFFF');
    const tw = doc.widthOfString(label) + 7;
    doc.rect(-w / 2 + 3, -h / 2 + 3, tw, 7.4).fillOpacity(0.82).fill(C.band);
    doc.fillOpacity(1).text(label, -w / 2 + 3, -h / 2 + 3.4, { width: tw, align: 'center', lineBreak: false, characterSpacing: 0.5 });
  }
  doc.restore();
}

// Gerissenes dunkles Band als Abschnittstrenner.
function tornBand(doc, x, y, w, h, seed, fill, label, right) {
  const rnd = mulberry32(seed);
  const pts = [];
  const n = Math.max(8, Math.round(w / 11));
  let i;
  for (i = 0; i <= n; i++) {
    const t = i / n;
    const j = Math.max(-2.4, Math.min(2.4, rnd() * 5.4 - 2.1));
    pts.push([x + w * t, y + (i === 0 || i === n ? 0 : j)]);
  }
  for (i = 0; i <= 2; i++) pts.push([x + w + (rnd() * 2.6 - 0.4), y + h * i / 2]);
  for (i = n; i >= 0; i--) {
    const t = i / n;
    const j = Math.max(-2.4, Math.min(2.4, rnd() * 5.4 - 2.1));
    pts.push([x + w * t, y + h + (i === 0 || i === n ? 0 : j)]);
  }
  for (i = 1; i <= 2; i++) pts.push([x - (rnd() * 2.6 - 0.4), y + h - h * i / 2]);

  doc.save();
  doc.save();
  doc.translate(1.6, 2.2);
  tracePath(doc, pts);
  doc.fillOpacity(0.13).fill('#241E17');
  doc.restore();

  tracePath(doc, pts);
  doc.fill(fill);

  doc.save();
  tracePath(doc, pts);
  doc.clip();
  if (label) doc.font(F.label).fontSize(6.4).fillColor(C.paper)
    .text(label, x + 11, y + h / 2 - 2.9, { characterSpacing: 1.5, lineBreak: false });
  if (right) doc.font(F.small).fontSize(5.6).fillColor('#E8DFCB')
    .text(right, x, y + h / 2 - 2.8, { width: w - 11, align: 'right', characterSpacing: 0.9, lineBreak: false });
  doc.restore();
  doc.restore();
}

function arrowRight(doc, x, y, len, color, lw) {
  doc.save();
  doc.lineWidth(lw || 0.7).strokeColor(color);
  doc.moveTo(x, y).lineTo(x + len - 3.4, y).stroke();
  doc.polygon([x + len, y], [x + len - 4.6, y - 2.1], [x + len - 4.6, y + 2.1]).fill(color);
  doc.restore();
}

function hair(doc, x1, x2, y, color, lw) {
  doc.moveTo(x1, y).lineTo(x2, y).lineWidth(lw || 0.5).strokeColor(color).stroke();
}

// Gummistempel: „geprüft“.
function drawStamp(doc, x, y, w, h, deg, line1, line2) {
  doc.save();
  doc.translate(x + w / 2, y + h / 2);
  doc.rotate(deg);
  doc.fillOpacity(0.9);
  doc.lineWidth(1.5).strokeColor(C.red).rect(-w / 2, -h / 2, w, h).stroke();
  doc.lineWidth(0.5).rect(-w / 2 + 2.4, -h / 2 + 2.4, w - 4.8, h - 4.8).stroke();
  doc.font(F.stamp).fontSize(9.4).fillColor(C.red)
    .text(line1, -w / 2, -h / 2 + 5.2, { width: w, align: 'center', characterSpacing: 1.4, lineBreak: false });
  doc.font(F.small).fontSize(4.9).fillColor(C.red)
    .text(line2, -w / 2, -h / 2 + 17, { width: w, align: 'center', characterSpacing: 1.1, lineBreak: false });
  doc.fillOpacity(1);
  doc.restore();
}

/* ------------------------------------------------------------- Seiteninhalt */
const KRISEN = [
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

const LINKS = [
  'Die Freikorps bleiben bewaffnet – und morden weiter.',
  'Die Reparationen bleiben offen – Frankreich greift zu.',
  'Der Staat druckt immer mehr Geld – die Preise laufen davon.',
  'Die Krise macht radikale Lösungen mehrheitsfähig.'
];

const ZEITSTRAHL = [
  ['11. AUGUST 1919', 'Weimarer Verfassung'],
  ['13. MÄRZ 1920', 'Kapp-Putsch'],
  ['26. AUGUST 1921', 'Mord an Erzberger'],
  ['24. JUNI 1922', 'Mord an Rathenau'],
  ['11. JANUAR 1923', 'Ruhrbesetzung'],
  ['8./9. NOV. 1923', 'Hitlerputsch']
];

/* --------------------------------------------------------------- Plakat */
function measureCard(doc, c, idx, w, opts) {
  opts = opts || {};
  const wide = !!opts.wide;
  const p = 8;
  const photoW = wide ? 164 : 84;
  const photoH = wide ? 80 : 61;
  const photoRight = !wide && (idx === 1 || idx === 3);
  const txOff = photoRight ? p : p + photoW + 10;
  const tw = w - 2 * p - photoW - 10;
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
  const gapX = m.photoRight ? photoX - (tx + tw) : tx - (photoX + m.photoW);
  console.log('CARD' + c.n + ' TEXT_GAP=' + Math.round(gapX) + ' TW=' + Math.round(tw) + ' TEXT_BOTTOM_OK=' + (ty <= y + h - p ? 'OK' : 'OVER'));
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

/* --------------------------------------------------------------------- Main */
async function main() {
  const doc = new PDFDocument({
    size: 'A4', margin: 0, bufferPages: true,
    info: {
      Title: 'Krisenjahre 1919–1923 – Plakat',
      Author: 'Geschichte · Schulprojekt',
      Subject: 'Ursachen, Verlauf und Folgen der Krisenjahre der Weimarer Republik'
    }
  });
  doc.pipe(fs.createWriteStream('plakat.pdf'));
  await loadFonts(doc);
  const imgs = await loadImages();
  posterPage(doc, imgs);
  const range = doc.bufferedPageRange();
  console.log('PDF_PAGES=' + range.count);
  doc.end();
}

main().catch(function (e) { console.log('BUILD_ERROR ' + e.message); process.exit(1); });
