"""Check a disassembly.yaml and draw screw_map.svg from its positions.

Usage (from the Dissasembly_guide folder):  python tools/check_guide.py laptops/lenovo/thinkpad_x390 [more folders]
                                            python tools/check_guide.py --all        every guide, only problems in full
Checks: every transition can be reached and `requires` is already done; the final state is reached; screw counts match
the number of positions; positions lie inside the device; cited source IDs exist in sources.md; images exist; `op` is in the
vocabulary; every plug has a method; every tool is in the tool list; every screw has a place; an unknown count has
`repeat_until`; a device with mains voltage is unplugged in the first step. FAIL lines must be fixed. TODO lines are gaps to close or list in open_questions.
Exit code 1 if anything fails. Requires PyYAML.
"""
import glob, os, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLORS = ['#c0392b', '#2471a3', '#1e8449', '#b9770e', '#7d3c98', '#117a65', '#a04000', '#34495e', '#d81b60', '#0277bd']

OPS = set('''power_off unplug_ac disconnect_peripherals firmware_setting eject_tray remove_accessory flip place heat loosen_screws
remove_screws pry release_latch release_clips disconnect_connector peel unroute_cable lift_remove slide_out rotate press_hold wait
inspect'''.split())

METHODS = set('pull_tab fingernail_lever zif_flip lift_vertical coax_snap jst_pull bail_latch not_stated'.split())
CONFIDENCE = set('verified official community provisional conflict'.split())
GOALS = set('primary bonus_display bonus_motherboard bonus_battery bonus_hazard prerequisite optional'.split())
NO_TARGET = set('power_off unplug_ac disconnect_peripherals firmware_setting eject_tray flip wait remove_screws loosen_screws'.split())


def rules(y):
    """Rules from README sections 7 and 8 that do not need the files. Returns (errors, todos)."""
    err, todo, used = [], [], set()
    ids, tools = [s['id'] for s in y['states']], {t['id'] for t in y['tools']}
    reached = {ids[0]} | {t['to'] for t in y['transitions']}
    err += [f'state {i} is listed twice' for i in sorted({i for i in ids if ids.count(i) > 1})]
    err += [f'state {i} is never reached' for i in ids if i not in reached]
    err += [f'goal {g} is never reached' for g in [y['goals'].get('primary'), *(y['goals'].get('bonus') or [])] if g not in reached]
    if any(h['id'] == 'mains' for h in y['hazards']) and not any(a['op'] == 'unplug_ac' for a in y['transitions'][0]['actions']):
        err.append('mains voltage inside, but the first step does not unplug it')
    if any(t['goal_relevant'] == 'primary' and 'batter' in t['id'] for t in y['transitions']) and \
            not any(w in h['description'].lower() for h in y['hazards'] for w in ('batter', 'cells')):
        err.append('takes a battery out, but no hazard is about batteries')
    if 'end_of_sources' in str(y['goals'].get('final')):
        todo.append('partial: the guide stops before all main parts are out')
    for t in y['transitions']:
        i = t['id']
        err += [f'{i}: no {k}' for k in ('verify', 'on_failure') if not t.get(k)]
        if t['confidence'] not in CONFIDENCE:
            err.append(f"{i}: unknown confidence {t['confidence']}")
        if t['confidence'] == 'conflict' and not t.get('conflicts'):
            err.append(f'{i}: confidence conflict, but `conflicts` is empty')
        if t['goal_relevant'] not in GOALS:
            err.append(f"{i}: unknown goal_relevant {t['goal_relevant']}")
        for a in t['actions']:
            op, name = a['op'], f"{i}: {a['op']}"
            for k in ('drive', 'tool'):
                v = a.get(k)
                for v in v if isinstance(v, list) else [v]:
                    used.add(v)
                    if v not in tools and v not in (None, 'not_stated'):
                        err.append(f'{name}: {k} "{v}" is not in `tools`')
            if op not in NO_TARGET and not (a.get('target') or a.get('start_at')):
                err.append(f'{name}: no target')
            if op == 'disconnect_connector' and a.get('method', 'not_stated') not in METHODS:
                err.append(f"{name}: unknown method {a['method']}")
            if 'screws' in op:
                if not (a.get('location') or a.get('positions')):
                    err.append(f'{name}: no location and no positions')
                if a.get('count') == 'not_stated' and not a.get('repeat_until'):
                    err.append(f'{name}: count not stated, so it needs repeat_until')
                elif a.get('count') != 'not_stated' and not isinstance(a.get('count'), int):
                    err.append(f"{name}: count must be a number or not_stated, not {a.get('count')}")
    todo += [f'tool {u} is never used' for u in sorted(tools - used) if u not in str(y['transitions'])]
    return err, todo


def walk(y):
    """Follow transitions in file order. Alternatives (same from/to) count as one step. Returns (errors, final state)."""
    err, state, done = [], y['states'][0]['id'], set()
    known = {s['id'] for s in y['states']}
    for t in y['transitions']:
        for k in ('from', 'to'):
            if t[k] not in known:
                err.append(f"{t['id']}: unknown state {t[k]}")
        if t.get('alternative_to'):
            continue
        if t['from'] != state:
            err.append(f"{t['id']}: starts from {t['from']} but device is in {state}")
        missing = [r for r in t['requires'] if r not in done]
        if missing:
            err.append(f"{t['id']}: requires {missing} not done yet")
        done.add(t['id'])
        state = t['to']
    if y['goals'].get('final') and state != y['goals']['final']:
        err.append(f"ends in {state}, not in goals.final {y['goals']['final']}")
    return err, state


def check(folder, short=False):
    d = os.path.join(ROOT, folder)
    y = yaml.safe_load(open(os.path.join(d, 'disassembly.yaml'), encoding='utf-8'))
    src = open(os.path.join(d, 'sources.md'), encoding='utf-8').read()
    err, final = walk(y)
    more, todo = rules(y)
    err += more
    f = y.get('coordinate_frame', {})
    w, h = f.get('width_mm'), f.get('depth_mm')
    marks, loose = [], 0
    for t in y['transitions']:
        for s in t['sources']:
            if f"| {s.split('#')[0]} |" not in src:
                err.append(f"{t['id']}: source {s} not in sources.md")
        for i in t.get('images', []):
            if not os.path.exists(os.path.join(d, i)):
                err.append(f"{t['id']}: missing image {i}")
        if t['confidence'] == 'verified' and len({s.split('#')[0] for s in t['sources']}) < 2:
            err.append(f"{t['id']}: verified needs two different sources")
        for a in t['actions']:
            if a['op'] not in OPS:
                err.append(f"{t['id']}: unknown op {a['op']}")
            if a['op'] == 'disconnect_connector':
                if 'method' not in a:
                    err.append(f"{t['id']}: plug without method: {a.get('target')}")
                if 'direction' not in a:
                    todo.append(f"{t['id']}: no direction for plug: {a.get('target')}")
            if 'screws' in a['op'] and ('positions' not in a or a.get('unlocated')):
                loose += 1
            pos = a.get('positions')
            if pos is None:
                continue
            if 'tol_mm' not in a:
                err.append(f"{t['id']}: positions without tol_mm")
            if 'screws' in a['op'] and a['count'] != len(pos) + a.get('unlocated', 0):
                err.append(f"{t['id']}: count {a['count']} but {len(pos)} positions + {a.get('unlocated', 0)} unlocated")
            for x, yy in pos:
                if not (0 <= x <= w and 0 <= yy <= h):
                    err.append(f"{t['id']}: position ({x}, {yy}) outside the device")
            marks.append((t['id'], a, pos))
    if marks:
        draw(os.path.join(d, 'screw_map.svg'), y['device']['model'], w, h, marks)
    n = sum(len(p) for _, a, p in marks if 'screws' in a['op'])
    print(f"{'FAIL' if err else 'OK'}  {folder}: {len(y['transitions'])} steps, ends in {final}, {n} screw positions")
    for e in err:
        print('   -', e)
    if loose:
        todo.append(f'{loose} screw actions without measured positions')
    for e in [] if short else todo:
        print('   TODO', e)
    return not err


def draw(path, model, w, h, marks):
    k, m, leg = 3, 30, 330
    ids = list(dict.fromkeys(t for t, _, _ in marks))
    H = max(h * k + 2 * m + 30, 60 + 17 * len(ids))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*k+2*m+leg:.0f}" height="{H:.0f}" font-family="sans-serif" font-size="11">',
         '<rect width="100%" height="100%" fill="#fff"/>',
         f'<rect x="{m}" y="{m}" width="{w*k}" height="{h*k}" rx="18" fill="#f4f6f7" stroke="#333"/>',
         f'<text x="{m}" y="18" font-size="14">{model}: bottom side up, hinge edge at top. Origin front-left, mm. Circle = tolerance.</text>',
         f'<text x="{m}" y="{m+h*k+18}">(0,0)</text><text x="{m+w*k-60}" y="{m+h*k+18}">x = {w}</text>']
    for t, a, pos in marks:
        c = COLORS[ids.index(t) % len(COLORS)]
        for x, y in pos:
            px, py = m + x * k, m + (h - y) * k
            if 'screws' in a['op']:
                o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{a["tol_mm"]*k}" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".4"/>'
                         f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{c}"/><text x="{px+5:.1f}" y="{py-4:.1f}" fill="{c}">{t[1:3]}</text>')
            else:
                o.append(f'<rect x="{px-4:.1f}" y="{py-4:.1f}" width="8" height="8" fill="none" stroke="{c}" stroke-width="2"/>'
                         f'<text x="{px+6:.1f}" y="{py+10:.1f}" fill="{c}">{t[1:3]}c</text>')
    for i, t in enumerate(ids):
        o.append(f'<text x="{w*k+2*m}" y="{50+17*i}" fill="{COLORS[i % len(COLORS)]}">{t}</text>')
    o.append(f'<text x="{w*k+2*m}" y="{58+17*len(ids)}" fill="#333">dot = screw, square = connector (c)</text></svg>')
    open(path, 'w', encoding='utf-8').write('\n'.join(o))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    args = sys.argv[1:]
    if args == ['--all']:
        args = sorted(os.path.relpath(os.path.dirname(p), ROOT).replace('\\', '/') for p in glob.glob(os.path.join(ROOT, '*', '*', '*', 'disassembly.yaml')))
    ok = [check(f.strip('/\\'), short=sys.argv[1:] == ['--all']) for f in args]
    print(f'{sum(ok)} of {len(ok)} guides OK')
    sys.exit(0 if ok and all(ok) else 1)
