from pypdf import PdfReader

r = PdfReader('DBMS PYQs.pdf')
print('PAGES:', len(r.pages))
for i, p in enumerate(r.pages):
    print('\n===== PAGE', i+1, '=====')
    print(p.extract_text() or '[no text layer]')
