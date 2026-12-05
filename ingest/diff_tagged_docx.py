"""Paragraph-text diff of an original docx vs the user's tagged copy: prints ORIG/TAG pairs for every changed paragraph (text boxes read once, mc:Fallback skipped).
Usage: python3 -I ingest/diff_tagged_docx.py original.docx tagged.docx
First used: NJC 2024 H2 P3."""
import sys, zipfile, re, difflib
def paras(p):
    x = zipfile.ZipFile(p).read('word/document.xml').decode('utf8')
    x = re.sub(r'<mc:Fallback>.*?</mc:Fallback>', '', x, flags=re.S)
    out = []
    for para in re.findall(r'<w:p[ >].*?</w:p>', x, flags=re.S):
        t = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', para))
        if t.strip(): out.append(t)
    return out
a = paras(sys.argv[1]); b = paras(sys.argv[2])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal': continue
    for k in range(max(i2-i1, j2-j1)):
        o = a[i1+k] if i1+k < i2 else ''
        n = b[j1+k] if j1+k < j2 else ''
        print('ORIG:', o[:200]); print('TAG :', n[:300]); print('--')
