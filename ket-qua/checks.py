"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# Add at least three rule_* functions. Each returns a list of error codes.

# Luật của nhóm. Ngưỡng đặt ở đây để chỉnh theo guideline v1 / đơn đổi yêu cầu.
VEHICLES = {"Car", "Truck", "Bus"}
OVERLAP_IOU = 0.3
CAR_MAX_L, CAR_MAX_H, BUS_MIN_L = 5.6, 2.4, 9.0
OBJECT_MIN_H = 0.3  # điểm cao hơn mặt đường mức này mới tính là điểm của vật


def bev_iou(a, b, step=0.05):
    """BEV-IoU xấp xỉ: rải lưới điểm trong hộp a rồi đếm điểm rơi vào hộp b."""
    nl, nw = max(int(a["l"] / step), 1), max(int(a["w"] / step), 1)
    u = ((np.arange(nl) + 0.5) / nl - 0.5) * a["l"]
    v = ((np.arange(nw) + 0.5) / nw - 0.5) * a["w"]
    u, v = np.meshgrid(u, v)
    c, s = math.cos(a["yaw"]), math.sin(a["yaw"])
    dx = a["x"] + c * u - s * v - b["x"]
    dy = a["y"] + s * u + c * v - b["y"]
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    inside = (np.abs(c * dx + s * dy) <= b["l"] / 2) & (np.abs(-s * dx + c * dy) <= b["w"] / 2)
    inter = inside.mean() * a["l"] * a["w"]
    return float(inter / (a["l"] * a["w"] + b["l"] * b["w"] - inter))


def rule_overlap(box, ctx):
    # Two boxes on the same spot: flag the one with fewer points as the likely duplicate.
    mine = (len(ctx.points_in_box(box)), box["id"])
    for other in ctx.neighbors(box, 20):
        if bev_iou(box, other) > OVERLAP_IOU and mine < (len(ctx.points_in_box(other)), other["id"]):
            return ["E6"]
    return []


def rule_class(box, ctx):
    cls, l, h = box["cls"], box["l"], box["h"]
    wrong = ((cls == "Car" and (l > CAR_MAX_L or h > CAR_MAX_H))
             or (cls == "Bus" and l < BUS_MIN_L)
             or (cls == "Pedestrian" and l >= 1.5)
             or (cls == "Cyclist" and l < 1.0))
    return ["E4"] if wrong else []


def rule_heading(box, ctx):
    # A vehicle facing opposite to the others in the same lane. Check the camera before fixing.
    if box["cls"] not in VEHICLES:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    same = opposite = 0
    for other in ctx.neighbors(box, 25):
        lateral = abs(-s * (other["x"] - box["x"]) + c * (other["y"] - box["y"]))
        if other["cls"] not in VEHICLES or lateral > 2.0:
            continue
        along = math.cos(other["yaw"] - box["yaw"])
        same += along > math.cos(math.radians(30))
        opposite += along < -math.cos(math.radians(30))
    return ["E1"] if opposite > same else []


def rule_offset(box, ctx):
    # Many object points just outside the box: centre or size does not fit the object.
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    near = ctx.points_in_box(dict(box, l=box["l"] + 0.8, w=box["w"] + 0.8))
    near = near[near[:, 2] > ground + OBJECT_MIN_H]
    if len(near) < 20:
        return []
    u, v = ctx.footprint(box)
    z = ctx.points[:, 2]
    inside = np.count_nonzero((u <= box["l"] / 2 + 0.05) & (v <= box["w"] / 2 + 0.05)
                              & (abs(z - box["z"]) <= box["h"] / 2) & (z > ground + OBJECT_MIN_H))
    return ["E7"] if 1 - inside / len(near) > 0.25 else []


def rule_ground_only(box, ctx):
    # The box holds points, but almost all of them are road surface: likely a ghost box.
    ground = ctx.ground_z(box)
    points = ctx.points_in_box(box)
    if ground is None or len(points) < 5:
        return []
    return ["E6"] if np.count_nonzero(points[:, 2] > ground + OBJECT_MIN_H) < 5 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
