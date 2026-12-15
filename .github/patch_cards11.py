# -*- coding: utf-8 -*-
src = open('build-pdf.js', encoding='utf-8').read()
old = '  const tw = w - txOff - p;'
new = '  const tw = w - 2 * p - photoW - 10;'
n = src.count(old)
print('REP card_tw count=' + str(n))
if n != 1:
    raise SystemExit('FAIL card_tw')
src = src.replace(old, new, 1)
anchor = '  return y + h;\n}'
n2 = src.count(anchor)
print('REP drawcard_end count=' + str(n2))
if n2 != 1:
    raise SystemExit('FAIL drawcard_end')
rep = "  const gapX = m.photoRight ? photoX - (tx + tw) : tx - (photoX + m.photoW);\n  console.log('CARD' + c.n + ' TEXT_GAP=' + Math.round(gapX) + ' TW=' + Math.round(tw) + ' TEXT_BOTTOM_OK=' + (ty <= y + h - p ? 'OK' : 'OVER'));\n  return y + h;\n}"
src = src.replace(anchor, rep, 1)
open('build-pdf.js', 'w', encoding='utf-8', newline='').write(src)
print('PDF_JS_WRITTEN')
print('FERTIG')
