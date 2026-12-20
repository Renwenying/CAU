"""Engineering audit only: inventory, modules, TODOs, unused labels and stable logs.

Run from the book root after check-notes.py:
    python codes/audit-project.py build/stage4
No mathematical statement or source TODO is edited by this script.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile

from PyPDF2 import PdfReader


def argument(text, start):
    depth, end = 1, start
    while depth:
        if end >= len(text):
            raise ValueError('Unbalanced TeX argument')
        depth += (text[end] == '{') - (text[end] == '}')
        end += 1
    return text[start:end-1], end


def comments_removed(text):
    return re.sub(r'(?m)(?<!\\)%.*$', '', text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build_root', type=Path)
    args = parser.parse_args()
    root = Path.cwd()
    docs = root / 'docs'
    docs.mkdir(exist_ok=True)
    report = {'missing': [], 'chapters': [], 'todo': [], 'figures': [], 'editions': {}}
    for name in ('main.tex', 'preamble.tex', 'fonts.tex', 'main-color.tex', 'main-print.tex',
                 'README.md', 'TODO.md', 'chapters', 'figures', 'codes'):
        if not (root / name).exists():
            report['missing'].append(name)
    assert not report['missing'], report['missing']
    main_source = (root / 'main.tex').read_text(encoding='utf-8-sig')
    inputs = re.findall(r'\\(?:input|include)\{(chapters/[^}]+)\}', comments_removed(main_source))
    paths = [root / (name if name.endswith('.tex') else name + '.tex') for name in inputs]
    actual = sorted((root / 'chapters').glob('*.tex'))
    assert paths == actual and len(paths) == len(set(paths)) == 10
    all_labels, references = {}, set()
    patterns = {'导读': r'本章导读', '知识地图': r'知识地图', '小结': r'本章小结',
                '必记结论/公式': r'必记|Essential formulas', '易错点': r'易错|误区|Common mistakes',
                '术语表': r'术语表|Terminology', '教材对应': r'教材对应'}
    baseline = args.build_root / 'before-stage4.zip'
    closure_baseline = args.build_root / 'before-closure.zip'
    editorial = []
    if closure_baseline.exists():
        baseline = closure_baseline
        editorial = json.loads((args.build_root / 'editorial-changes.json').read_text(encoding='utf-8'))
    original = zipfile.ZipFile(baseline) if baseline.exists() else None
    for number, path in enumerate(paths, 1):
        raw = path.read_text(encoding='utf-8-sig')
        src = comments_removed(raw)
        chapters = list(re.finditer(r'\\chapter(?:\[[^\]]*\])?\{', src))
        assert len(chapters) == 1 and raw.strip(), path
        title, _ = argument(src, chapters[0].end())
        modules = {name: bool(re.search(pattern, src, re.I)) for name, pattern in patterns.items()}
        assert all(modules.values()), (path, modules)
        row = {'number': number, 'file': path.relative_to(root).as_posix(),
               'title': title.replace('\\\\', ' '), 'modules': modules, 'todo_count': 0,
               'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
        for match in re.finditer(r'\\todo\{', src):
            value, _ = argument(src, match.end())
            category = ('转写疑似错误/待听辨' if '听辨' in value else
                        '教材切换待核对' if '切回' in value else
                        '作业原题/记录缺失' if '原题' in value else
                        '录音/记录缺失' if '尚缺' in value else '证明/自读掌握要求')
            report['todo'].append({'id': f'T{len(report["todo"])+1:02}', 'chapter': number,
                                   'file': row['file'], 'text': value, 'category': category})
            row['todo_count'] += 1
        for match in re.finditer(r'\\label\{([^}]+)\}', src):
            assert match[1] not in all_labels, match[1]
            all_labels[match[1]] = row['file']
        references.update(value.strip() for group in re.findall(
            r'\\(?:[cC]ref|[cC]pageref|ref|eqref)\{([^}]+)\}', src) for value in group.split(','))
        assert not re.search(r'\\(?:textcolor|color|definecolor)\b', src), path
        for image in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', src):
            asset = root / image
            assert asset.is_file() and asset.suffix == '.pdf', image
            assert asset.with_suffix('.tex').is_file(), image
            report['figures'].append(image)
        if original:
            before = original.read(row['file']).decode('utf-8-sig').replace('\r\n', '\n').replace('\r', '\n')
            if editorial:
                expected = before
                for filename, old, new in editorial:
                    if path.name == filename:
                        assert expected.count(old) == 1
                        expected = expected.replace(old, new)
            else:
                expected = before.replace(' [[X,Y],Z]h&=', ' \\relax [[X,Y],Z]h&=') if number == 6 else before
            assert raw == expected, f'Unexpected chapter edit: {path}'
        report['chapters'].append(row)
    assert references <= all_labels.keys()
    report['labels'] = len(all_labels)
    report['referenced_labels'] = len(references)
    report['unused_labels'] = len(all_labels.keys() - references)
    report['todo_count'] = len(report['todo'])
    report['chapter_content_preserved'] = bool(original)
    if original:
        assert (root / 'TODO.md').read_bytes().startswith(original.read('TODO.md'))
        if not editorial:
            assert (root / 'docs/README-history-through-ch10.md').read_bytes() == original.read('README.md')
        original.close()
    # Inputs are checked separately for the book and each standalone figure.
    for path in [root / 'main.tex', root / 'preamble.tex', *sorted((root / 'figures').glob('*.tex'))]:
        text = comments_removed(path.read_text(encoding='utf-8-sig'))
        for name in re.findall(r'\\(?:input|include)\{([^}]+)\}', text):
            target = root / (name if Path(name).suffix else name + '.tex')
            assert target.is_file(), (path, name)
    for variant, flag in [('color', 'false'), ('print', 'true')]:
        entry = (root / f'main-{variant}.tex').read_text(encoding='utf-8')
        assert '\\newif\\ifprintmode' in entry and f'\\printmode{flag}' in entry and '\\input{main.tex}' in entry
    objects = {}
    for variant in ('color', 'print'):
        folder = args.build_root / f'final-{variant}'
        stem = f'main-{variant}'
        text = (folder / (stem + '.log')).read_text(encoding='utf-8', errors='replace')
        package_warnings = re.findall(r'(?m)^(?:Package|Class|LaTeX).*Warning[^\n]*', text)
        underfull = re.findall(r'(?m)^Underfull[^\n]*', text)
        overfull = re.findall(r'(?m)^Overfull[^\n]*', text)
        assert not overfull and not re.search(r'(?m)^!|undefined references|multiply defined|Missing character', text)
        pdf = PdfReader(folder / (stem + '.pdf'))
        font_output = subprocess.check_output(['pdffonts', str(folder / (stem + '.pdf'))], text=True, encoding='utf-8')
        assert all(' yes ' in line for line in font_output.splitlines()[2:] if line.strip())
        (folder / 'fonts.txt').write_text(font_output, encoding='utf-8')
        if variant == 'print':
            for page in pdf.pages:
                annotations = page.get('/Annots', [])
                if hasattr(annotations, 'get_object'):
                    annotations = annotations.get_object()
                for ref in annotations:
                    annotation = ref.get_object()
                    if annotation.get('/Subtype') == '/Link':
                        assert not annotation.get('/Border') or float(annotation['/Border'][2]) == 0
                        assert not annotation.get('/BS') or float(annotation['/BS'].get('/W', 0)) == 0
        if variant == 'color':
            aux = (folder / (stem + '.aux')).read_text(encoding='utf-8')
            for line in aux.splitlines():
                match = re.match(r'\\newlabel\{([^}]+)\}\{\{([^{}]*)\}\{([^{}]*)\}', line)
                if match and match[1] in all_labels:
                    objects[match[1]] = {'number': match[2], 'printed_page': match[3]}
        report['editions'][variant] = {'pages': len(pdf.pages), 'errors': 0,
            'package_warnings': package_warnings, 'underfull': underfull, 'overfull': overfull,
            'warning_count': len(package_warnings)+len(underfull)+len(overfull),
            'embedded_font_entries': len(font_output.splitlines())-2}
    for filename, keys in [('object-index.csv', sorted(all_labels)),
                           ('unused-labels.csv', sorted(all_labels.keys() - references))]:
        with (docs / filename).open('w', encoding='utf-8-sig', newline='') as stream:
            writer = csv.writer(stream)
            writer.writerow(['label', 'file', 'number', 'printed_page', 'referenced'])
            for key in keys:
                writer.writerow([key, all_labels[key], objects[key]['number'], objects[key]['printed_page'], key in references])
    (docs / 'acceptance-data.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    lines = ['# 按章 TODO 汇总', '',
             '正文现有14处 TODO 原文逐项保留。ID只用于本次验收索引，不替换正文。历史总待办中的交叉提醒不重复计数。', '',
             '| ID | 章 | 类型 | 保留的原文 |', '|---|---|---|---|']
    for item in report['todo']:
        escaped = item['text'].replace('|', '\\|').replace('\n', ' ')
        lines.append(f'| {item["id"]} | {item["chapter"]} | {item["category"]} | {escaped} |')
    lines += ['', '第二、三、四章没有显式正文TODO；这不等同于对所有原始材料作无遗漏保证。', '',
              '缺课补记：现有正文没有已确认具体缺课日期，未按日期空档推断缺课。', '',
              '记录缺段：第十章零单形至边缘定义之间的转写缺段，正文已按Warner4.6补足并说明；不把缺段说成已听辨。', '',
              '未讲/后续：原有Frobenius及系统李群理论、黎曼和李群积分、de Rham等范围说明保持；不新增章节。', '',
              '原有总待办文件及各章核查记录保留，不把教材补充、自读或课堂未证改成“不考”。', '']
    (docs / 'TODO-summary.md').write_text('\n'.join(lines), encoding='utf-8')
    print(f'PASS: 10 included chapters; {report["labels"]} labels; {report["unused_labels"]} retained unused labels; {report["todo_count"]} preserved TODOs; {len(report["figures"])} vector figures')
    print(json.dumps(report['editions'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
