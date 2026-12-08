const PDFDocument = require('pdfkit');
const fs = require('fs');

const W = 595.28, H = 841.89, M = 34;
const C = {
  paper: '#F4EEE1', ink: '#191410', red: '#8F1F18', muted: '#5B5347',
  line: '#C8BBA1', band: '#1B1611'
};

const IMAGES = [
  { url: 'https://www.codebuff.com/api/v1/generate-image/82177d55-c882-4ad5-b0b6-d2d6fe1a6270.jpg',
    n: '01', t: 'Kapp-Putsch', c: 'Berlin, März 1920: Putschisten und Generalstreik – die Republik steht still.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/68b87661-0f8c-4a6d-af50-e524c85570e3.jpg',
    n: '02', t: 'Politische Morde', c: 'Attentate auf Erzberger (1921) und Rathenau (1922): Terror von rechts.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/397dda70-d941-4674-b6af-17ded91ac44b.jpg',
    n: '03', t: 'Ruhrbesetzung', c: 'Französische und belgische Truppen besetzen ab Januar 1923 das Ruhrgebiet.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/77529e27-79b3-4056-a60e-69a7de81e937.jpg',
    n: '04', t: 'Hyperinflation', c: 'Geld wird wertlos: Im Herbst 1923 tapeziert man mit Banknoten.' },
  { url: 'https://www.codebuff.com/api/v1/generate-image/0e5557c9-c3c3-4f55-9559-eac0be78bd01.jpg',
    n: '05', t: 'Hitlerputsch', c: 'München, 9. November 1923: Der Marsch zur Feldherrnhalle wird gestoppt.' }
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

  console.log('PLAKAT_CONTENT_BOTTOM=' + Math.round(y));
}

function pageTwo(doc, imgs) {
  doc.addPage();
  doc.rect(0, 0, W, H).fill(C.paper);
  doc.rect(0, 0, W, 6).fill(C.red);

  doc.font('Helvetica-Bold').fontSize(6.6).fillColor(C.red)
    .text('DIE KRISEN IM BILD', M, 18, { characterSpacing: 1, lineBreak: false });
  doc.font('Helvetica').fontSize(6.6).fillColor(C.muted)
    .text('GESCHICHTE · PLAKAT', 0, 18, { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });
  doc.moveTo(M, 31).lineTo(W - M, 31).lineWidth(0.6).strokeColor(C.line).stroke();

  doc.font('Times-Bold').fontSize(30).fillColor(C.ink).text('Die Krisen im Bild', M, 46, { lineBreak: false });
  doc.font('Helvetica').fontSize(8).fillColor(C.muted)
    .text('Fünf Szenen zur Veranschaulichung – KI-Illustrationen im Stil der 1920er, keine historischen Fotografien.', M, 82, { width: 470, lineGap: 1.5 });

  const colW2 = 250, imgH = 167, gapX = 27, gapY = 18;
  const x1 = M, x2 = M + colW2 + gapX;
  let y = 108;

  IMAGES.forEach(function (meta, i) {
    const col = i % 2;
    const row = Math.floor(i / 2);
    const bx = col === 0 ? x1 : x2;
    const by = y + row * (imgH + 62 + gapY);

    doc.rect(bx, by, colW2, imgH).lineWidth(0.4).strokeColor(C.line).stroke();
    if (imgs[i]) {
      doc.image(imgs[i], bx + 0.5, by + 0.5, { width: colW2 - 1, height: imgH - 1, fit: [colW2 - 1, imgH - 1], align: 'center', valign: 'center' });
    } else {
      doc.font('Helvetica').fontSize(7).fillColor(C.muted).text('Abbildung nicht verfügbar', bx + 8, by + imgH / 2 - 4, { width: colW2 - 16, align: 'center' });
    }
    doc.font('Helvetica-Bold').fontSize(6.2).fillColor(C.red)
      .text(meta.n + ' · ' + meta.t.toUpperCase(), bx, by + imgH + 7, { width: colW2, characterSpacing: 0.5, lineBreak: false });
    doc.font('Helvetica').fontSize(7.6).fillColor(C.ink)
      .text(meta.c, bx, by + imgH + 17, { width: colW2 - 4, lineGap: 1 });
    doc.font('Helvetica').fontSize(5.6).fillColor(C.muted)
      .text('KI-Illustration · Freebuff, 8.12.2026', bx, by + imgH + 44, { width: colW2, lineBreak: false });
  });

  const boxY = y + 2 * (imgH + 62 + gapY);
  doc.rect(M, boxY, W - 2 * M, 74).fill('#EAE1CD');
  doc.rect(M, boxY, 3, 74).fill(C.red);
  doc.font('Helvetica-Bold').fontSize(6.4).fillColor(C.red)
    .text('HINWEIS ZUR QUELLENKRITIK', M + 12, boxY + 12, { characterSpacing: 1, lineBreak: false });
  doc.font('Helvetica').fontSize(7.6).fillColor(C.ink)
    .text('Die Bilder sind keine Quellen: Sie wurden mit KI erzeugt und zeigen mögliche Szenen, keine dokumentierten Ereignisse. Für den Vortrag zählen die belegten Fakten von Seite 1 – Texte, Zahlen und Quellen.', M + 12, boxY + 22, { width: W - 2 * M - 28, lineGap: 1.4 });

  doc.font('Helvetica').fontSize(5.6).fillColor(C.muted)
    .text('Bildnachweis: alle fünf Abbildungen KI-generiert (Freebuff, 8. Dezember 2026). Fakten und Quellen: Seite 1 sowie krisenjahre-1919-1923.onrender.com', M, H - 40, { width: 470, lineGap: 1 });
  doc.font('Helvetica-Bold').fontSize(5.6).fillColor(C.muted)
    .text('SEITE 2 · BILDER', 0, H - 40, { width: W - M, align: 'right', characterSpacing: 1, lineBreak: false });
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
