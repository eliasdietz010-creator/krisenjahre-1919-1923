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
    u: 'Offiziere und Freikorps verachten die Republik und fürchten ihre Auflösung; die Reichswehr steht den Putschisten näher als der Regierung.',
    v: 'Kapp erklärt sich am 13.\u00A0März\u00A01920 in Berlin zum Reichskanzler, Lüttwitz wird Reichswehrminister. Die Regierung flieht, der Generalstreik bricht den Putsch.',
    f: 'Nach vier Tagen ist der Putsch zu Ende; es folgt der Ruhraufstand. Kurzfristig stärkt die Abwehr die Republik, dauerhaft bleibt die Rechte eine Gefahr.',
    kern: 'Der Putsch scheitert am Generalstreik, nicht an der Reichswehr.'
  },
  {
    n: '02', d: '1919–1922', t: 'Politische Morde', img: 'rathenau',
    u: 'Rechtsradikale Geheimbünde wie die „Organisation Consul“ führen den Kampf gegen die Demokratie mit Attentaten weiter; Waffen und Netzwerke aus der Kriegszeit bestehen fort.',
    v: 'Attentate auf Matthias Erzberger (26.\u00A0August\u00A01921), Karl Gareis (9.\u00A0Juni\u00A01921) und Walther Rathenau (24.\u00A0Juni\u00A01922); die Täter fliehen oder erhalten milde Strafen.',
    f: 'Republikschutzgesetz 21.\u00A0Juli\u00A01922. Gumbel zählt 354 politische Morde von rechts – die meisten bleiben ungesühnt.',
    kern: 'Der Staat schützt sich mit Gesetzen – die Täter kommen milde davon.'
  },
  {
    n: '03', d: 'AB 11. JANUAR 1923', t: 'Ruhrbesetzung', img: 'ruhr',
    u: 'Das Reich bleibt mit den Reparationen (132 Mrd. Goldmark, Londoner Ultimatum 1921) im Rückstand; Frankreich und Belgien wollen Kohle und Zahlungen erzwingen.',
    v: 'Am 11.\u00A0Januar\u00A01923 besetzen französische und belgische Truppen das Ruhrgebiet. Die Regierung ruft zum passiven Widerstand auf; das Reich bezahlt Streik und Sabotage.',
    f: 'Der Ruhrkampf lähmt die Wirtschaft und wird mit gedrucktem Geld finanziert. Am 26.\u00A0September\u00A01923 bricht die Regierung den Widerstand ab.',
    kern: 'Der Widerstand wird mit der Notenpresse bezahlt – und ruiniert die Mark.'
  },
  {
    n: '04', d: '1923', t: 'Hyperinflation', img: 'geld',
    u: 'Kriegsschulden, Reparationen und der passive Widerstand: Der Staat finanziert sich über immer neue Banknoten statt über Steuern.',
    v: 'Der Dollar steigt von 18.000 Mark (Januar) auf 4,2 Billionen Mark (20.\u00A0November); ein Brot kostet 201 Milliarden Mark. Löhne werden täglich ausgezahlt.',
    f: 'Sparer und Rentner verlieren alles, Schuldner gewinnen. Die Rentenmark (15.\u00A0November, 1 : 1 Billion) beendet die Inflation.',
    kern: 'Wer spart, verliert alles; wer Schulden hat, gewinnt.'
  },
  {
    n: '05', d: '8./9. NOVEMBER 1923', t: 'Hitlerputsch', img: 'putsch',
    u: 'Die NSDAP will die Republik stürzen; die Krise in Bayern und das Vorbild Mussolinis ermutigen Hitler zum Marsch auf Berlin.',
    v: 'Am 8.\u00A0November\u00A01923 ruft Hitler im Bürgerbräukeller die „nationale Revolution“ aus; am 9.\u00A0November stoppt die Polizei den Marsch zur Feldherrnhalle – 16 Putschisten und 4 Polizisten sterben.',
    f: 'NSDAP verboten, Hitler fünf Jahre Festungshaft (nach neun Monaten frei). Danach setzt die Partei auf „Legalität“ und Propaganda.',
    kern: 'Der Putsch scheitert – die NSDAP setzt danach auf Propaganda statt Gewalt.'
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

/* ------------------------------------------------------------------ Seite 1 */
function pageOne(doc, imgs) {
  const log = [];
  doc.rect(0, 0, W, H).fill(C.paper);
  doc.rect(0, 0, W, 6).fill(C.red);

  doc.font(F.label).fontSize(6.8).fillColor(C.red)
    .text('WEIMARER REPUBLIK · KRISENJAHRE', M, 16, { characterSpacing: 1.4, lineBreak: false });
  doc.font(F.small).fontSize(6.6).fillColor(C.muted)
    .text('GESCHICHTE · PLAKAT · 2026', 0, 16.4, { width: W - M, align: 'right', characterSpacing: 1.2, lineBreak: false });
  hair(doc, M, W - M, 29, C.line, 0.6);

  /* Kopf */
  const headSize = fitText(doc, F.head, 'Krisenjahre 1919–1923', CW, 44, 26);
  const wHead = doc.widthOfString('Krisenjahre ');
  doc.font(F.head).fontSize(headSize).fillColor(C.ink)
    .text('Krisenjahre ', M, 33, { lineBreak: false, continued: true });
  doc.fillColor(C.red).text('1919–1923', { lineBreak: false });
  const headH = doc.heightOfString('Krisenjahre', { lineBreak: false });
  const ruleY = 33 + headH + 3;
  hair(doc, M, W - M, ruleY, C.ink, 1.1);

  doc.font('Helvetica').fontSize(8.4).fillColor(C.muted)
    .text('Fünf Krisen brachten die junge Republik an den Rand – jede mit Ursachen, Verlauf und Folgen. '
      + 'Die Krisen sind grob chronologisch geordnet, die roten Pfeile zeigen, wie eine Krise die nächste vorbereitet.',
      M, ruleY + 6, { width: 455, lineGap: 1.8 });

  /* Zeitstrahl */
  const ty = 134;
  const colW = CW / ZEITSTRAHL.length;
  hair(doc, M, W - M, ty, C.ink, 0.8);
  for (let i = 0; i < ZEITSTRAHL.length - 1; i++) {
    arrowRight(doc, M + (i + 1) * colW - 11, ty, 7, C.red, 0.7);
  }
  ZEITSTRAHL.forEach(function (item, i) {
    const cx = M + i * colW + colW / 2;
    doc.save();
    doc.translate(cx, ty);
    doc.rotate(45);
    doc.rect(-2.1, -2.1, 4.2, 4.2).fill(C.red);
    doc.restore();
    doc.font(F.label).fontSize(5).fillColor(C.red)
      .text(item[0], cx - colW / 2 + 3, ty - 9.4, { width: colW - 6, align: 'center', characterSpacing: 0.5, lineBreak: false });
    doc.font('Times-Roman').fontSize(6.9).fillColor(C.ink)
      .text(item[1], cx - colW / 2 + 3, ty + 5.2, { width: colW - 6, align: 'center' });
  });

  /* Matrix */
  let y = 166;
  hair(doc, M, W - M, y, C.line, 0.5);
  y += 5;
  doc.font(F.label).fontSize(6.2).fillColor(C.red)
    .text('DIE FÜNF KRISEN', M, y, { characterSpacing: 1.5, lineBreak: false });
  doc.font(F.small).fontSize(5.4).fillColor(C.muted)
    .text('PFEILE = WIE EINE KRISE DIE NÄCHSTE VORBEREITET', 0, y + 0.6,
      { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });
  y += 12;

  const gap = 8, cw = 132;
  const xU = M + 104, xV = xU + cw + gap, xF = xV + cw + gap;
  const xPhoto = M, wPhoto = 96, hPhoto = 44;
  const xText = xU, wText = xF + cw - xU;

  doc.font(F.label).fontSize(5.5).fillColor(C.red);
  doc.text('KRISE', xPhoto, y, { characterSpacing: 1, lineBreak: false });
  doc.text('URSACHEN', xU, y, { characterSpacing: 1, lineBreak: false });
  doc.text('VERLAUF', xV, y, { characterSpacing: 1, lineBreak: false });
  doc.text('FOLGEN', xF, y, { characterSpacing: 1, lineBreak: false });
  y += 8;
  hair(doc, M, W - M, y - 1, C.ink, 0.7);
  y += 4;

  const angles = [-0.7, 0.6, -0.5, 0.8, -0.6];

  KRISEN.forEach(function (c, idx) {
    const b = BILDER[c.img];
    if (idx > 0) hair(doc, xPhoto, W - M, y - 5.5, C.line, 0.4);
    photoPlate(doc, imgs[c.img], xPhoto, y, wPhoto, hPhoto, angles[idx], b && b.kind === 'ARCHIV' ? 'ARCHIV' : 'KI', b ? b.anchor : 0.5);

    const nameStr = c.t.toUpperCase();
    doc.font(F.row).fontSize(11.2).fillColor(C.ink)
      .text(nameStr, xPhoto, y + hPhoto + 3.4, { width: wPhoto + 8, characterSpacing: 0.2, lineBreak: false });
    const nameH = doc.heightOfString(nameStr, { width: wPhoto + 8, lineBreak: false });
    const dateStr = c.n + ' · ' + c.d;
    doc.font(F.label).fontSize(5.3).fillColor(C.red)
      .text(dateStr, xPhoto, y + hPhoto + 4 + nameH + 1.5, { width: wPhoto, characterSpacing: 0.4 });
    const dateH = doc.heightOfString(dateStr, { width: wPhoto, characterSpacing: 0.4 });

    const parts = [['URSACHEN', c.u, xU], ['VERLAUF', c.v, xV], ['FOLGEN', c.f, xF]];
    let maxH = 0;
    parts.forEach(function (p) {
      doc.font('Helvetica').fontSize(7.1).fillColor(C.ink);
      const h = doc.heightOfString(p[1], { width: cw, lineGap: 1.2 });
      doc.text(p[1], p[2], y, { width: cw, lineGap: 1.2 });
      if (h > maxH) maxH = h;
    });

    arrowRight(doc, xText, y + maxH + 7.4, 9, C.red, 0.6);
    doc.font('Times-Italic').fontSize(7.5).fillColor(C.red)
      .text(c.kern, xText + 13, y + maxH + 4, { width: wText - 13, lineGap: 0.8 });
    const kernH = doc.heightOfString(c.kern, { width: wText - 13, lineGap: 0.8 });

    const textH = maxH + 4 + kernH;
    const leftH = hPhoto + 4 + nameH + 1.5 + dateH;
    const rowH = Math.max(leftH, textH) + 8;
    log.push('ROW' + c.n + ' textH=' + Math.round(textH) + ' leftH=' + Math.round(leftH) + ' rowH=' + Math.round(rowH));
    y += rowH;

    if (idx < LINKS.length) {
      doc.save();
      doc.font('Times-Italic').fontSize(6.5).fillColor(C.red)
        .text(LINKS[idx], xText, y - 6, { width: wText, lineBreak: false });
      doc.restore();
      y += 11;
    }
  });

  const matrixBottom = y;
  hair(doc, M, W - M, matrixBottom - 2, C.ink, 0.7);

  /* Zahlenband */
  let by = matrixBottom + 10;
  tornBand(doc, M, by, CW, 15, 4711, C.band, 'DER ABSTURZ IN ZAHLEN', 'ALLE WERTE GEPRÜFT · BROT LOGARITHMISCH');

  /* Drei Schaubilder: Balken, Kurve, Punkte */
  const numTop = by + 24;

  // A - Brotpreis, logarithmische Balken
  const aX = M, aW = 176;
  doc.font(F.label).fontSize(5.5).fillColor(C.red)
    .text('BROT (BERLIN)', aX, numTop, { characterSpacing: 0.9, lineBreak: false });
  doc.font(F.small).fontSize(4.6).fillColor(C.muted)
    .text('LOG-SKALA', 0, numTop + 0.7, { width: aX + aW, align: 'right', characterSpacing: 0.8, lineBreak: false });
  hair(doc, aX, aX + aW, numTop + 8.5, C.line, 0.5);
  const aLogMin = Math.log10(0.1), aLogMax = Math.log10(201e9);
  const brotRows = [
    ['Dez. 1919', '0,80 Mark', 0.8],
    ['Januar 1923', '250 Mark', 250],
    ['20. Nov. 1923', '201 Mrd.', 201e9]
  ];
  brotRows.forEach(function (r, i) {
    const ry = numTop + 12.5 + i * 11;
    doc.font(F.small).fontSize(6.2).fillColor(C.ink).text(r[0], aX, ry, { width: 54, lineBreak: false });
    doc.font(F.num).fontSize(6.8).fillColor(C.ink).text(r[1], aX + 56, ry - 0.2, { width: 58, lineBreak: false });
    doc.rect(aX + 116, ry + 1.2, 58, 3.2).fill('#DCD0B6');
    const bw = Math.max(1.2, 58 * (Math.log10(r[2]) - aLogMin) / (aLogMax - aLogMin));
    doc.rect(aX + 116, ry + 1.2, bw, 3.2).fill(C.red);
  });

  // B - Dollarkurs als Kurve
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

  // C - Mordstatistik als Punktraster
  const dX = M + 400, dW = CW - 400;
  doc.font(F.label).fontSize(5.5).fillColor(C.red)
    .text('POLITISCHE MORDE 1919–1922', dX, numTop, { characterSpacing: 0.7, lineBreak: false });
  hair(doc, dX, dX + dW, numTop + 8.5, C.line, 0.5);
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

  const bandBottom = Math.max(numTop + 54, numTop + 60) + 6;
  doc.font('Times-Italic').fontSize(9.6).fillColor(C.ink)
    .text('Vier Jahre Krise – die Republik steht noch, aber sie hat zwei Minister und das Vertrauen der Sparer verloren.',
      M, bandBottom + 6, { width: CW, lineGap: 1 });

  /* Fuß */
  const footY = H - 46;
  hair(doc, M, W - M, footY - 6, C.line, 0.5);
  doc.font('Helvetica').fontSize(5.2).fillColor(C.muted)
    .text('Quellen: Deutscher Bundestag, „Hyperinflation 1923“ · Deutsches Historisches Museum, LeMO · Historisches Lexikon Bayerns · Bundesarchiv (Bild 146-1972-033-17, 183-L40010, 183-R09876, 102-00104, 119-1426, CC BY-SA 3.0 DE) · E. J. Gumbel, „Vier Jahre politischer Mord“ (1922). Alle Links: krisenjahre-1919-1923.onrender.com',
      M, footY, { width: 318, lineGap: 1.1 });
  doc.font(F.small).fontSize(5.4).fillColor(C.muted)
    .text('BILDER: ARCHIV + KI · NACHWEIS SEITE 2', 0, footY, { width: W - M, align: 'right', characterSpacing: 0.8, lineGap: 1.1 });

  const contentBottom = bandBottom + 20;
  console.log('PAGE1_HEAD_SIZE=' + headSize);
  console.log('PAGE1_MATRIX_BOTTOM=' + Math.round(matrixBottom));
  console.log('PAGE1_BAND_BOTTOM=' + Math.round(bandBottom));
  console.log('PAGE1_CONTENT_BOTTOM=' + Math.round(contentBottom));
  console.log('PAGE1_FOOT_TOP=' + Math.round(footY - 6));
  console.log('PAGE1_CHECK_FIT=' + (contentBottom < footY - 10 ? 'OK' : 'TIGHT'));
  console.log(log.join('\n'));
}

/* ------------------------------------------------------------------ Seite 2 */
function drawClipping(doc, buf, x, y, w, h, deg, seed, meta, opt) {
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

function pageTwo(doc, imgs) {
  doc.addPage();
  doc.rect(0, 0, W, H).fill(C.paper);
  doc.rect(0, 0, W, 6).fill(C.red);

  doc.font(F.label).fontSize(6.8).fillColor(C.red)
    .text('FORTSETZUNG VON SEITE 1', M, 16, { characterSpacing: 1.4, lineBreak: false });
  doc.font(F.small).fontSize(6.6).fillColor(C.muted)
    .text('DIE KRISEN IM BILD · 1919–1923', 0, 16.4, { width: W - M, align: 'right', characterSpacing: 1.2, lineBreak: false });
  hair(doc, M, W - M, 29, C.line, 0.6);

  const tSize = fitText(doc, F.head, 'Die Krisen im Bild', 320, 32, 20);
  doc.font(F.head).fontSize(tSize).fillColor(C.ink).text('Die Krisen im Bild', M, 36, { lineBreak: false });
  doc.font('Helvetica').fontSize(7.6).fillColor(C.muted)
    .text('Vier Archivfotos aus dem Bundesarchiv und eine KI-Illustration – als gealterte, abgenutzte Zeitungsausschnitte aufs Papier gelegt. '
      + 'Die Zeichen im Bild sind unten erklärt.', M, 76, { width: 470, lineGap: 1.6 });
  hair(doc, M, W - M, 100, C.ink, 0.9);

  drawStamp(doc, 452, 40, 92, 29, -7, 'GEPRÜFT', '8. DEZ. 2026 · QUELLEN');

  const clippings = [
    { n: '01', t: 'Kapp-Putsch', d: 'MÄRZ 1920', img: 'kapp', kind: 'ARCHIV',
      c: 'Panzerwagen der Putschisten in Berlin, März 1920.',
      credit: 'Bundesarchiv, Bild 146-1972-033-17 (Otto Haeckel)' },
    { n: '02', t: 'Politische Morde', d: '1919–1922', img: 'kiMorde', kind: 'KI',
      c: 'Rekonstruktion eines Attentats: Schüsse auf offener Straße, Berlin 1922.',
      credit: 'KI-Illustration (Freebuff, 2026)' },
    { n: '03', t: 'Ruhrbesetzung', d: 'AB 1923', img: 'ruhr', kind: 'ARCHIV',
      c: 'Französische Besatzungssoldaten im Ruhrgebiet, 1923.',
      credit: 'Bundesarchiv, Bild 183-R09876' },
    { n: '04', t: 'Hyperinflation', d: '1923', img: 'geld', kind: 'ARCHIV',
      c: 'Tapezieren mit Geldscheinen: Die Mark ist kein Zahlungsmittel mehr.',
      credit: 'Bundesarchiv, Bild 102-00104 (Georg Pahl)' }
  ];

  const cw = 236, ch = 178, gapX = 45, pitch = 194, gridTop = 116;
  const angles = [-1.1, 0.9, 0.7, -1.2];
  let maxBottom = 0, maxRight = 0;

  clippings.forEach(function (meta, i) {
    const col = i % 2, row = Math.floor(i / 2);
    const bx = M + col * (cw + gapX);
    const by = gridTop + row * pitch;
    drawClipping(doc, imgs[meta.img], bx, by, cw, ch, angles[i], 1000 + i * 137, meta);
    const a = Math.abs(angles[i]) * Math.PI / 180;
    const hw = (cw / 2) * Math.cos(a) + (ch / 2) * Math.sin(a);
    const hh = (cw / 2) * Math.sin(a) + (ch / 2) * Math.cos(a);
    const cx = bx + cw / 2, cy = by + ch / 2;
    if (cy - hh < 100) console.log('PAGE2_WARN_TOP_' + meta.n + '=' + Math.round(cy - hh));
    if (cy + hh > maxBottom) maxBottom = cy + hh;
    if (cx + hw > maxRight) maxRight = cx + hw;
  });

  const wideY = gridTop + 2 * pitch - 8;
  const wideH = 170;
  const wideMeta = {
    n: '05', t: 'Hitlerputsch', d: '8./9. NOVEMBER 1923', img: 'putsch', kind: 'ARCHIV', big: true,
    c: 'Odeonsplatz in München: Nach dem Zusammenstoß am 9.\u00A0November\u00A01923. Die gedruckte Zeile im Bild gehört zum historischen Abdruck.',
    credit: 'Bundesarchiv, Bild 119-1426'
  };
  drawClipping(doc, imgs.putsch, M, wideY, CW, wideH, -0.5, 2777, wideMeta, { photoH: 88, padTop: 8 });
  maxBottom = Math.max(maxBottom, wideY + wideH + 3);

  // Legende der Bildzeichen (der frühere Quellenkritik-Kasten ist entfernt)
  const legY = maxBottom + 24;
  doc.font(F.label).fontSize(5.2).fillColor(C.red)
    .text('ZEICHEN IM BILD', M, legY, { characterSpacing: 1.1, lineBreak: false });
  let lx = M + 74;
  function legendChip(label, fill, txt) {
    doc.font(F.stamp).fontSize(4.8);
    const chW = doc.widthOfString(label) + 8;
    doc.rect(lx, legY - 2, chW, 8.6).fill(fill);
    doc.fillColor('#FFFFFF');
    doc.text(label, lx, legY - 0.3, { width: chW, align: 'center', lineBreak: false, characterSpacing: 0.5 });
    doc.font('Helvetica').fontSize(5.2).fillColor(C.muted);
    doc.text(txt, lx + chW + 4, legY, { lineBreak: false });
    lx += chW + 8 + doc.widthOfString(txt) + 14;
  }
  legendChip('ARCHIV', C.band, 'zeitgenössische Aufnahme');
  legendChip('KI-BILD', C.red, 'Rekonstruktion, kein Beweis');
  legendChip('BILDTEXT 1933', '#6B6252', 'gehört zum historischen Abdruck');

  const footY = H - 46;
  hair(doc, M, W - M, footY - 6, C.line, 0.5);
  doc.font('Helvetica').fontSize(5.1).fillColor(C.muted)
    .text('Bildnachweis: Bundesarchiv, Bild 146-1972-033-17 (Otto Haeckel) · Bild 183-R09876 · Bild 102-00104 (Georg Pahl) · Bild 119-1426 – alle CC BY-SA 3.0 DE (creativecommons.org/licenses/by-sa/3.0/de/), beschnitten und als Ausschnitte montiert. KI-Illustration: Freebuff, 8. Dezember 2026.',
      M, footY, { width: 430, lineGap: 1.1 });
  doc.font(F.small).fontSize(5.4).fillColor(C.muted)
    .text('SEITE 2 · BILDER', 0, footY, { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });

  console.log('PAGE2_CLIP_MAX_BOTTOM=' + Math.round(maxBottom));
  console.log('PAGE2_CLIP_MAX_RIGHT=' + Math.round(maxRight));
  console.log('PAGE2_WIDE_TOP=' + Math.round(wideY) + ' BOTTOM=' + Math.round(wideY + wideH));
  console.log('PAGE2_LEGEND_TOP=' + Math.round(legY));
  console.log('PAGE2_FOOT_TOP=' + Math.round(footY - 6));
  console.log('PAGE2_CHECK_LEGEND_FOOTER=' + (legY + 10 < footY - 6 ? 'OK' : 'OVERLAP'));
  console.log('PAGE2_CHECK_RIGHT_MARGIN=' + (maxRight <= W - M + 2 ? 'OK' : 'OVERFLOW'));
  console.log('PAGE2_CHECK_GAP=' + Math.round(footY - 6 - (legY + 10)));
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
  pageOne(doc, imgs);
  pageTwo(doc, imgs);
  const range = doc.bufferedPageRange();
  console.log('PDF_PAGES=' + range.count);
  doc.end();
}

main().catch(function (e) { console.log('BUILD_ERROR ' + e.message); process.exit(1); });
