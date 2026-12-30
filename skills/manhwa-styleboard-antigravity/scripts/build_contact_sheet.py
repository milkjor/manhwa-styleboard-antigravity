import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def make_contact_sheet(folder: str, metrics_json: str, out_path: str, cols: int = 5):
    folder_p = Path(folder)
    metrics_map = {}
    if metrics_json and Path(metrics_json).exists():
        data = json.loads(Path(metrics_json).read_text(encoding="utf-8"))
        for item in data.get("images", []):
            metrics_map[item["file"]] = item

    exts = {".jpg", ".jpeg", ".png", ".webp"}
    files = [f for f in sorted(folder_p.iterdir()) if f.suffix.lower() in exts]
    if not files:
        print(f"No images in {folder}")
        return

    cell_w, cell_h = 300, 420
    label_h = 54
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (24, 26, 32))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for idx, f in enumerate(files):
        r, c = divmod(idx, cols)
        x0 = c * cell_w
        y0 = r * (cell_h + label_h)
        try:
            im = Image.open(f).convert("RGB")
            ow, oh = im.size
            im.thumbnail((cell_w - 12, cell_h - 12), Image.Resampling.LANCZOS)
            ix = x0 + (cell_w - im.width) // 2
            iy = y0 + (cell_h - im.height) // 2
            sheet.paste(im, (ix, iy))
            m = metrics_map.get(f.name, {})
            line1 = f"[{idx+1:02d}] {f.name[:24]} ({ow}x{oh})"
            line2 = (
                f"V:{m.get('fg_value_mean','?')} S:{m.get('fg_saturation_mean','?')} "
                f"E:{m.get('line_edge_density','?')} C/A:{m.get('cel_to_airbrush_ratio','?')}"
            )
            draw.rectangle([x0 + 4, y0 + cell_h, x0 + cell_w - 4, y0 + cell_h + label_h - 4], fill=(36, 40, 48))
            draw.text((x0 + 10, y0 + cell_h + 6), line1, fill=(255, 230, 140), font=font)
            draw.text((x0 + 10, y0 + cell_h + 24), line2, fill=(200, 215, 235), font=font)
        except Exception as e:
            draw.text((x0 + 10, y0 + 20), f"ERR {f.name}: {e}", fill=(255, 100, 100), font=font)

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, quality=90)
    print(f"Saved contact sheet ({len(files)} imgs) -> {out_path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", required=True)
    ap.add_argument("--metrics", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--cols", type=int, default=5)
    args = ap.parse_args()
    make_contact_sheet(args.folder, args.metrics, args.out, args.cols)
