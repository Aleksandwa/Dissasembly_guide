"""Bulk-import draft disassembly guides from the public iFixit API.

Usage (from the Dissasembly_guide folder):
    python tools/ifixit_import.py <ifixit_root_category> <type_folder> <manufacturer_folder>
    e.g. python tools/ifixit_import.py iPhone phones apple
         python tools/ifixit_import.py Samsung_Android_Phone phones samsung

For every leaf device under the root category it:
  * looks for a battery replacement guide;
  * if found and <type>/<manufacturer>/<model>/disassembly.yaml does NOT exist yet, writes a DRAFT
    disassembly.yaml (auto_generated: true, review_status: needs_human_review), sources.md,
    manuals/sources.md, images/sources.md and downloads 3 key step images;
  * records every device (with or without guide) in tools/coverage/<root>.json for the model index.
Hand-made guides are never overwritten. Run tools/build_index.py afterwards.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

API = 'https://www.ifixit.com/api/2.0'
UA = {'User-Agent': 'disassembly-dataset-builder/1.0'}
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8,
       'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12, 'a': 1, 'the': None}


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.load(r)
        except Exception as e:  # retry transient errors, give up on 404
            if getattr(e, 'code', None) == 404 or attempt == 2:
                return None
            time.sleep(2)


def category(title):
    time.sleep(0.2)
    return get(f"{API}/wikis/CATEGORY/{urllib.parse.quote(title.replace(' ', '_'))}")


def leaves(title, depth=0, seen=None):
    """Yield (device_title, category_json) for every leaf device."""
    seen = seen if seen is not None else set()
    if title in seen or depth > 5:
        return
    seen.add(title)
    c = category(title)
    if not c:
        return
    kids = [k if isinstance(k, str) else k.get('title') for k in (c.get('children') or [])]
    kids = [k for k in kids if k and not re.search(r'accessor|parts|case', k, re.I)]
    # a device page with only a few accessory sub-pages (e.g. iPhone Air) is still a device; a series page is not
    own_battery = depth > 0 and len(kids) <= 3 and any(
        re.fullmatch(re.escape(title.lower()) + r'\s+battery\s+replacement', g['title'].lower().strip())
        for g in (c.get('guides') or []))
    if not kids or own_battery:  # a device with accessory sub-pages (e.g. iPhone Air) is still a device
        yield title, c
    for k in kids:
        yield from leaves(k, depth + 1, seen)


def clean(t):
    t = re.sub(r'\[(?:link|guide|product)\|[^|\]]*\|([^|\]]*)(?:\|[^\]]*)?\]', r'\1', t or '')
    t = re.sub(r'\[https?://[^|\]]*\|([^|\]]*)(?:\|[^\]]*)?\]', r'\1', t)
    t = re.sub(r"'''|\*\*\*|''", '', t)
    return re.sub(r'\s+', ' ', t).strip()


def slug(device, mfr):
    s = device.lower()
    s = re.sub(r'^(apple|' + re.escape(mfr.lower()) + r')\s+', '', s)
    s = re.sub(r'[^a-z0-9]+', '_', s).strip('_')
    return s


def action(n, text):
    tl = text.lower()
    a = {'step': n}
    if re.search(r'\b(power(ed)? off|turn off|shut down)\b', tl) and n <= 3 and not re.search(r'\bscrews?\b', tl):
        a['op'] = 'power_off'
    elif re.search(r'sim (card )?tray|sim[- ]eject', tl):
        a['op'] = 'eject_tray'
    elif re.search(r'\bscrews?\b', tl) and re.search(r'\b(remove|unscrew|undo|loosen)\b', tl):
        a['op'] = 'loosen_screws' if 'loosen' in tl or 'captive' in tl else 'remove_screws'
        m = re.search(r'\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b[^.]{0,40}?screws?', tl)
        if m:
            a['count'] = int(m.group(1)) if m.group(1).isdigit() else NUM.get(m.group(1))
        sizes = re.findall(r'(\d+(?:\.\d+)?)\s*mm', tl)
        if sizes:
            a['size'] = ', '.join(s + ' mm' for s in sizes)
        d = re.search(r'(pentalobe(?: p\d)?|tri-?point(?: y\d+)?|y0+0|phillips(?: #?\d+)?|torx(?: t\d+)?|standoff|flathead)', tl)
        if d:
            a['drive'] = d.group(1)
    elif re.search(r'disconnect|connector', tl):
        a['op'] = 'disconnect_connector'
        a['method'] = 'lift_vertical'
    elif re.search(r'iopener|heat gun|hair dryer|\bheat\b|hot plate', tl):
        a['op'] = 'heat'
    elif re.search(r'pull[- ]?tab|stretch|adhesive strip|isopropyl|adhesive remover|peel', tl):
        a['op'] = 'peel'
    elif re.search(r'suction|opening pick|\bpry\b|slice|\bcut\b|spudger', tl):
        a['op'] = 'pry'
    elif re.search(r'\bremove the battery\b|lift (out )?the battery|battery out', tl):
        a['op'] = 'lift_remove'
        a['target'] = 'battery'
    elif re.search(r'\bremove\b|\blift\b', tl):
        a['op'] = 'lift_remove'
    else:
        a['op'] = 'inspect'
    a['note'] = text[:400]
    return a


def yq(s):
    return json.dumps(s, ensure_ascii=False)


def to_yaml(obj, ind=0):
    """Tiny YAML emitter (JSON-compatible flow scalars) so no PyYAML is needed."""
    sp = '  ' * ind
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (dict, list)) and v:
                out.append(f'{sp}{k}:')
                out.append(to_yaml(v, ind + 1))
            else:
                out.append(f'{sp}{k}: {yq(v) if not isinstance(v, (dict, list)) else ("[]" if isinstance(v, list) else "{}")}')
    else:
        for v in obj:
            if isinstance(v, dict):
                first = True
                for k, vv in v.items():
                    pre = f'{sp}- ' if first else f'{sp}  '
                    first = False
                    if isinstance(vv, (dict, list)) and vv:
                        out.append(f'{pre}{k}:')
                        out.append(to_yaml(vv, ind + 2))
                    else:
                        out.append(f'{pre}{k}: {yq(vv) if not isinstance(vv, (dict, list)) else "[]"}')
            else:
                out.append(f'{sp}- {yq(v)}')
    return '\n'.join(out)


def pick_guides(guides, device):
    bat = [g for g in guides if re.search(r'\bbattery\b', g['title'], re.I)
           and re.search(r'replac', g['title'], re.I)
           and not re.search(r'cmos|coin|backup|pop-?up|message|connector|calibrat|adhesive|cover|door|case', g['title'], re.I)]
    bat.sort(key=lambda g: (device.lower() not in g['title'].lower(), len(g['title'])))
    disc = [g for g in guides if re.search(r'disconnect.*battery|battery.*disconnect', g['title'], re.I)]
    scr = [g for g in guides if re.search(r'\b(screen|display)\b', g['title'], re.I) and re.search(r'replac', g['title'], re.I)]
    mb = [g for g in guides if re.search(r'motherboard|logic board', g['title'], re.I)]
    td = [g for g in guides if re.search(r'teardown', g['title'], re.I)]
    return bat, disc, scr, mb, td


def build(device, cat, type_dir, mfr):
    guides = cat.get('guides') or []
    bat, disc, scr, mb, td = pick_guides(guides, device)
    rec = {'device': device, 'manufacturer': mfr, 'type': type_dir, 'ifixit_category': f'https://www.ifixit.com/Device/{device.replace(" ", "_")}',
           'battery_guide': bat[0]['url'] if bat else None, 'screen_guide': scr[0]['url'] if scr else None,
           'motherboard_guide': mb[0]['url'] if mb else None, 'path': None, 'status': 'no_battery_guide'}
    if not bat:
        return rec
    s = slug(device, mfr)
    folder = os.path.join(ROOT_DIR, type_dir, mfr, s)
    rec['path'] = f'{type_dir}/{mfr}/{s}'
    if os.path.exists(os.path.join(folder, 'disassembly.yaml')):
        rec['status'] = 'existing_guide_kept'
        return rec
    g = None
    for cand in bat[:4]:  # some guides are stubs or prerequisite-only; try the next one
        time.sleep(0.2)
        g = get(f"{API}/guides/{cand['guideid']}")
        if g and len(g.get('steps') or []) >= 1:  # 1-2 step guides = user-removable battery, still valid
            break
        g = None
    if not g:
        rec['status'] = 'battery_guide_unreadable'
        return rec
    rec['battery_guide'] = g['url']
    os.makedirs(os.path.join(folder, 'manuals'), exist_ok=True)
    os.makedirs(os.path.join(folder, 'images'), exist_ok=True)
    gid = g['guideid']
    steps = [clean(' / '.join(l.get('text_raw', '') for l in st.get('lines', []))) for st in g['steps']]
    acts = [action(i + 1, t) for i, t in enumerate(steps)]
    # split at the first step that disconnects the battery
    cut = next((i for i, t in enumerate(steps) if re.search(r'battery', t, re.I) and re.search(r'disconnect|connector', t, re.I)), None)
    # key images: first step, battery-disconnect step, last step
    keys = sorted({0, len(steps) - 1} | ({cut} if cut is not None else set()))
    imgs = []
    for i in keys:
        media = (g['steps'][i].get('media') or {}).get('data') or []
        if not isinstance(media, list):  # video steps return a dict
            media = []
        url = media[0].get('large') if media and isinstance(media[0], dict) else None
        if url:
            fn = f'ifixit_{gid}_s{i + 1}.jpg'
            try:
                time.sleep(0.2)
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                    open(os.path.join(folder, 'images', fn), 'wb').write(r.read())
                imgs.append((i, fn, url))
            except Exception:
                pass
    img_for = lambda lo, hi: [f'images/{fn}' for i, fn, _ in imgs if lo <= i < hi]
    src = f'IFIXIT-{gid}'
    common = {'confidence': 'community', 'conflicts': []}
    if cut is not None and cut < len(steps) - 1:
        trans = [
            {'id': 'T01_open_and_disconnect_battery', 'from': 'S0_intact', 'to': 'S1_battery_disconnected', 'requires': [],
             'goal_relevant': 'primary', 'actions': acts[:cut + 1],
             'verify': 'Battery connector lifted off its socket', 'on_failure': 'Swollen, punctured or hot battery -> STOP, human, sand/fire-safe bin',
             'images': img_for(0, cut + 1), 'sources': [f'{src}#1-{cut + 1}'], **common},
            {'id': 'T02_remove_battery', 'from': 'S1_battery_disconnected', 'to': 'S2_battery_removed', 'requires': ['T01_open_and_disconnect_battery'],
             'goal_relevant': 'primary', 'actions': acts[cut + 1:],
             'verify': 'Battery out, not bent or punctured', 'on_failure': 'Battery will not release -> more adhesive remover / stop; never bend',
             'images': img_for(cut + 1, 10 ** 6), 'sources': [f'{src}#{cut + 2}-{len(steps)}'], **common}]
        states = [{'id': 'S0_intact', 'description': 'As received'},
                  {'id': 'S1_battery_disconnected', 'description': 'Device open, battery connector lifted'},
                  {'id': 'S2_battery_removed', 'description': 'Battery removed (PRIMARY GOAL)'}]
    else:
        trans = [{'id': 'T01_remove_battery', 'from': 'S0_intact', 'to': 'S2_battery_removed', 'requires': [],
                  'goal_relevant': 'primary', 'actions': acts, 'verify': 'Battery out, not bent or punctured',
                  'on_failure': 'Swollen, punctured or hot battery -> STOP', 'images': img_for(0, 10 ** 6),
                  'sources': [f'{src}#1-{len(steps)}'], **common}]
        states = [{'id': 'S0_intact', 'description': 'As received'},
                  {'id': 'S2_battery_removed', 'description': 'Battery removed (PRIMARY GOAL)'}]
    tools = [{'id': re.sub(r'[^a-z0-9]+', '_', (t.get('text') or t.get('name') or 'tool').lower()).strip('_'),
              'description': t.get('text') or t.get('name') or ''} for t in (g.get('tools') or []) if (t.get('text') or t.get('name'))]
    oq = ['AUTO-GENERATED from one iFixit guide. A human must review every action (op, count, size) against the source and images before a robot uses it.']
    if scr:
        oq.append(f"Screen/display steps not converted - see {scr[0]['url']}")
    if mb:
        oq.append(f"Motherboard steps not converted - see {mb[0]['url']}")
    if mfr == 'apple':
        oq.append('Check https://support.apple.com/self-service-repair for an official Apple repair manual for this model; if it exists, extract it and upgrade confidence.')
    elif type_dir == 'laptops':
        oq.append("Look for the manufacturer's service manual (Lenovo HMM, Dell service manual, HP Maintenance and Service Guide, etc.) and upgrade this draft.")
    if type_dir == 'laptops':
        ident = 'Confirm model / machine type on the bottom label or BIOS before following this guide.'
        variants = 'Check generation, screen size and CPU variants (e.g. Gen 1/2, 13"/15", Intel/AMD) - they can differ'
        hazards = [{'id': 'li_ion', 'description': 'Lithium-ion battery pack (screwed and/or glued)',
                    'mitigation': 'Unplug AC; use firmware battery-disable if the maker offers it; disconnect battery connector first after opening; no metal tools on cells; no bending; fire-safe bin within reach'},
                   {'id': 'esd', 'description': 'ESD-sensitive boards', 'mitigation': 'Ground end-effector and work surface'}]
    else:
        ident = 'Confirm model number in Settings > About, on the SIM tray slot, or on the back label.'
        variants = 'Check size variants (mini/Plus/Pro/Max/Ultra/FE/5G) - they are separate folders'
        hazards = [{'id': 'li_ion', 'description': 'Glued lithium-ion pouch battery', 'mitigation': 'Discharge (<25 % or fully); disconnect connector before other work; no metal or sharp tools on the cell; no bending; sand container within reach'},
                   {'id': 'heat', 'description': 'Adhesive is softened with heat; battery is heat-sensitive', 'mitigation': 'Controlled low heat, keep source moving, never heat the battery directly'}]
    doc = {
        'schema_version': '1.0', 'auto_generated': True, 'review_status': 'needs_human_review',
        'device': {'category': type_dir.rstrip('s'), 'manufacturer': mfr, 'model': device, 'aliases': [], 'machine_types': [],
                   'not_this_device': [variants], 'identification': ident},
        'goals': {'primary': 'S2_battery_removed', 'bonus': []},
        'tools': tools,
        'hazards': hazards,
        'states': states, 'transitions': trans, 'open_questions': oq}
    open(os.path.join(folder, 'disassembly.yaml'), 'w', encoding='utf-8').write(
        f'# DRAFT generated by tools/ifixit_import.py from {g["url"]} - needs human review\n' + to_yaml(doc) + '\n')
    rows = [f"| {src} | {g['url']} | Battery replacement guide ({len(steps)} steps) - source of all actions |"]
    for lab, lst in (('Battery disconnection', disc), ('Screen', scr), ('Motherboard', mb), ('Teardown', td)):
        if lst:
            rows.append(f"| IFIXIT-{lst[0]['guideid']} | {lst[0]['url']} | {lab} (listed, not converted) |")
    rows.append(f"| IFIXIT-DEVICE | {rec['ifixit_category']} | Device page / guide list |")
    open(os.path.join(folder, 'sources.md'), 'w', encoding='utf-8').write(
        f"# Sources – {device}\n\nAuto-generated {time.strftime('%Y-%m-%d')} by tools/ifixit_import.py. No official manufacturer manual stored.\n\n| ID | URL | What it gave |\n|---|---|---|\n" + '\n'.join(rows) + '\n')
    open(os.path.join(folder, 'manuals', 'sources.md'), 'w', encoding='utf-8').write(
        f"# Manuals – {device}\n\nNo official service manual stored yet. Web guide used: {g['url']}\n" +
        ("Official Apple manuals (iPhone 12 and later, SE 2022): https://support.apple.com/self-service-repair\n" if mfr == 'apple' else ''))
    open(os.path.join(folder, 'images', 'sources.md'), 'w', encoding='utf-8').write(
        f"# Image sources – {device}\n\n| File | Source URL |\n|---|---|\n" + '\n'.join(f'| `{fn}` | {g["url"]} (step {i + 1}, {url}) |' for i, fn, url in imgs) +
        '\n\niFixit images CC BY-NC-SA 3.0 (credit iFixit).\n')
    rec['status'] = 'draft_generated'
    return rec


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')  # model names contain non-ASCII characters
    root, type_dir, mfr = sys.argv[1:4]
    recs = []
    for device, cat in leaves(root):
        try:
            r = build(device, cat, type_dir, mfr)
        except Exception as e:  # keep going; record the failure
            r = {'device': device, 'manufacturer': mfr, 'status': f'error: {e}'}
        recs.append(r)
        print(r['status'], '|', device, flush=True)
    os.makedirs(os.path.join(ROOT_DIR, 'tools', 'coverage'), exist_ok=True)
    json.dump(recs, open(os.path.join(ROOT_DIR, 'tools', 'coverage', f'{root}.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('devices:', len(recs), 'drafts:', sum(r['status'] == 'draft_generated' for r in recs))


if __name__ == '__main__':
    main()
