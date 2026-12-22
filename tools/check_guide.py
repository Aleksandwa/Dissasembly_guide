"""Check a disassembly.yaml and draw screw_map.svg from its positions.

Usage (from the Dissasembly_guide folder):  python tools/check_guide.py laptops/lenovo/thinkpad_x390 [more folders]
Checks: every transition can be reached and `requires` is already done; the final state is reached; screw counts match
the number of positions; positions lie inside the device; cited source IDs exist in sources.md; images exist.
Exit code 1 if anything fails. Requires PyYAML.
"""
import os, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLORS = ['#c0392b', '#2471a3', '#1e8449', '#b9770e', '#7d3c98', '#117a65', '#a04000', '#34495e', '#d81b60', '#0277bd']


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


def check(folder):
    d = os.path.join(ROOT, folder)
    y = yaml.safe_load(open(os.path.join(d, 'disassembly.yaml'), encoding='utf-8'))
    src = open(os.path.join(d, 'sources.md'), encoding='utf-8').read()
    err, final = walk(y)
    f = y.get('coordinate_frame', {})
    w, h = f.get('width_mm'), f.get('depth_mm')
    marks = []
    for t in y['transitions']:
        for s in t['sources']:
            if f"| {s.split('#')[0]} |" not in src:
                err.append(f"{t['id']}: source {s} not in sources.md")
        for i in t.get('images', []):
            if not os.path.exists(os.path.join(d, i)):
                err.append(f"{t['id']}: missing image {i}")
        for a in t['actions']:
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
    sys.exit(0 if all([check(f.strip('/\\')) for f in sys.argv[1:]]) else 1)
