import argparse
import json
import os
from pathlib import Path
import numpy as np
from PIL import Image


def measure_image(img_path: str) -> dict:
    p = Path(img_path)
    im = Image.open(p).convert("RGB")
    w, h = im.size
    arr = np.asarray(im, dtype=np.float32) / 255.0

    # RGB channels
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    maxc = np.maximum(np.maximum(r, g), b)
    minc = np.minimum(np.minimum(r, g), b)
    v = maxc
    delta = maxc - minc
    s = np.where(maxc > 1e-6, delta / np.maximum(maxc, 1e-6), 0.0)

    # Filter out near-white / near-gray plain background pixels when measuring character palette
    fg_mask = (s > 0.06) | (v < 0.88)
    if np.sum(fg_mask) < 100:
        fg_mask = np.ones_like(v, dtype=bool)

    v_fg = v[fg_mask]
    s_fg = s[fg_mask]

    # Warmth index: R - B on mid-high value warm/skin-like pixels
    warm_diff = float(np.mean((r - b)[fg_mask]))
    skin_like_mask = fg_mask & (r > g) & (g > b * 0.85) & (v > 0.45) & (s > 0.08) & (s < 0.55)
    skin_ratio = float(np.mean(skin_like_mask))

    # Luminance for edge & gradient analysis (resize normalized short side = 768 for scale invariance)
    scale = 768.0 / min(w, h)
    nw, nh = max(64, int(round(w * scale))), max(64, int(round(h * scale)))
    im_norm = im.resize((nw, nh), Image.Resampling.BICUBIC)
    lum = np.asarray(im_norm.convert("L"), dtype=np.float32) / 255.0

    gx = np.abs(lum[:, 1:] - lum[:, :-1])
    gy = np.abs(lum[1:, :] - lum[:-1, :])
    grad = 0.5 * (gx[:-1, :] + gy[:, :-1])

    # Crisp lineart edges (strong local gradient > 0.12)
    line_edge_density = float(np.mean(grad > 0.12))
    # Hard cel-step transitions (0.035 < grad <= 0.12) vs smooth airbrush gradients (0.006 < grad <= 0.035)
    hard_cel_band = float(np.mean((grad > 0.035) & (grad <= 0.12)))
    smooth_airbrush_band = float(np.mean((grad > 0.006) & (grad <= 0.035)))
    cel_to_airbrush_ratio = round(hard_cel_band / max(smooth_airbrush_band, 1e-5), 4)

    # Specular highlight ratio (high brightness > 0.92 inside foreground or near high-contrast regions)
    highlight_ratio = float(np.mean((v > 0.92) & (s < 0.25) & fg_mask))

    aspect = round(w / h, 4)
    if abs(aspect - (9 / 16)) < 0.04:
        aspect_label = "9:16"
    elif abs(aspect - (16 / 9)) < 0.05:
        aspect_label = "16:9"
    else:
        aspect_label = f"{w}:{h}"

    return {
        "file": str(p.name),
        "path": str(p.resolve()),
        "width": w,
        "height": h,
        "aspect_ratio": aspect,
        "aspect_label": aspect_label,
        "fg_value_mean": round(float(np.mean(v_fg)), 4),
        "fg_value_p90": round(float(np.percentile(v_fg, 90)), 4),
        "fg_saturation_mean": round(float(np.mean(s_fg)), 4),
        "fg_saturation_p75": round(float(np.percentile(s_fg, 75)), 4),
        "warmth_rb_diff": round(warm_diff, 4),
        "warm_skin_pixel_ratio": round(skin_ratio, 4),
        "line_edge_density": round(line_edge_density, 4),
        "cel_to_airbrush_ratio": cel_to_airbrush_ratio,
        "highlight_ratio": round(highlight_ratio, 4),
    }


def main():
    parser = argparse.ArgumentParser(description="Quantitative comic/manhwa style measurement tool")
    parser.add_argument("targets", nargs="+", help="Image files or directories to measure")
    parser.add_argument("--out", default="", help="Optional JSON output path")
    args = parser.parse_args()

    exts = {".png", ".jpg", ".jpeg", ".webp"}
    files = []
    for t in args.targets:
        pt = Path(t)
        if pt.is_dir():
            for child in sorted(pt.rglob("*")):
                if child.suffix.lower() in exts:
                    files.append(child)
        elif pt.is_file() and pt.suffix.lower() in exts:
            files.append(pt)

    results = [measure_image(str(f)) for f in files]
    summary = {}
    if results:
        keys = [
            "fg_value_mean",
            "fg_saturation_mean",
            "warmth_rb_diff",
            "line_edge_density",
            "cel_to_airbrush_ratio",
            "highlight_ratio",
        ]
        summary = {
            "count": len(results),
            "means": {k: round(float(np.mean([r[k] for r in results])), 4) for k in keys},
            "stds": {k: round(float(np.std([r[k] for r in results])), 4) for k in keys},
        }

    payload = {"summary": summary, "images": results}
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
