"""Ca tự tạo minh họa luật mới (không phải dữ liệu thật, không tính vào recall/precision)."""
import math

import numpy as np

import checks


def box(ident, cls="Car", x=0.0, y=0.0, z=0.8, l=4.5, w=1.9, h=1.6, yaw=0.0):
    return dict(id=ident, cls=cls, x=x, y=y, z=z, l=l, w=w, h=h, yaw=yaw)


def grid(x0, x1, y0, y1, z0, z1, n=12):
    axes = [np.linspace(a, b, n) for a, b in ((x0, x1), (y0, y1), (z0, z1))]
    xyz = np.stack(np.meshgrid(*axes), axis=-1).reshape(-1, 3)
    return np.c_[xyz, np.zeros(len(xyz))]


ROAD = np.array([(x, y, 0, 0) for x in np.arange(-30, 30, 0.3) for y in np.arange(-6, 6, 0.3)])
CAR = grid(-2.2, 2.2, -0.9, 0.9, 0.4, 1.5)

CASES = [
    ("rule_overlap", "E6", [box("1"), box("2", x=0.3)], CAR),
    ("rule_class", "E4", [box("1", l=6.5)], CAR),
    ("rule_heading", "E1", [box("1", yaw=math.pi), box("2", x=8), box("3", x=-8)], CAR),
    ("rule_offset", "E7", [box("1", x=1.5)], np.vstack([ROAD, grid(-0.7, 3.7, -0.9, 0.9, 0.4, 1.5),
                                                     grid(-1.1, -0.8, -0.9, 0.9, 0.4, 1.5)])),
    ("rule_ground_only", "E6", [box("1")], ROAD),
]

failed = 0
for name, code, boxes, points in CASES:
    if points is CAR:
        points = np.vstack([ROAD, CAR])
    got = [c for b in boxes for c in getattr(checks, name)(b, checks.Context(points, boxes))]
    ok = code in got
    failed += not ok
    print(f"{'OK  ' if ok else 'FAIL'} {name} -> {got}")
raise SystemExit(failed)
