"""Download official service manuals into folders of devices that already have a guide.

Usage (from the Dissasembly_guide folder):  python tools/attach_manuals.py tools/manual_list.json
manual_list.json: [{"url": "...pdf", "folders": ["laptops/lenovo/thinkpad_t490", ...], "title": "..."}]
The PDF is stored once, in the first folder's manuals/; other folders get a pointer in manuals/sources.md.
Folders without a disassembly.yaml, and manuals already listed, are skipped.
"""
import json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'disassembly-dataset-builder/1.0'}


def append(path, text):
    with open(path, 'a', encoding='utf-8') as f:
        f.write(text)


def main():
    for it in json.load(open(sys.argv[1], encoding='utf-8')):
        url, folders, title = it['url'], it['folders'], it['title']
        fn = 'lenovo_' + url.rsplit('/', 1)[1] if 'lenovo.com' in url else url.rsplit('/', 1)[1]
        for rel in folders:
            d = os.path.join(ROOT, rel)
            src, y = os.path.join(d, 'sources.md'), os.path.join(d, 'disassembly.yaml')
            if not os.path.exists(y):
                print('skipped, no guide:', rel)
                continue
            if url in open(src, encoding='utf-8').read():
                print('skipped, already there:', rel)
                continue
            pdf = os.path.join(ROOT, folders[0], 'manuals', fn)
            if rel == folders[0] and not os.path.exists(pdf):
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r, open(pdf, 'wb') as f:
                    f.write(r.read())
            where = f'`{fn}`' if rel == folders[0] else f'`../../{os.path.basename(folders[0])}/manuals/{fn}` (shared manual)'
            append(os.path.join(d, 'manuals', 'sources.md'), f'| {where} | {url} |\n')
            append(src, f'| MANUAL-{fn[:-4].upper()} | {url} | Official {title} (stored, not yet converted to steps) |\n')
            append(y, f'  - "Official {title} is stored ({where.strip("`")}). Use it to review/upgrade this guide."\n')
            print('ok', rel, fn)


if __name__ == '__main__':
    main()
