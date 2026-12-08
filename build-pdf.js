const PDFDocument = require('pdfkit');
const fs = require('fs');

const W = 595.28, H = 841.89, M = 34;
const C = {
  paper: '#F4EEE1', ink: '#191410', red: '#8F1F18', muted: '#5B5347',
  line: '#C8BBA1', band: '#1B1611'
};

const IMAGES = [
  { url: 'https://www.codebuff.com/api/v1/generate-image/82177d55-c882-4ad5-b0b6-d2d6fe1a6270.jpg',
    n: '01', t: 'Kapp-Putsch', d: '13.–17. MÄRZ 1920',
    c: 'Berlin, März 1920: Putschisten und Generalstreik – die Republik steht still.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/68b87661-0f8c-4a6d-af50-e524c85570e3.jpg',
    n: '02', t: 'Politische Morde', d: '1921–1922',
    c: 'Attentate auf Erzberger (1921) und Rathenau (1922): Terror von rechts.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/397dda70-d941-4674-b6af-17ded91ac44b.jpg',
    n: '03', t: 'Ruhrbesetzung', d: 'AB 11. JANUAR 1923',
    c: 'Französische und belgische Truppen besetzen ab Januar 1923 das Ruhrgebiet.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/77529e27-79b3-4056-a60e-69a7de81e937.jpg',
    n: '04', t: 'Hyperinflation', d: '1923',
    c: 'Geld wird wertlos: Im Herbst 1923 tapeziert man mit Banknoten.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/0e5557c9-c3c3-4f55-9559-eac0be78bd01.jpg',
    n: '05', t: 'Hitlerputsch', d: '8./9. NOVEMBER 1923',
    c: 'München, 9. November 1923: Der Marsch zur Feldherrnhalle wird gestoppt.' }
];

async function loadImages() {
  let ok = 0;
  const out = [];
  for (const img of IMAGES) {
    let buf = null;
    try {
      const r = await fetch(img.url);
      if (!r.ok) throw new Error('HTTP ' + r.status);
      buf = Buffer.from(await r.arrayBuffer());
      ok++;
    } catch (e) {
      console.log('IMAGE_FAIL ' + img.n + ' ' + e.message);
    }
    out.push(buf);
  }
  console.log('IMAGES_OK=' + ok);
  return out;
}

function pageOne(doc) {
  doc.rect(0, 0, W, H).fill(C.paper);
  doc.rect(0, 0, W, 6).fill(C.red);

  doc.font('Helvetica-Bold').fontSize(6.6).fillColor(C.red)
    .text('WEIMARER REPUBLIK · KRISENJAHRE', M, 18, { characterSpacing: 1, lineBreak: false });
  doc.font('Helvetica').fontSize(6.6).fillColor(C.muted)
    .text('GESCHICHTE · PLAKAT', 0, 18, { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });
  doc.moveTo(M, 31).lineTo(W - M, 31).lineWidth(0.6).strokeColor(C.line).stroke();

  let y = 40;
  doc.font('Times-Bold').fontSize(80).fillColor(C.ink).text('Krisenjahre', M, y, { lineBreak: false });
  y += 76;
  doc.font('Times-Bold').fontSize(80).fillColor(C.red).text('1919–1923', M, y, { lineBreak: false });
  y += 86;

  doc.font('Helvetica').fontSize(10.6).fillColor(C.muted)
    .text('Fünf Krisen, die die junge Republik an den Rand brachten – jede mit ihren Ursachen, ihrem Verlauf und ihren Folgen. Die Reihenfolge folgt der Chronologie.', M, y, { width: 470, lineGap: 2.5 });
  y += 42;

  const tl = [
    ['11. AUGUST 1919', 'Weimarer Verfassung'],
    ['13. MÄRZ 1920', 'Kapp-Putsch'],
    ['26. AUGUST 1921', 'Mord an Erzberger'],
    ['24. JUNI 1922', 'Mord an Rathenau'],
    ['11. JANUAR 1923', 'Ruhrbesetzung'],
    ['8./9. NOV. 1923', 'Hitlerputsch']
  ];
  const colW = (W - 2 * M - 5 * 9) / 6;
  doc.moveTo(M, y).lineTo(W - M, y).lineWidth(0.9).strokeColor(C.red).stroke();
  let x = M;
  tl.forEach(function (item) {
    doc.font('Helvetica-Bold').fontSize(5.6).fillColor(C.red)
      .text(item[0], x, y + 6, { width: colW, characterSpacing: 0.3 });
    doc.font('Helvetica').fontSize(6.6).fillColor(C.ink)
      .text(item[1], x, y + 14, { width: colW });
    x += colW + 9;
  });
  y += 34;

  doc.font('Helvetica-Bold').fontSize(5.7).fillColor(C.red);
  doc.text('KRISE', M, y, { characterSpacing: 1, lineBreak: false });
  doc.text('URSACHEN', M + 100, y, { characterSpacing: 1, lineBreak: false });
  doc.text('VERLAUF', M + 230, y, { characterSpacing: 1, lineBreak: false });
  doc.text('FOLGEN', M + 360, y, { characterSpacing: 1, lineBreak: false });
  y += 12;

  const crises = [
    { n: '01', d: '13.–17. MÄRZ 1920', t: 'Kapp-Putsch',
      u: 'Offiziere und Freikorps verachten die Republik und fürchten ihre Auflösung; die Reichswehr steht den Putschisten näher als der Regierung.',
      v: 'Kapp und General von Lüttwitz rufen am 13. März 1920 in Berlin eine neue Regierung aus. Die Regierung flieht, der Generalstreik bricht den Putsch.',
      f: 'Nach vier Tagen ist der Putsch zu Ende; es folgt der Ruhraufstand. Kurzfristig stärkt die Abwehr die Republik, dauerhaft bleibt die Rechte eine Gefahr.' },
    { n: '02', d: '1919–1922', t: 'Politische Morde',
      u: 'Rechtsradikale Geheimbünde wie die „Organisation Consul“ führen den Kampf gegen die Demokratie mit Attentaten weiter; Waffen und Netzwerke aus der Kriegszeit bestehen fort.',
      v: 'Attentate auf Matthias Erzberger (1921), Karl Gareis (1921) und Walther Rathenau (1922); die Täter fliehen oder erhalten milde Strafen.',
      f: 'Republikschutzgesetz 1922. Gumbel zählt 354 politische Morde von rechts – die meisten bleiben ungesühnt.' },
    { n: '03', d: 'AB 11. JANUAR 1923', t: 'Ruhrbesetzung',
      u: 'Das Reich bleibt mit den Reparationen (132 Mrd. Goldmark) im Rückstand; Frankreich und Belgien wollen Kohle und Zahlungen erzwingen.',
      v: 'Am 11. Januar 1923 besetzen französische und belgische Truppen das Ruhrgebiet. Die Regierung ruft zum passiven Widerstand auf; das Reich bezahlt Streik und Sabotage.',
      f: 'Der Ruhrkampf lähmt die Wirtschaft und wird mit gedrucktem Geld finanziert. Im September 1923 bricht die Regierung den Widerstand ab.' },
    { n: '04', d: '1923', t: 'Hyperinflation',
      u: 'Kriegsschulden, Reparationen und der passive Widerstand: Der Staat finanziert sich über immer neue Banknoten statt über Steuern.',
      v: 'Der Dollar steigt von 18.000 Mark (Januar) auf 4,2 Billionen Mark (20. November); ein Brot kostet 201 Milliarden Mark. Löhne werden täglich ausgezahlt.',
      f: 'Sparer und Rentner verlieren alles, Schuldner gewinnen. Die Rentenmark (15. November, 1 : 1 Billion) beendet die Inflation.' },
    { n: '05', d: '8./9. NOVEMBER 1923', t: 'Hitlerputsch',
      u: 'Die NSDAP will die Republik stürzen; die Krise in Bayern und das Vorbild Mussolinis ermutigen Hitler zum Marsch auf Berlin.',
      v: 'Am 8. November 1923 ruft Hitler im Bürgerbräukeller die „nationale Revolution“ aus; am 9. November stoppt die Polizei den Marsch zur Feldherrnhalle – 16 Putschisten sterben.',
      f: 'NSDAP verboten, Hitler fünf Jahre Festungshaft (nach neun Monaten frei). Danach setzt die Partei auf „Legalität“ und Propaganda.' }
  ];

  const cw = 120, gap = 10, x0 = M + 100;
  crises.forEach(function (c) {
    doc.moveTo(M, y).lineTo(W - M, y).lineWidth(0.5).strokeColor(C.line).stroke();
    y += 7;
    doc.font('Helvetica-Bold').fontSize(6).fillColor(C.red)
      .text(c.n + ' · ' + c.d, M, y, { width: 92, characterSpacing: 0.3 });
    doc.font('Times-Bold').fontSize(13).fillColor(C.ink)
      .text(c.t, M, y + 9, { width: 92 });

    const parts = [['URSACHEN', c.u], ['VERLAUF', c.v], ['FOLGEN', c.f]];
    let maxH = 0;
    parts.forEach(function (p, i) {
      const px = x0 + i * (cw + gap);
      doc.font('Helvetica-Bold').fontSize(5.4).fillColor(C.red)
        .text(p[0], px, y, { width: cw, characterSpacing: 0.7, lineBreak: false });
      doc.font('Helvetica').fontSize(7.5).fillColor(C.ink);
      const h = doc.heightOfString(p[1], { width: cw, lineGap: 1.1 });
      doc.text(p[1], px, y + 7, { width: cw, lineGap: 1.1 });
      if (h > maxH) maxH = h;
    });
    y += Math.max(56, 7 + maxH + 12);
  });

  y += 14;
  const bandH = 46;
  doc.rect(M, y, W - 2 * M, bandH).fill(C.band);
  doc.font('Helvetica-Bold').fontSize(5.8).fillColor('#C8BBA1')
    .text('DIE REPUBLIK ÜBERLEBT – DER PREIS IST HOCH', M + 10, y + 9, { characterSpacing: 1, lineBreak: false });
  doc.font('Times-Bold').fontSize(11).fillColor(C.paper);
  doc.text('4,2 Billionen Mark = 1 Dollar', M + 10, y + 24, { lineBreak: false });
  doc.text('201 Mrd. Mark je Brot', M + 200, y + 24, { lineBreak: false });
  doc.text('354 : 22 Morde', M + 360, y + 24, { lineBreak: false });
  y += bandH + 16;

  doc.font('Helvetica').fontSize(5.6).fillColor(C.muted)
    .text('Quellen: Deutscher Bundestag, „Hyperinflation 1923“ · Deutsches Historisches Museum, LeMO · E. J. Gumbel, „Vier Jahre politischer Mord“ (1922) · Bundesarchiv, Akten der Reichskanzlei. Alle Links: krisenjahre-1919-1923.onrender.com', M, H - 40, { width: 440, lineGap: 1 });
  doc.font('Helvetica-Bold').fontSize(5.6).fillColor(C.muted)
    .text('BILDER: SEITE 2', 0, H - 40, { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });

  console.log('PAGE1_CONTENT_BOTTOM=' + Math.round(y));
}

function drawCover(doc, buf, x, y, w, h) {
  const img = doc.openImage(buf);
  const s = Math.max(w / img.width, h / img.height);
  const dw = img.width * s;
  const dh = img.height * s;
  doc.save();
  doc.rect(x, y, w, h).clip();
  doc.image(buf, x + (w - dw) / 2, y + (h - dh) / 2, { width: dw, height: dh });
  doc.restore();
}

function mulberry32(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

function tornPoints(w, h, seed) {
  const rnd = mulberry32(seed);
  const pts = [];
  const step = 15;
  const amp = 3.2;
  for (let x = 0; x <= w; x += step) pts.push([x, -rnd() * amp]);
  for (let y = 0; y <= h; y += step) pts.push([w + rnd() * amp, y]);
  for (let x = w; x >= 0; x -= step) pts.push([x, h + rnd() * amp]);
  for (let y = h; y >= 0; y -= step) pts.push([rnd() * amp, y]);
  return pts;
}

function tracePath(doc, pts) {
  doc.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) doc.lineTo(pts[i][0], pts[i][1]);
  doc.closePath();
}

function edgeFade(doc, x, y, w, h, color) {
  const steps = 6, band = 1.5;
  for (let i = 0; i < steps; i++) {
    const a = 0.46 * (1 - i / steps);
    doc.save();
    doc.fillOpacity(a);
    doc.rect(x, y + i * band, w, band).fill(color);
    doc.rect(x, y + h - (i + 1) * band, w, band).fill(color);
    doc.rect(x + i * band, y, band, h).fill(color);
    doc.rect(x + w - (i + 1) * band, y, band, h).fill(color);
    doc.restore();
  }
}

function rotatedBounds(x, y, w, h, deg) {
  const a = deg * Math.PI / 180;
  const c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a));
  const cx = x + w / 2, cy = y + h / 2;
  const hw = (w / 2) * c + (h / 2) * s;
  const hh = (w / 2) * s + (h / 2) * c;
  return { left: cx - hw, right: cx + hw, top: cy - hh, bottom: cy + hh };
}

function drawClipping(doc, buf, x, y, w, h, deg, seed, meta) {
  const pts = tornPoints(w, h, seed);
  const iw = w - 12, ih = 124, ix = 6, iy = 6;

  doc.save();
  doc.translate(x, y);
  doc.rotate(deg);

  doc.save();
  doc.translate(2.4, 3.4);
  tracePath(doc, pts);
  doc.fillOpacity(0.13);
  doc.fill('#241E17');
  doc.restore();

  tracePath(doc, pts);
  doc.fill(C.paper);

  doc.save();
  tracePath(doc, pts);
  doc.clip();

  doc.rect(ix, iy, iw, ih).fill('#DFD3B9');
  if (buf) drawCover(doc, buf, ix, iy, iw, ih);

  doc.save();
  doc.fillOpacity(0.07);
  doc.rect(ix, iy, iw, ih).fill(C.paper);
  doc.restore();
  edgeFade(doc, ix, iy, iw, ih, C.paper);

  doc.moveTo(9, 137).lineTo(w - 9, 137).lineWidth(0.5).strokeColor(C.line).stroke();
  doc.font('Helvetica-Bold').fontSize(5.3).fillColor(C.red)
    .text('NR. ' + meta.n + ' · ' + meta.d, 9, 141, { width: w - 52, characterSpacing: 0.5, lineBreak: false });
  doc.font('Helvetica').fontSize(5).fillColor(C.muted)
    .text('KI · 2026', 0, 141, { width: w - 9, align: 'right', lineBreak: false });
  doc.font('Times-Bold').fontSize(11.5).fillColor(C.ink)
    .text(meta.t, 9, 147, { width: w - 18, lineBreak: false });
  doc.font('Helvetica').fontSize(6.4).fillColor(C.ink)
    .text(meta.c, 9, 161, { width: w - 18, lineGap: 0.8, height: 21 });

  doc.restore();
  doc.restore();
}

function pageTwo(doc, imgs) {
  doc.addPage();
  doc.rect(0, 0, W, H).fill(C.paper);
  doc.rect(0, 0, W, 6).fill(C.red);

  doc.font('Helvetica-Bold').fontSize(6.6).fillColor(C.red)
    .text('FORTSETZUNG VON SEITE 1', M, 18, { characterSpacing: 1, lineBreak: false });
  doc.font('Helvetica').fontSize(6.6).fillColor(C.muted)
    .text('DIE KRISEN IM BILD · 1919–1923', 0, 18, { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });
  doc.moveTo(M, 31).lineTo(W - M, 31).lineWidth(0.6).strokeColor(C.line).stroke();

  doc.font('Times-Bold').fontSize(29).fillColor(C.ink).text('Die Krisen im Bild', M, 42, { lineBreak: false });
  doc.font('Helvetica').fontSize(7.6).fillColor(C.muted)
    .text('Fünf Ausschnitte, wie aus einer Zeitung gerissen – KI-Illustrationen im Stil der 1920er, keine historischen Fotografien.', M, 80, { width: 470, lineGap: 1.4 });
  doc.moveTo(M, 96).lineTo(W - M, 96).lineWidth(0.8).strokeColor(C.ink).stroke();

  const cw = 236, ch = 184, gapX = 45, pitch = 200, gridTop = 104;
  const angles = [-0.9, 1.0, 0.7, -0.8, 1.1];
  let maxBottom = 0, maxRight = 0;

  IMAGES.forEach(function (meta, i) {
    const col = i % 2, row = Math.floor(i / 2);
    const bx = M + col * (cw + gapX);
    const by = gridTop + row * pitch;
    drawClipping(doc, imgs[i], bx, by, cw, ch, angles[i], 1000 + i * 137, meta);
    const b = rotatedBounds(bx, by, cw, ch, angles[i]);
    if (b.bottom > maxBottom) maxBottom = b.bottom;
    if (b.right > maxRight) maxRight = b.right;
    console.log('PAGE2_CLIP' + meta.n + '_TOP=' + Math.round(b.top) + ' BOTTOM=' + Math.round(b.bottom) +
      ' LEFT=' + Math.round(b.left) + ' RIGHT=' + Math.round(b.right));
  });

  const rows = Math.ceil(IMAGES.length / 2);
  const gridBottom = gridTop + (rows - 1) * pitch + ch;
  const boxY = gridBottom + 20;
  const boxH = 54;

  doc.rect(M, boxY, W - 2 * M, boxH).fill('#E8DFCB');
  doc.rect(M, boxY, 3, boxH).fill(C.red);
  doc.font('Helvetica-Bold').fontSize(6).fillColor(C.red)
    .text('HINWEIS ZUR QUELLENKRITIK', M + 12, boxY + 8, { characterSpacing: 1, lineBreak: false });
  doc.font('Helvetica').fontSize(7).fillColor(C.ink)
    .text('Die Ausschnitte sind nach Zeitungsart gesetzt, aber keine Zeitungsausschnitte: Die Bilder wurden mit KI erzeugt und zeigen mögliche Szenen, keine dokumentierten Ereignisse. Für den Vortrag zählen die belegten Fakten von Seite 1.', M + 12, boxY + 18, { width: W - 2 * M - 26, lineGap: 1.1 });

  const footerTop = H - 40;
  doc.font('Helvetica').fontSize(5.6).fillColor(C.muted)
    .text('Bildnachweis: alle fünf Abbildungen KI-generiert (Freebuff, 8. Dezember 2026). Fakten und Quellen: Seite 1 sowie krisenjahre-1919-1923.onrender.com', M, footerTop, { width: 450, lineGap: 1 });
  doc.font('Helvetica-Bold').fontSize(5.6).fillColor(C.muted)
    .text('SEITE 2 · BILDER', 0, footerTop, { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });

  console.log('PAGE2_CLIP_MAX_BOTTOM=' + Math.round(maxBottom));
  console.log('PAGE2_CLIP_MAX_RIGHT=' + Math.round(maxRight));
  console.log('PAGE2_GRID_BOTTOM=' + Math.round(gridBottom));
  console.log('PAGE2_BOX_TOP=' + Math.round(boxY));
  console.log('PAGE2_BOX_BOTTOM=' + Math.round(boxY + boxH));
  console.log('PAGE2_FOOTER_TOP=' + Math.round(footerTop));
  console.log('PAGE2_GAP_CLIP_TO_BOX=' + Math.round(boxY - maxBottom));
  console.log('PAGE2_GAP_BOX_TO_FOOTER=' + Math.round(footerTop - (boxY + boxH)));
  console.log('PAGE2_CHECK_CLIP_BOX=' + (maxBottom < boxY ? 'OK' : 'OVERLAP'));
  console.log('PAGE2_CHECK_BOX_FOOTER=' + (boxY + boxH < footerTop ? 'OK' : 'OVERLAP'));
  console.log('PAGE2_CHECK_RIGHT_MARGIN=' + (maxRight <= W - M + 2 ? 'OK' : 'OVERFLOW'));
}

async function main() {
  const imgs = await loadImages();
  const doc = new PDFDocument({ size: 'A4', margin: 0, bufferPages: true, info: { Title: 'Krisenjahre 1919–1923', Author: 'Geschichte · Schulprojekt', Subject: 'Plakat: Ursachen, Verlauf und Folgen der Krisenjahre' } });
  doc.pipe(fs.createWriteStream('plakat.pdf'));
  pageOne(doc);
  pageTwo(doc, imgs);
  const range = doc.bufferedPageRange();
  console.log('PDF_PAGES=' + range.count);
  doc.end();
}

main().catch(function (e) { console.log('BUILD_ERROR ' + e.message); process.exit(1); });
