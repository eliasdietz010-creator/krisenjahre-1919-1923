# -*- coding: utf-8 -*-
doc = open('Antworten-und-Prompts.doc', encoding='utf-8').read()
old = 'PDF (2 Seiten): https://krisenjahre-1919-1923.onrender.com/plakat.pdf'
new = 'PDF (1 Blatt): https://krisenjahre-1919-1923.onrender.com/plakat.pdf'
n = doc.count(old)
print('REP word_pdf_link count=' + str(n))
if n != 1:
    raise SystemExit('FAIL word_pdf_link')
doc = doc.replace(old, new, 1)
open('Antworten-und-Prompts.doc', 'w', encoding='utf-8', newline='').write(doc)
print('DOC_WRITTEN')
print('FERTIG')
