#!/usr/bin/env python3
"""Ouyang M2 Color-Block Desensitization Tool (色块洗图法 · 反重力专版).
Abstracts any reference composition image into pure broad color-and-lighting blocks
(stripping original copyrighted lineart/details) so it can be paired with an extracted
Midjourney `--p` moodboard code to render 100% original style-matched artwork.
"""
import argparse
from pathlib import Path
from PIL import Image, ImageFilter


def color_block_wash(in_path: str, out_path: str, colors: int = 10, blur_radius: int = 14):
    im = Image.open(in_path).convert("RGB")
    w, h = im.size
    # Downsample -> heavy bilateral-like median + Gaussian smoothing -> palette quantize -> upscale
    small_w = max(96, w // 6)
    small_h = max(96, h // 6)
    small = im.resize((small_w, small_h), Image.Resampling.BILINEAR)
    small = small.filter(ImageFilter.MedianFilter(size=7))
    small = small.filter(ImageFilter.GaussianBlur(radius=max(2, blur_radius // 6)))
    quant = small.quantize(colors=colors, method=Image.Quantize.MEDIANCUT).convert("RGB")
    washed = quant.resize((w, h), Image.Resampling.NEAREST).filter(ImageFilter.MedianFilter(size=5))
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    washed.save(out_path, format="PNG")
    print(f"[OK] Color-block washed composition saved -> {Path(out_path).resolve()}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Abstract an image into broad color blocks for MJ --p re-rendering")
    ap.add_argument("--input", "-i", required=True, help="Input reference image path")
    ap.add_argument("--output", "-o", required=True, help="Output color-block PNG path")
    ap.add_argument("--colors", type=int, default=10, help="Number of broad color clusters (default: 10)")
    args = ap.parse_args()
    color_block_wash(args.input, args.output, colors=args.colors)
