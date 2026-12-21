"""Digitize the vertical panel of Skarsoulis et al. (2022), Fig. 14B."""
import argparse
from statistics import median
from pathlib import Path
from hashlib import sha256

import numpy as np
import pypdfium2 as pdf
from scipy.ndimage import label, find_objects


def figure(path):
    if sha256(Path(path).read_bytes()).hexdigest() != "4deb327aa27727d80584de6dfe2c3b75503c95c53bbf29cae8b7b91c9d5ecfea":
        raise ValueError("unexpected article version")
    # Join the eight original 300 dpi tiles without resampling.
    doc = pdf.PdfDocument(path)
    page = doc[14]
    img = np.zeros((900, 1418, 3), dtype=np.int16)
    for obj in page.get_objects():
        if obj.type != pdf.raw.FPDF_PAGEOBJ_IMAGE:
            continue
        x, _, _, top = obj.get_bounds()
        col = round((x - 129.972) * 300 / 72)
        row = round((327.648 - top) * 300 / 72)
        tile = np.asarray(obj.get_bitmap().to_pil().convert("RGB"))
        h, w = tile.shape[:2]
        img[row:row+h, col:col+w] = tile
    return img


# Pixel origins in the reassembled raster. Axis endpoints (7,11 h), (0,1200 m).
M_PER_PX = 1200 / (582.5 - 204)
S_PER_PX = 4 * 3600 / (1397.5 - 898)


def centers(rgb, threshold=160):
    """Group red marker cores at each distinguishable plotted time."""
    r, g, b = rgb.transpose(2, 0, 1)
    redness = r - np.maximum(b, g)
    mask = np.zeros_like(r, dtype=bool)
    mask[205:582, 899:1397] = True
    lab, _ = label(mask & (redness > threshold), structure=np.ones((3, 3)))
    cores = []
    for i, area in enumerate(find_objects(lab), 1):
        yy, xx = np.where(lab[area] == i)
        if len(xx) >= 4:
            cores.append((float(xx.mean() + area[1].start),
                          float(yy.mean() + area[0].start), int(np.ptp(yy))))
    groups = []
    for item in sorted(cores):
        if not groups or item[0] - groups[-1][0][0] > 2:
            groups.append([])
        groups[-1].append(item)
    xx = [int(median([c[0] for c in group]) + .5) for group in groups]
    splits = sorted(np.argsort(np.diff(xx))[-2:] + 1)
    for i, group in enumerate(groups):
        station = 1 + sum(i >= k for k in splits)
        x = xx[i]
        y = median([c[1] for c in group])
        # One connected tall core could conceal multiple centers.
        spread = max((span / 2 + .5 if span > 10 else 0) for _, _, span in group)
        stem = np.where(mask[:, x] & (redness[:, x-1:x+2].max(axis=1) > 35))[0]
        bar = (int(stem[0]), int(stem[-1])) if len(group) == 1 and not spread else None
        yield int(station), x, y, spread, bar, len(group)


def main(path):
    rgb = figure(path)
    for s, x, y, spread, bar, count in centers(rgb):
        print(s, x, f"{y:.2f}", count, spread, bar)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path)
    main(parser.parse_args().article)
