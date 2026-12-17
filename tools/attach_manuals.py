"""Download official service manuals into device folders.

Usage (from the Dissasembly_guide folder):  python tools/attach_manuals.py tools/manual_list.json
manual_list.json: [{"url": "...pdf", "folders": ["laptops/lenovo/thinkpad_t490", ...], "title": "..."}]
* The PDF is stored once, in the first folder's manuals/; other folders get a pointer in manuals/sources.md.
* Existing guide folders: a row is added to sources.md and a line to open_questions in disassembly.yaml.
* Missing folders are created as "manual only" (no disassembly.yaml yet) and recorded in
  tools/coverage/manuals.json so build_index.py lists them.
"""
import json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'disassembly-dataset-builder/1.0'}


def append(path, text):
    with open(path, 'a', encoding='utf-8') as f:
        f.write(text)


def main():
    items = json.load(open(sys.argv[1], encoding='utf-8'))
    cov_path = os.path.join(ROOT, 'tools', 'coverage', 'manuals.json')
    cov = json.load(open(cov_path, encoding='utf-8')) if os.path.exists(cov_path) else []
    for it in items:
        url, folders, title = it['url'], it['folders'], it['title']
        fn = 'lenovo_' + url.rsplit('/', 1)[1] if 'lenovo.com' in url else url.rsplit('/', 1)[1]
        first = os.path.join(ROOT, folders[0])
        for rel in folders:
            d = os.path.join(ROOT, rel)
            os.makedirs(os.path.join(d, 'manuals'), exist_ok=True)
            os.makedirs(os.path.join(d, 'images'), exist_ok=True)
            pdf = os.path.join(first, 'manuals', fn)
            if rel == folders[0] and not os.path.exists(pdf):
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r, open(pdf, 'wb') as f:
                    f.write(r.read())
            where = f'`{fn}`' if rel == folders[0] else f'`../../{os.path.basename(folders[0])}/manuals/{fn}` (shared manual)'
            ms = os.path.join(d, 'manuals', 'sources.md')
            if not os.path.exists(ms):
                append(ms, f'# Manuals – {rel.split("/")[-1]}\n\n| File | Source URL |\n|---|---|\n')
            append(ms, f'| {where} | {url} |\n')
            src = os.path.join(d, 'sources.md')
            if not os.path.exists(src):
                append(src, f'# Sources – {rel.split("/")[-1]}\n\n| ID | URL | What it gave |\n|---|---|---|\n')
            append(src, f'| MANUAL-{fn[:-4].upper()} | {url} | Official {title} (stored, not yet converted to steps) |\n')
            if not os.path.exists(os.path.join(d, 'images', 'sources.md')):
                append(os.path.join(d, 'images', 'sources.md'), f'# Image sources – {rel.split("/")[-1]}\n\nNo images yet. Render manual pages with PyMuPDF.\n')
            y = os.path.join(d, 'disassembly.yaml')
            if os.path.exists(y):
                append(y, f'  - "Official {title} is stored ({where.strip("`")}). Use it to review/upgrade this guide."\n')
            else:
                cov = [c for c in cov if c.get('path') != rel]
                cov.append({'device': rel.split('/')[-1].replace('_', ' ').title(), 'manufacturer': rel.split('/')[1],
                            'type': rel.split('/')[0], 'path': rel, 'status': 'manual_only', 'manual': url})
            print('ok', rel, fn)
    json.dump(cov, open(cov_path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


if __name__ == '__main__':
    main()
