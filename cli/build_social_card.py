#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成社交分享卡片（og:image / GitHub social preview）。

输出:
    docs/og.png            1200×630  —— 通用社交卡（微信/X/知乎/Telegram）
    docs/social-preview.png 1280×640 —— GitHub Settings → Social preview 专用

用法:
    python cli/build_social_card.py
依赖: Pillow + Noto CJK 字体
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DOCS = os.path.join(ROOT, "docs")

FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-{w}.ttc",
]

BG, BG2 = (11, 14, 20), (18, 22, 31)
LINE = (36, 43, 58)
FG, DIM, DIM2 = (232, 237, 245), (152, 162, 182), (107, 118, 136)
ACCENT, OK, BAD = (255, 150, 69), (74, 222, 128), (248, 113, 113)


def font(size, bold=True):
    w = "Bold" if bold else "Regular"
    for pat in FONT_CANDIDATES:
        p = pat.format(w=w)
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size, index=0)
            except Exception:
                continue
    sys.exit("找不到中文字体，请安装 Noto Sans CJK")


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def card(W, H, path, github=False):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    s = W / 1200.0  # 缩放基准

    # 顶部渐晕
    for i in range(int(150 * s)):
        a = 1 - i / (150 * s)
        c = tuple(int(BG[j] + (ACCENT[j] - BG[j]) * 0.055 * a) for j in range(3))
        d.line([(0, i), (W, i)], fill=c)

    pad = int(72 * s)
    y = int((58 if github else 52) * s)

    # 标题
    f_title = font(int(104 * s))
    d.text((pad, y), "人味", font=f_title, fill=FG)
    tw = d.textlength("人味", font=f_title)
    f_en = font(int(30 * s), False)
    d.text((pad + tw + int(26 * s), y + int(52 * s)), "R E N W E I", font=f_en, fill=DIM2)
    y += int(132 * s)

    # 主张
    f_tag = font(int(46 * s))
    d.text((pad, y), "AI 味减法，人味加法", font=f_tag, fill=ACCENT)
    y += int(72 * s)

    # 副标题
    f_sub = font(int(29 * s), False)
    d.text((pad, y), "书稿级中文去 AI 味 —— 别人的 humanizer 改段落，人味管一整本书", font=f_sub, fill=DIM)
    y += int(62 * s)

    # 对比条：AI 写 / 人写
    bh = int(76 * s)
    bw = int((W - pad * 2 - 18 * s) / 2)
    f_lbl = font(int(20 * s), False)
    f_txt = font(int(23 * s), False)

    rrect(d, [pad, y, pad + bw, y + bh], int(10 * s), fill=BG2, outline=(70, 40, 40))
    d.text((pad + int(20 * s), y + int(14 * s)), "AI 写", font=f_lbl, fill=BAD)
    d.text((pad + int(20 * s), y + int(40 * s)), "发挥着不可或缺的关键作用…", font=f_txt, fill=DIM2)

    x2 = pad + bw + int(18 * s)
    rrect(d, [x2, y, x2 + bw, y + bh], int(10 * s), fill=BG2, outline=(40, 74, 52))
    d.text((x2 + int(20 * s), y + int(14 * s)), "人写", font=f_lbl, fill=OK)
    d.text((x2 + int(20 * s), y + int(40 * s)), "1.8 岁。不是神话，是数据。", font=f_txt, fill=FG)
    y += bh + int(34 * s)

    # 数据条
    f_num = font(int(38 * s))
    f_cap = font(int(19 * s), False)
    stats = [("51", "条规则"), ("9", "大维度"), ("100%", "检测召回"), ("MIT", "开源")]
    x = pad
    for n, c in stats:
        d.text((x, y), n, font=f_num, fill=FG)
        nw = d.textlength(n, font=f_num)
        d.text((x + nw + int(10 * s), y + int(16 * s)), c, font=f_cap, fill=DIM2)
        x += nw + d.textlength(c, font=f_cap) + int(56 * s)

    # 底部
    d.line([(pad, H - int(78 * s)), (W - pad, H - int(78 * s))], fill=LINE, width=1)
    f_foot = font(int(22 * s), False)
    d.text((pad, H - int(56 * s)), "github.com/dbhosbu-dotcom/renwei", font=f_foot, fill=DIM)
    r = "长上下文一致性 · 确定性检测 · 小说 profile"
    d.text((W - pad - d.textlength(r, font=f_foot), H - int(56 * s)), r, font=f_foot, fill=DIM2)

    img.save(path, "PNG", optimize=True)
    print(f"  {os.path.relpath(path, ROOT)}  {W}×{H}  {os.path.getsize(path)//1024} KB")


if __name__ == "__main__":
    os.makedirs(DOCS, exist_ok=True)
    print("生成社交分享卡片:")
    card(1200, 630, os.path.join(DOCS, "og.png"))
    card(1280, 640, os.path.join(DOCS, "social-preview.png"), github=True)
