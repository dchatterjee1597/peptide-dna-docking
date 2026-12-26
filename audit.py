"""Small, dependency-free checks for the archived comparison."""
import argparse
import json
from math import isfinite
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def coverage(length, positions):
    if type(length) is not int or not 1 <= length <= 10000:
        raise ValueError("Invalid reference length")
    if not isinstance(positions, list) or not positions:
        raise ValueError("Expected a nonempty position list")
    if any(type(i) is not int or not 1 <= i <= length for i in positions):
        raise ValueError("Position outside reference")
    seen = set(positions)
    if len(seen) != len(positions):
        raise ValueError("Ambiguous duplicate position")
    return [i in seen for i in range(1, length + 1)]


def unique_offset(reference, observed):
    """Map one contiguous fragment, rejecting ties and substitutions."""
    starts = [i for i in range(len(reference))
              if reference[i:i + len(observed)] == observed]
    if not observed or len(starts) != 1:
        raise ValueError("No unique contiguous match")
    return starts[0]


def same_atoms(left, right, tolerance=0.00051):
    """Inputs map stable identifiers to coordinate triples."""
    if not left or left.keys() != right.keys():
        return False
    return all(len(left[k]) == len(right[k]) == 3 and
               all(abs(a-b) <= tolerance for a, b in zip(left[k], right[k]))
               for k in left)


def split_frame(values, atoms, box):
    if type(atoms) is not int or atoms < 1 or type(box) is not bool:
        raise ValueError("Specify atom count and box convention")
    n = 3 * atoms
    if len(values) != n + (3 if box else 0) or not all(map(isfinite, values)):
        raise ValueError("Incomplete or invalid frame")
    return values[:n], values[n:]


def time_check(label_ns, clock_ps):
    if clock_ps is None:
        return "unknown"
    if not all(isfinite(v) and v >= 0 for v in (label_ns, clock_ps)):
        raise ValueError("Invalid time")
    return "equal readings" if label_ns * 1000 == clock_ps else "different readings"


def frame_demo():
    # Synthetic two-atom frames. A reader ignoring box lengths shifts frame two.
    rows = [[1, 2, 3, 4, 5, 6, 21, 22, 23], [7, 8, 9, 10, 11, 12, 24, 25, 26]]
    correct = [split_frame(row, 2, True)[0] for row in rows]
    stream = rows[0] + rows[1]
    return [row == stream[6*i:6*i+6] for i, row in enumerate(correct)]


def frame_counts(size, atoms, header):
    """This archive uses 10F8.3, LF, and a separate three-value box line."""
    if any(type(x) is not int for x in (size, atoms, header)) or not (
            size >= header >= 0 and atoms > 0):
        raise ValueError("Invalid byte layout")
    lines = (atoms * 3 + 9) // 10
    return divmod(size - header, atoms * 24 + lines + 25)


def segments(data):
    result = {}
    for row in data:
        count, tail = frame_counts(row["bytes"], row["atoms"], row["header"])
        name = row["segment"]
        if name in result:
            raise ValueError("Repeated segment")
        result[name] = dict(complete=count, tail_bytes=tail,
                            clock_check=time_check(row["label_ns"],row["clock_ps"])
                            if row["label_ns"] is not None else "no label")
    return result


def analyse(data):
    n = data["length"]
    rows = data["poses"]
    if n != 13 or not isinstance(rows, dict) or set(rows) != {
            f"{v}-{i}" for v in ("WT", "M1", "M2") for i in (1, 2)}:
        raise ValueError("Expected six labelled poses on the 13-position axis")
    masks = {k: coverage(n, rows[k]) for k in sorted(rows)}
    summary = {k: dict(count=sum(mask), missing=[i for i, ok in
               enumerate(mask, 1) if not ok]) for k, mask in masks.items()}
    return masks, dict(poses=summary, lengths=sorted(set(v["count"] for v in summary.values())),
                       synthetic_frame_matches=frame_demo())


def render(masks):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="780" height="425" viewBox="0 0 780 425">',
           '<title>Residue coverage of six selected poses</title>',
           '<rect width="780" height="425" fill="#f5f8f6"/>',
           '<g font-family="Arial,sans-serif" fill="#123347">',
           '<text x="32" y="42" font-size="24" font-weight="bold">Which positions appear in the structures?</text>',
           '<text x="32" y="73">FK13   /   Selected docking poses   •   Archived observations</text>']
    for i in range(13):
        svg.append(f'<text x="{138+i*42}" y="115" text-anchor="middle">{i+1}</text>')
    for j, key in enumerate(("WT-1", "WT-2", "M1-1", "M1-2", "M2-1", "M2-2")):
        y = 128 + j*39
        svg.append(f'<text x="32" y="{y+21}">{key}</text>')
        for i, ok in enumerate(masks[key]):
            x = 120 + i*42
            if ok:
                svg.append(f'<rect x="{x}" y="{y}" width="36" height="29" rx="4" fill="#126960"/>')
            else:
                svg.append(f'<path d="M{x+10} {y+7}l16 16m0 -16l-16 16" stroke="#a43e23" stroke-width="3"/>')
        svg.append(f'<text x="692" y="{y+21}">{sum(masks[key])}/13</text>')
    svg.append('<text x="32" y="397">Solid = represented     × = absent from coordinates     •     Each pair shows two poses</text></g></svg>')
    return "\n".join(svg) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=ROOT/"examples"/"positions.json")
    parser.add_argument("--out", type=Path, default=Path("build"))
    parser.add_argument("--segments", type=Path, default=ROOT/"examples"/"segments.json")
    args = parser.parse_args()
    try:
        masks, report = analyse(json.loads(args.input.read_text(encoding="utf8")))
        report["segments"] = segments(json.loads(args.segments.read_text(encoding="utf8")))
        args.out.mkdir(exist_ok=True, parents=True)
        for filename, content in [("summary.json", json.dumps(report, indent=2)+"\n"),
                                  ("coverage.svg", render(masks))]:
            (args.out/filename).write_text(content, encoding="utf8", newline="\n")
        print("Observed lengths:", report["lengths"], "| Synthetic frame matches:",
              report["synthetic_frame_matches"])
    except (ValueError, TypeError, KeyError, OSError) as error:
        sys.exit(f"Audit failed: {error}")


if __name__ == "__main__":
    main()
