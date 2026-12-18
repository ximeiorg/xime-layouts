#!/usr/bin/env python3
"""从真机截图生成键盘布局预览 SVG。

思路：不手画键盘。截图里的键位（行高、键宽、留白、圆角、配色）才是真机效果，
所以逐行扫描出每个键的矩形，取键帽底色，再用各布局的键位表补上键面文字，
最后输出一个可无限缩放的 SVG。改布局后重新截一张图、重跑本脚本即可。

用法：
    python3 scripts/gen-preview-svg.py              # 生成全部
    python3 scripts/gen-preview-svg.py sougou       # 只生成指定布局

依赖：Pillow、numpy（`pip install pillow numpy`）。
输出：previews/<id>.svg
"""
from __future__ import annotations

import sys
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "previews"

# 键面 token：这三个按矢量图标画，其余按文字画

# 键盘图标直接取 App 里用的那套 VectorDrawable 数据（androidx.compose.material:
# material-icons-extended 1.7.8，Apache-2.0）：shift = TwoTone.KeyboardControlKey、
# delete = AutoMirrored.Filled.Backspace、globe = Filled.Language。24×24 视图，
# ink 是图标实际着墨的范围（用于按真机比例缩放并对齐键面中心）。
MATERIAL_ICONS = {
    "shift": dict(
        ink=(5.0, 5.0, 14.0, 8.41),
        ink_ratio=(0.24, 0.16),
        d="M 5.0 12.0 l 1.41 1.41 l 5.59 -5.58 l 5.59 5.58 l 1.41 -1.41 l -7.0 -7.0 Z",
    ),
    "delete": dict(
        ink=(0.0, 3.0, 24.0, 18.0),
        ink_ratio=(0.42, 0.55),
        d="M 22.0 3.0 L 7.0 3.0 c -0.69 0.0 -1.23 0.35 -1.59 0.88 L 0.0 12.0 l 5.41 8.11 "
          "c 0.36 0.53 0.9 0.89 1.59 0.89 h 15.0 c 1.1 0.0 2.0 -0.9 2.0 -2.0 L 24.0 5.0 "
          "c 0.0 -1.1 -0.9 -2.0 -2.0 -2.0 Z M 19.0 15.59 L 17.59 17.0 L 14.0 13.41 L 10.41 17.0 "
          "L 9.0 15.59 L 12.59 12.0 L 9.0 8.41 L 10.41 7.0 L 14.0 10.59 L 17.59 7.0 L 19.0 8.41 "
          "L 15.41 12.0 L 19.0 15.59 Z",
    ),
    "globe": dict(
        ink=(2.0, 2.0, 20.0, 20.0),
        ink_ratio=(0.44, 0.44),
        d="M 11.99 2.0 C 6.47 2.0 2.0 6.48 2.0 12.0 s 4.47 10.0 9.99 10.0 C 17.52 22.0 22.0 17.52 "
          "22.0 12.0 S 17.52 2.0 11.99 2.0 Z M 18.92 8.0 h -2.95 c -0.32 -1.25 -0.78 -2.45 -1.38 -3.56 "
          "c 1.84 0.63 3.37 1.91 4.33 3.56 Z M 12.0 4.04 c 0.83 1.2 1.48 2.53 1.91 3.96 h -3.82 "
          "c 0.43 -1.43 1.08 -2.76 1.91 -3.96 Z M 4.26 14.0 C 4.1 13.36 4.0 12.69 4.0 12.0 "
          "s 0.1 -1.36 0.26 -2.0 h 3.38 c -0.08 0.66 -0.14 1.32 -0.14 2.0 c 0.0 0.68 0.06 1.34 0.14 2.0 "
          "L 4.26 14.0 Z M 5.08 16.0 h 2.95 c 0.32 1.25 0.78 2.45 1.38 3.56 c -1.84 -0.63 -3.37 -1.9 "
          "-4.33 -3.56 Z M 8.03 8.0 L 5.08 8.0 c 0.96 -1.66 2.49 -2.93 4.33 -3.56 C 8.81 5.55 8.35 6.75 "
          "8.03 8.0 Z M 12.0 19.96 c -0.83 -1.2 -1.48 -2.53 -1.91 -3.96 h 3.82 c -0.43 1.43 -1.08 2.76 "
          "-1.91 3.96 Z M 14.34 14.0 L 9.66 14.0 c -0.09 -0.66 -0.16 -1.32 -0.16 -2.0 c 0.0 -0.68 "
          "0.07 -1.35 0.16 -2.0 h 4.68 c 0.09 0.65 0.16 1.32 0.16 2.0 c 0.0 0.68 -0.07 1.34 -0.16 2.0 Z "
          "M 14.59 19.56 c 0.6 -1.11 1.06 -2.31 1.38 -3.56 h 2.95 c -0.96 1.65 -2.49 2.93 -4.33 3.56 Z "
          "M 16.36 14.0 c 0.08 -0.66 0.14 -1.32 0.14 -2.0 c 0.0 -0.68 -0.06 -1.34 -0.14 -2.0 h 3.38 "
          "c 0.16 0.64 0.26 1.31 0.26 2.0 s -0.1 1.36 -0.26 2.0 h -3.38 Z",
    ),
}

def icon_svg(token: str, cx: float, cy: float, kw: float, kh: float, color: str) -> str:
    """把 24×24 的 Material 图标按真机比例缩放、居中画到键面上。"""
    icon = MATERIAL_ICONS[token]
    ix, iy, iw, ih = icon["ink"]
    rw, rh = icon["ink_ratio"]
    scale = min(rw * kw / iw, rh * kh / ih)
    tx = cx - scale * (ix + iw / 2)
    ty = cy - scale * (iy + ih / 2)
    return (f'<path d="{icon["d"]}" fill="{color}" fill-rule="nonzero" '
            f'transform="translate({tx:.2f} {ty:.2f}) scale({scale:.4f})"/>')


# 各布局：截图取自 Xime 自己的渲染（设置页测试框逐个应用布局后截屏），
# 键位/间距/配色即真实效果，不再依赖别家 App 的截图。
# crop 统一框住键盘四行键（Xime 的键盘区位置固定）。
XIME_SHOT_DIR = "previews/src"
CROP = (0, 1820, 1272, 2680)

LAYOUTS: dict[str, dict] = {
    "default": dict(
        image=f"{XIME_SHOT_DIR}/xime_default.png",
        crop=CROP,
        rows=[
            list("qwertyuiop"),
            list("asdfghjkl"),
            ["shift", *"zxcvbnm", "delete"],
            ["?123", "，", "空格", "globe", "换行"],
        ],
        hints=[
            list("1234567890"),
            ["~", "/", ":", ";", "“", "”", "-", "(", ")"],
            ["*", "@", "`", "?", "!", "%", "#"],
            None,
        ],
    ),
    "sougou": dict(
        image=f"{XIME_SHOT_DIR}/xime_sougou.png",
        crop=CROP,
        rows=[
            list("qwertyuiop"),
            list("asdfghjkl"),
            ["shift", *"zxcvbnm", "delete"],
            ["符", "123", "，", "空格", "。", "globe", "换行"],
        ],
        hints=[
            list("1234567890"),
            ["~", "!", "@", "#", "%", "“", "”", "*", "?"],
            ["(", ")", "-", "~", ":", ";", "/"],
            None,
        ],
    ),
    "wetype": dict(
        image=f"{XIME_SHOT_DIR}/xime_wetype.png",
        crop=CROP,
        rows=[
            list("qwertyuiop"),
            list("asdfghjkl"),
            ["shift", *"zxcvbnm", "delete"],
            ["123", "，", "空格", "globe", "换行"],
        ],
        hints=[
            list("1234567890"),
            ["-", "/", ":", ";", "(", ")", "~", '"', '"'],
            ["@", ".", "#", ",", "?", "!", "…"],
            None,
        ],
    ),
    "gboard": dict(
        image=f"{XIME_SHOT_DIR}/xime_gboard.png",
        crop=CROP,
        rows=[
            list("qwertyuiop"),
            list("asdfghjkl"),
            ["shift", *"zxcvbnm", "delete"],
            ["?123", "，", "globe", "空格", "。", "换行"],
        ],
        hints=[
            list("1234567890"),
            ["!", "@", "#", "$", "%", "^", "&", "(", ")"],
            ["|", "*", "\\", "?", "-", "-", "+"],
            None,
        ],
    ),
}


def load(path: Path, crop: tuple[int, int, int, int]):
    im = Image.open(path).convert("RGB").crop(crop)
    return im, np.asarray(im).astype(int)


def row_background(a: np.ndarray) -> np.ndarray:
    """逐行底色：键盘左右留白永远是底色，用它抵消纵向渐变。"""
    h, w, _ = a.shape
    margins = np.concatenate([a[:, 0:5], a[:, w - 5 : w]], axis=1)
    return np.median(margins, axis=1).astype(int)


def segment(a: np.ndarray):
    """扫描出 [行(上下界, 键的左右界列表)]。"""
    h, w, _ = a.shape
    mask = np.abs(a - row_background(a)[:, None, :]).sum(axis=2) > 18
    density_y = mask.sum(axis=1) / w

    bands, y = [], 0
    while y < h:
        if density_y[y] > 0.30:
            y0 = y
            while y < h and density_y[y] > 0.05:
                y += 1
            bands.append((y0, y))
        else:
            y += 1
    bands = [b for b in bands if b[1] - b[0] > 40]

    rows = []
    for y0, y1 in bands:
        band = mask[y0:y1]
        density_x = band.sum(axis=0) / (y1 - y0)
        keys, x = [], 0
        while x < w:
            if density_x[x] > 0.5:
                x0 = x
                while x < w and density_x[x] > 0.25:
                    x += 1
                keys.append((x0, x))
            else:
                x += 1
        keys = [k for k in keys if k[1] - k[0] > 20]
        if keys:
            rows.append((y0, y1, keys))
    return rows


def key_color(a: np.ndarray, x0: int, y0: int, x1: int, y1: int) -> tuple[int, int, int]:
    """键帽底色：取离边框 4px 的一圈（文字/图标都在中间，圈上干净）。"""
    pad = 4
    inner = a[y0 + pad : y1 - pad, x0 + pad : x1 - pad]
    ih, iw = inner.shape[:2]
    mx, my = max(1, iw // 6), max(1, ih // 6)
    ring = np.concatenate([
        inner[0:my].reshape(-1, 3),
        inner[ih - my :].reshape(-1, 3),
        inner[:, 0:mx].reshape(-1, 3),
        inner[:, iw - mx :].reshape(-1, 3),
    ])
    colors, counts = np.unique(ring, axis=0, return_counts=True)
    return tuple(int(c) for c in colors[counts.argmax()])


def refine_key(a: np.ndarray, x0: int, y0: int, x1: int, y1: int):
    """把分割出的键框扩到键帽真实边界。

    行/列密度阈值会把圆角键的上下两端削掉几个像素，导致 bbox 比真机小、
    圆角算出来偏小；这里沿键中心向外逐像素扩展，直到碰到键间底色。
    """
    key = a[(y0 + y1) // 2, (x0 + x1) // 2]
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    h, w, _ = a.shape

    def same(y, x):
        return np.abs(a[y, x] - key).sum() < 25

    # 最多外扩 8px：圆角键被密度阈值削掉的就这么多，再往外会吃掉行间距、
    # 把相邻行连成一块（曾出现空格键被拉成 368px 高）
    limit = 8
    for _ in range(limit):
        if y0 <= 0 or not same(y0 - 1, cx):
            break
        y0 -= 1
    for _ in range(limit):
        if y1 >= h - 1 or not same(y1 + 1, cx):
            break
        y1 += 1
    for _ in range(limit):
        if x0 <= 0 or not same(cy, x0 - 1):
            break
        x0 -= 1
    for _ in range(limit):
        if x1 >= w - 1 or not same(cy, x1 + 1):
            break
        x1 += 1
    return x0, y0, x1, y1


def corner_radius(a: np.ndarray, bg: np.ndarray, x0: int, y0: int, x1: int, y1: int) -> int:
    """圆角半径。

    用键帽「最上面一行的着墨宽度」反推：圆角矩形的顶行只剩中间一段，
    长度 = 键宽 − 2r，所以 r = (键宽 − 顶行长度) / 2。比沿对角线量稳，
    胶囊键（?123 / 换行）也能直接量到 r = 键高/2。
    """
    key_color_px = a[(y0 + y1) // 2, (x0 + x1) // 2]
    kw, kh = x1 - x0, y1 - y0
    best = None
    for dy in range(0, 6):
        row = a[y0 + dy, x0:x1]
        inside = np.where(np.abs(row - key_color_px).sum(axis=1) < 25)[0]
        if len(inside) == 0:
            continue
        run = int(inside.max() - inside.min() + 1)
        if best is None or run < best:
            best = run
    if best is None:
        return 12
    r = round((kw - best) / 2)
    return max(2, min(r, kh // 2, kw // 2))


def luminance(rgb) -> float:
    return 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]


FONT = "Helvetica Neue, Roboto, Arial, Noto Sans CJK SC, PingFang SC, sans-serif"


def build(layout_id: str, spec: dict) -> Path:
    im, a = load(ROOT / spec["image"], spec["crop"])
    h, w, _ = a.shape
    rows = segment(a)
    rows = [r for r in rows if len(r[2]) >= 4][-4:]
    if len(rows) != 4:
        raise SystemExit(f"{layout_id}: 识别到 {len(rows)} 行键，预期 4 行（检查 crop 区域）")

    bg = row_background(a)

    # 先把每行的键扩到真实边界（含被密度阈值削掉的圆角两端）
    refined = []
    for ri, (y0, y1, keys) in enumerate(rows):
        labels = spec["rows"][ri]
        if len(labels) != len(keys):
            raise SystemExit(
                f"{layout_id}: 第 {ri + 1} 行识别到 {len(keys)} 个键，键位表给了 {len(labels)} 个"
            )
        refined.append([refine_key(a, kx0, y0, kx1, y1) for (kx0, kx1) in keys])

    # 画布按键区外接框 + 四周留白：键帽不贴边，缩到卡片里也不会顶到圆角
    content_x0 = min(k[0] for ks in refined for k in ks)
    content_x1 = max(k[2] for ks in refined for k in ks)
    content_y0 = min(k[1] for ks in refined for k in ks)
    content_y1 = max(k[3] for ks in refined for k in ks)
    pad = round((content_x1 - content_x0) * 0.035)
    left, top = content_x0 - pad, content_y0 - pad
    canvas_w = (content_x1 - content_x0) + pad * 2
    canvas_h = (content_y1 - content_y0) + pad * 2
    bg_top, bg_bottom = bg[max(0, top)], bg[min(h - 1, top + canvas_h - 1)]

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas_w}" height="{canvas_h}" '
        f'viewBox="0 0 {canvas_w} {canvas_h}">',
        "<defs><linearGradient id=\"bg\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\">"
        f'<stop offset="0" stop-color="#{bg_top[0]:02X}{bg_top[1]:02X}{bg_top[2]:02X}"/>'
        f'<stop offset="1" stop-color="#{bg_bottom[0]:02X}{bg_bottom[1]:02X}{bg_bottom[2]:02X}"/>'
        "</linearGradient></defs>",
        f'<rect width="{canvas_w}" height="{canvas_h}" fill="url(#bg)"/>',
    ]

    for ri, keys in enumerate(refined):
        labels = spec["rows"][ri]
        hints = (spec.get("hints") or [None] * 4)[ri]
        for ki, (x0, y0, x1, y1) in enumerate(keys):
            color = key_color(a, x0, y0, x1, y1)
            radius = corner_radius(a, bg[y0], x0, y0, x1, y1)
            fg = "#1B1B1F" if luminance(color) > 140 else "#FFFFFF"
            kh, kw = y1 - y0, x1 - x0
            cy = y0 - top + kh / 2
            cx = x0 - left + kw / 2
            out.append(
                f'<rect x="{x0 - left}" y="{y0 - top}" width="{kw}" height="{kh}" rx="{radius}" '
                f'fill="#{color[0]:02X}{color[1]:02X}{color[2]:02X}"/>'
            )
            token = labels[ki]
            if token in MATERIAL_ICONS:
                out.append(icon_svg(token, cx, cy, kw, kh, fg))
            else:
                single = len(token) == 1
                fs = kh * (0.42 if single else 0.32)
                out.append(
                    f'<text x="{cx:.0f}" y="{cy + (kh * 0.06 if single else 0):.0f}" '
                    f'font-size="{fs:.1f}" fill="{fg}" font-family="{FONT}" '
                    f'text-anchor="middle" dominant-baseline="central">{escape(token)}</text>'
                )
            if hints and ki < len(hints):
                out.append(
                    f'<text x="{cx:.0f}" y="{y0 - top + kh * 0.17:.0f}" font-size="{kh * 0.17:.1f}" '
                    f'fill="{fg}" fill-opacity="0.55" font-family="{FONT}" text-anchor="middle" '
                    f'dominant-baseline="central">{escape(hints[ki])}</text>'
                )

    out.append("</svg>")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUT_DIR / f"{layout_id}.svg"
    target.write_text("".join(out), encoding="utf-8")
    print(f"wrote {target.relative_to(ROOT)} ({target.stat().st_size} bytes)")
    return target


def main(argv: list[str]) -> int:
    wanted = argv[1:] or list(LAYOUTS)
    unknown = [w for w in wanted if w not in LAYOUTS]
    if unknown:
        print(f"unknown layout(s): {', '.join(unknown)}", file=sys.stderr)
        return 2
    for layout_id in wanted:
        build(layout_id, LAYOUTS[layout_id])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
