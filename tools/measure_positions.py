"""Turn pixel positions in a photo or manual drawing into millimetres on the device.

  python tools/measure_positions.py grid photo.jpg CX CY HALF out.png   crop around a pixel, with a pixel grid to read from
  python tools/measure_positions.py solve job.json                      print positions in mm
  python tools/measure_positions.py selftest

job.json (see _template/measure_example.json):
  photo_px     [width, height] of the photo or drawing
  size_mm      [width, depth] of the device, official value
  corners_px   photo showing the whole outline: [rear-left, rear-right, front-right, front-left] as seen bottom side up
  known        instead of corners_px: [[px, py, x_mm, y_mm], ...], at least 4, better 6 or more points already measured
  drawing      true for an isometric manual drawing (needs known, all at about the same height)
  z_mm         height of the screws relative to the case rim, usually -3 to -5. 0 for screws in the outer cover
  points_px    {"name": [px, py], ...} what to measure
  compare_mm   optional {"name": [x, y]} result from another source; prints the difference
Requires numpy, scipy; grid also needs pillow.
"""
import itertools, json, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


class Camera:
    """Pinhole camera fitted to (pixel, xyz mm) pairs. This removes perspective, which a flat scaling cannot."""

    def __init__(self, px, xyz, photo_px):
        self.centre, self.width = np.array(photo_px) / 2, photo_px[0]
        px, xyz = np.array(px, float), np.array(xyz, float)
        self.mean, best = xyz.mean(0), None

        def err(p):
            return np.full(px.size, 1e4) if p[0] < .3 or p[6] < .2 else (self.project(xyz, p) - px).ravel()
        for tilt, f in itertools.product((-5, 30), (1., 1.4, 2.)):
            start = np.r_[f, Rotation.from_euler('x', 180 + tilt, degrees=True).as_rotvec(), 0, 0, f * 1.15]
            r = least_squares(err, start, x_scale=[.3, .2, .2, .2, .1, .1, .3], max_nfev=600)
            if best is None or r.cost < best.cost:
                best = r
        self.p = best.x
        self.error_px = np.hypot(*(self.project(xyz) - px).T)

    def project(self, xyz, p=None):
        p = self.p if p is None else p
        c = Rotation.from_rotvec(p[1:4]).apply(np.atleast_2d(xyz) - self.mean) + p[4:7] * 300
        return self.centre + p[0] * self.width * c[:, :2] / c[:, 2:]

    def mm(self, px, z):
        m, t = Rotation.from_rotvec(self.p[1:4]).as_matrix(), self.p[4:7] * 300
        ray = m.T @ np.r_[(np.array(px, float) - self.centre) / (self.p[0] * self.width), 1]
        eye = self.mean - m.T @ t
        return (eye + ray * (z - eye[2]) / ray[2])[:2]


def solve(job):
    """Returns ({name: (x, y)}, quality text)."""
    z, pts = job.get('z_mm', 0), job['points_px']
    if job.get('drawing'):
        k = np.array(job['known'], float)
        if len(k) < 4:
            raise SystemExit('drawing needs at least 4 known points')
        a = np.c_[k[:, :2], np.ones(len(k))]
        m = np.linalg.lstsq(a, k[:, 2:], rcond=None)[0]
        d = np.hypot(*(a @ m - k[:, 2:]).T)
        return {n: tuple(np.r_[p, 1] @ m) for n, p in pts.items()}, f'known points fit within {d.max():.1f} mm (mean {d.mean():.1f})'
    if 'known' in job:
        px, xyz = [q[:2] for q in job['known']], [(*q[2:4], z) for q in job['known']]
    else:
        w, h = job['size_mm']
        px, xyz = job['corners_px'], [(0, h, 0), (w, h, 0), (w, 0, 0), (0, 0, 0)]
    if len(px) < 4:
        raise SystemExit('need at least 4 corners or known points')
    cam = Camera(px, xyz, job['photo_px'])
    e = cam.error_px.max()
    note = '' if e < 6 else '  <-- BAD FIT: a corner or known point is read wrongly, do not use'
    return {n: tuple(cam.mm(p, z)) for n, p in pts.items()}, f'calibration error {e:.1f} px at worst{note}'


def grid(photo, cx, cy, half, out):
    from PIL import Image, ImageDraw
    cx, cy, half, size = int(cx), int(cy), int(half), 900
    im = Image.open(photo).convert('RGB').crop((cx - half, cy - half, cx + half, cy + half)).resize((size, size))
    d, s, step = ImageDraw.Draw(im), size / (2 * half), 10 if half <= 150 else 50
    for axis, c in enumerate((cx, cy)):
        for v in range((c - half) // step * step + step, c + half, step):
            q, big = (v - c + half) * s, v % (5 * step) == 0
            end = size if big else 8
            d.line([(q, 0), (q, end)] if axis == 0 else [(0, q), (end, q)], fill='cyan' if big else 'yellow')
            if big:
                d.text((q + 3, 10) if axis == 0 else (10, q + 3), str(v), fill='yellow', stroke_width=2, stroke_fill='black')
    im.save(out)


def selftest():
    w, h, z = 312., 217.2, -4.
    cam = Camera.__new__(Camera)
    cam.centre, cam.width, cam.mean = np.array([800, 600]), 1600, np.array([w / 2, h / 2, 0])
    cam.p = np.r_[1.3, (Rotation.from_euler('x', 197, degrees=True) * Rotation.from_euler('z', 2, degrees=True)).as_rotvec(), .02, -.03, 2.]
    truth = {'a': (33., 92.), 'b': (280., 76.), 'c': (152., 181.)}
    job = {'photo_px': [1600, 1200], 'size_mm': [w, h], 'z_mm': z,
           'corners_px': cam.project([(0, h, 0), (w, h, 0), (w, 0, 0), (0, 0, 0)]).tolist(),
           'points_px': {n: cam.project([(*p, z)])[0].tolist() for n, p in truth.items()}}
    got, _ = solve(job)
    assert all(np.hypot(*np.subtract(got[n], truth[n])) < 1 for n in truth), got
    iso = lambda x, y: (100 + .48 * x + .48 * y, 300 + .27 * x - .27 * y)
    got, _ = solve({'drawing': True, 'known': [(*iso(x, y), x, y) for x, y in ((0, 0), (w, 0), (w, h), (0, h))],
                    'points_px': {n: iso(*p) for n, p in truth.items()}})
    assert all(np.hypot(*np.subtract(got[n], truth[n])) < .1 for n in truth), got
    print('selftest ok')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['grid'] and len(a) == 6:
        grid(*a[1:])
    elif a[:1] == ['solve'] and len(a) == 2:
        j = json.load(open(a[1], encoding='utf-8'))
        res, quality = solve(j)
        print(quality)
        for n, (x, y) in res.items():
            c = j.get('compare_mm', {}).get(n)
            print(f'{n}: [{x:.0f}, {y:.0f}]' + (f'   other source {c}, difference {np.hypot(x - c[0], y - c[1]):.1f} mm' if c else ''))
    elif a == ['selftest']:
        selftest()
    else:
        sys.exit(__doc__)
