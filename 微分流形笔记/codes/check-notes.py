"""Check built editions; run from the book root with the build parent directory.

Requires Python 3, PyPDF2, Pillow, pdftotext and pdftoppm.
Example: python codes/check-notes.py C:/temp/manifolds-build --render
The parent must contain final-color/ and final-print/ from XeLaTeX builds.
"""
import argparse
import re
import subprocess
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw
from PyPDF2 import PdfReader

parser = argparse.ArgumentParser()
parser.add_argument('build_parent', type=Path)
parser.add_argument('--render', action='store_true')
parser.add_argument('--all-pages', action='store_true', help='Render both complete editions')
parser.add_argument('--sheet-pages', type=int, choices=(6, 8), default=6)
parser.add_argument('--independent-pagination', action='store_true',
                    help='Compare object numbers but allow print-only typography to change page flow')
args = parser.parse_args()
root = Path.cwd()
paths = sorted((root / 'chapters').glob('*.tex'))
labels, refs = [], []
environments = ('definition', 'theorem', 'proposition', 'lemma', 'corollary',
                'example', 'remark', 'problem', 'exercise', 'equation', 'figure', 'table')
for path in paths:
    src = path.read_text(encoding='utf-8-sig')
    labels.extend(re.findall(r'\\label\{([^}]+)\}', src))
    refs.extend(x.strip() for group in re.findall(
        r'\\(?:[cC]ref|[cC]pageref|ref|eqref)\{([^}]+)\}', src)
        for x in group.split(','))
    assert not re.search('换卡|坐标卡', src), path
    assert not re.search(r'\\(?:sub)*section\*?\{[^}]*自测', src), path
    for env in environments:
        for block in re.findall(r'\\begin\{' + env + r'\}.*?\\end\{' + env + r'\}', src, re.S):
            assert r'\label{' in block, (path, env, block[:100])
            if env in environments[:9]:
                assert not re.search('[\u4e00-\u9fff]', block), (env, block[:160])
assert len(labels) == len(set(labels)), 'Duplicate source labels'
assert set(refs) <= set(labels), set(refs) - set(labels)
assert len(paths) == 10
records = []
for variant in ('color', 'print'):
    folder = args.build_parent / f'final-{variant}'
    stem = f'main-{variant}'
    log = (folder / (stem + '.log')).read_text(encoding='utf-8', errors='replace')
    assert not re.search(r'(?im)^! |undefined (?:references|control)|(?:Reference|Citation) .+ undefined|'
                         r'multiply defined|destination with the same|Missing character|Overfull', log)
    pdf_path = folder / (stem + '.pdf')
    pdf = PdfReader(pdf_path)
    assert all(abs(float(p.mediabox.width)-595.28) < 1 and
               abs(float(p.mediabox.height)-841.89) < 1 for p in pdf.pages)
    aux = (folder / (stem + '.aux')).read_text(encoding='utf-8', errors='replace')
    found, series = {}, defaultdict(list)
    for line in aux.splitlines():
        m = re.match(r'\\newlabel\{([^}]+)\}\{\{([^{}]*)\}\{([^{}]*)\}', line)
        if not m or m[1] not in labels:
            continue
        dest = re.search(r'\}\{([^{}]+)\}\{\}\}\s*$', line)
        assert dest and m[1] not in found, line
        page = pdf.get_destination_page_number(pdf.named_destinations[dest[1]]) + 1
        found[m[1]] = (m[2], int(m[3]), page)
        typ = dest[1].split('.')[0]
        if typ in environments:
            base, ordinal = m[2].rsplit('.', 1)
            if typ in ('theorem', 'lemma', 'proposition', 'corollary'):
                typ = 'result'
            series[(base, typ)].append(int(ordinal))
    assert set(found) == set(labels), set(labels) - set(found)
    offset = found['ch01-topology'][2] - found['ch01-topology'][1]
    assert all(physical == printed + offset for _, printed, physical in found.values()), [
        (k, v) for k, v in found.items() if v[2] != v[1] + offset]
    for key, values in series.items():
        assert sorted(values) == list(range(1, len(values)+1)), (key, values)
    text_path = folder / 'extract.txt'
    subprocess.run(['pdftotext', '-layout', str(pdf_path), str(text_path)], check=True)
    plain = text_path.read_text(encoding='utf-8')
    assert not re.search(r'\?\?|换卡|坐标卡', plain)
    records.append((found, plain))
    start = found['ch10-orientation-stokes'][2]
    print(variant, 'pages=', len(pdf.pages), 'labels=', len(found), 'chapter10=', start)
    if args.render:
        first_page = 1 if args.all_pages else start - 1
        columns = 4 if args.sheet_pages == 8 else 3
        subprocess.run(['pdftoppm', '-f', str(first_page), '-scale-to', '1500', '-png',
                        str(pdf_path), str(folder / 'page')], check=True, capture_output=True)
        for first in range(first_page, len(pdf.pages)+1, args.sheet_pages):
            sheet = Image.new('RGB', (650 * columns, 1860), '#eef2f4')
            draw = ImageDraw.Draw(sheet)
            for j, number in enumerate(range(first, min(first+args.sheet_pages, len(pdf.pages)+1))):
                matches = list(folder.glob(f'page-*{number}.png'))
                page_image = Image.open(next(p for p in matches if int(p.stem[5:]) == number)).convert('RGB')
                if variant == 'print':
                    channels = page_image.split()
                    assert channels[0].tobytes() == channels[1].tobytes() == channels[2].tobytes(), number
                page_image.thumbnail((635, 900))
                x, y = j % columns * 650, j // columns * 930
                draw.text((x+5, y+3), str(number), fill='black')
                sheet.paste(page_image, (x+5, y+22))
            sheet.save(folder / f'review-{first}.png')
if args.independent_pagination:
    assert {k: v[0] for k, v in records[0][0].items()} == {
        k: v[0] for k, v in records[1][0].items()}, 'Edition object numbers differ'
    print('PASS: labels, references, numbering, destinations, A4 and English statements; '
          'independent pagination enabled. Source-content preservation must be checked separately.')
else:
    assert records[0] == records[1], 'The editions differ in content, numbering or page flow'
    print('PASS: labels, references, numbering, destinations, A4, English statements and edition parity')
