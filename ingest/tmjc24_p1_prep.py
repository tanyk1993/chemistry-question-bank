"""TMJC 2024 H2 P1: question-only copy of the QP+answers docx (flow shape).
Drops body paragraphs/tables whose visible text is all blue (the answers), the
answer-key table and 'Answers:' heading. Drawings inside dropped blocks go too.
usage: python3 -I tmjc24_p1_prep.py <src_unz> <dst_unz>
"""
import shutil, sys
from collections import Counter
from lxml import etree
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W = '{%s}' % ns['w']
src, dst = sys.argv[1], sys.argv[2]
shutil.rmtree(dst, ignore_errors=True)
shutil.copytree(src, dst)
p = dst + '/word/document.xml'
t = etree.parse(p)
body = t.getroot().find('w:body', ns)
BLUE = {'0000FF', '0000CC', '0070C0', '3333FF'}

def colours(e):
    c = Counter()
    for r in e.iter(W + 'r', '{http://schemas.openxmlformats.org/officeDocument/2006/math}r'):
        s = ''.join(x.text or '' for x in r if x.tag.endswith('}t')).strip()
        if s:
            col = r.find('.//w:color', ns)
            c['blue' if col is not None and col.get(W + 'val') in BLUE else 'other'] += len(s)
    return c

n = 0
for e in list(body):
    if e.tag not in (W + 'p', W + 'tbl'):
        continue
    c = colours(e)
    text = ''.join(e.itertext(W + 't')).strip()
    if (c['blue'] and c['blue'] > 4 * c['other']) or text.startswith('Answer') or (
            e.tag == W + 'tbl' and text.startswith('12345678910')):
        print('drop', e.tag.split('}')[1], c['other'], text[:70])
        body.remove(e)
        n += 1
print(n, 'blocks dropped')
t.write(p, xml_declaration=True, encoding='UTF-8', standalone=True)
