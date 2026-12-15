# -*- coding: utf-8 -*-
"""Hayotiy qisqa video (20–35 s): hayot.py <kalit> <tts_out_dir> <chiqish.mp4> [--preview SONIYA]

Effektlar: birinchi kadrdanoq rangli ilmoq-savol, gapirayotgan obrazga kamera yaqinlashishi,
kartochkalar sakrab chiqishi (pop) va qatorlar navbat bilan, karaoke-subtitr (aytilayotgan so‘z oltin rangda),
yuqorida progress chizig‘i, bokeh zarrachalar, yakunda obuna kartasi; ovoz ostida yumshoq musiqa
(ovoz paytida pasayadi) va whoosh/pop/ding tovush effektlari. 1080×1920, 60 fps.
"""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import render as R
import hayot_spec as HS
from render import D, W, H, S, OUT, SKIN, PINK, font, wrap, eye, mouth, desk, mic, dur

FPS = 60
SR = 48000
BORDO = (122, 20, 40)
GOLD = (222, 172, 58)
GOLD_L = (250, 214, 120)
INK = (44, 22, 24)
WHITE = (255, 252, 246)

PALETTES = {
    "teal":     dict(top=(214, 238, 234), bot=(186, 222, 214), floor=(170, 206, 196), line=(110, 165, 152), cur=(36, 108, 110), frame=(236, 248, 244)),
    "lavender": dict(top=(234, 228, 248), bot=(212, 202, 238), floor=(200, 190, 230), line=(146, 126, 190), cur=(108, 78, 150), frame=(246, 240, 252)),
    "peach":    dict(top=(255, 234, 216), bot=(250, 214, 190), floor=(242, 200, 172), line=(212, 148, 108), cur=(186, 86, 58), frame=(255, 244, 232)),
    "mint":     dict(top=(226, 244, 222), bot=(204, 232, 198), floor=(190, 222, 184), line=(120, 170, 110), cur=(60, 120, 70), frame=(242, 252, 238)),
    "sky":      dict(top=(220, 236, 252), bot=(196, 220, 246), floor=(184, 208, 238), line=(110, 150, 200), cur=(46, 86, 150), frame=(238, 246, 255)),
}


# ---------------------------------------------------------------- sahna
def background(p):
    ys = np.linspace(0, 1, H * S)[:, None]
    top, bot = np.array(p["top"]), np.array(p["bot"])
    grad = (top * (1 - ys) + bot * ys).astype(np.uint8)
    img = Image.fromarray(np.repeat(grad[:, None, :], W * S, axis=1))
    d = D(img)
    d.rect(0, 1185, W, 1600, p["floor"], outline=None)
    d.line([(0, 1185), (W, 1185)], fill=p["line"], w=5)
    # devordagi tarozi belgisi (ramkada)
    d.rect(55, 1010, 295, 1200, p["frame"], w=5, r=10)
    d.line([(175, 1040), (175, 1165)], w=6)
    d.line([(110, 1070), (240, 1070)], w=6)
    d.ell(175, 1170, 46, 10, (200, 160, 90), w=4)
    for cx in (110, 240):
        d.line([(cx, 1070), (cx - 26, 1120)], w=4)
        d.line([(cx, 1070), (cx + 26, 1120)], w=4)
        d.chord(cx, 1118, 30, 16, 0, 180, GOLD, w=4)
    # deraza va parda
    d.rect(712, 1020, 1040, 1330, (200, 228, 246), w=5)
    d.rect(866, 1020, 882, 1330, (250, 250, 250), outline=None)
    d.rect(712, 1160, 1040, 1174, (250, 250, 250), outline=None)
    d.rect(693, 1020, 768, 1345, p["cur"], outline=None)
    d.rect(982, 1020, 1058, 1345, p["cur"], outline=None)
    # gul
    for (lx, ly, rx, ry) in [(55, 1310, 38, 22), (125, 1290, 34, 20), (10, 1368, 30, 20), (175, 1330, 30, 18)]:
        d.line([(132, 1450), (lx, ly)], fill=(60, 110, 70), w=5)
        d.ell(lx, ly, rx, ry, (62, 122, 80), w=4)
    d.poly([(84, 1445), (182, 1445), (170, 1530), (96, 1530)], (205, 108, 70), w=4)
    return img


def boy(d, blink, m):
    hx, hy = 285, 1275
    d.ell(285, 1585, 205, 105, (34, 74, 60), w=5)            # to‘q yashil jilet
    d.poly([(235, 1485), (335, 1485), (285, 1570)], (252, 250, 244), w=5)
    d.poly([(274, 1500), (296, 1500), (302, 1570), (268, 1570)], BORDO, w=4)
    d.rect(252, 1385, 318, 1490, SKIN, w=5)
    d.ell(hx - 122, hy + 12, 18, 28, SKIN, w=5)
    d.ell(hx + 122, hy + 12, 18, 28, SKIN, w=5)
    d.ell(hx, hy, 122, 142, SKIN, w=5)
    d.chord(hx, hy - 6, 131, 152, 197, 343, (40, 28, 24), w=5)
    d.arc(hx - 50, hy - 30, 30, 14, 200, 340, w=6)
    d.arc(hx + 50, hy - 30, 30, 14, 200, 340, w=6)
    eye(d, hx - 50, hy + 10, blink)
    eye(d, hx + 50, hy + 10, blink)
    d.ell(hx - 76, hy + 72, 26, 15, PINK, outline=None)
    d.ell(hx + 76, hy + 72, 26, 15, PINK, outline=None)
    mouth(d, hx, hy + 92, m)


def plates(bg):
    """(yigit blink, qiz blink, yigit og‘iz, qiz og‘iz, qo‘l) -> RGB kadr."""
    out = {}
    for bb in (0, 1):
        for gb in (0, 1):
            for bm in (0, 1, 2):
                for gm in (0, 1, 2):
                    for hand in (0, 1):
                        img = bg.copy()
                        d = D(img)
                        boy(d, bb, bm)
                        R.girl(d, gb, gm, hand * 14)
                        desk(d)
                        mic(d, 438)
                        mic(d, 650)
                        out[(bb, gb, bm, gm, hand)] = img.resize((W, H), Image.LANCZOS)
    return out


# ---------------------------------------------------------------- UI qatlamlari
def canvas(w, h):
    img = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def down(img, w, h):
    return img.resize((w, h), Image.LANCZOS)


def stroke_text(d, xy, text, f, fill, stroke, sw, shadow=True, anchor="mm"):
    x, y = xy
    if shadow:
        d.text((x + 7 * S, y + 9 * S), text, font=f, anchor=anchor, fill=(0, 0, 0, 70), stroke_width=sw, stroke_fill=(0, 0, 0, 70))
    d.text((x, y), text, font=f, anchor=anchor, fill=fill, stroke_width=sw, stroke_fill=stroke)


def fit(d, text, size, maxw, weight="ExtraBold"):
    f = font(size * S, weight)
    while d.textlength(text, font=f) > maxw * S and size > 30:
        size -= 3
        f = font(size * S, weight)
    return f, size


def header_layer(topic):
    img, d = canvas(W, 170)
    f = font(44 * S, "ExtraBold")
    t1 = "QONUN SHARHI"
    w1 = d.textlength(t1, font=f) + 70 * S
    d.rounded_rectangle([40 * S, 52 * S, 40 * S + w1, 138 * S], radius=43 * S, fill=BORDO + (255,), outline=GOLD + (255,), width=5 * S)
    d.text((40 * S + w1 / 2, 97 * S), t1, font=f, anchor="mm", fill=GOLD_L)
    w2 = d.textlength(topic, font=f) + 70 * S
    x2 = (W - 40) * S - w2
    d.rounded_rectangle([x2, 52 * S, x2 + w2, 138 * S], radius=43 * S, fill=GOLD + (255,), outline=BORDO + (255,), width=5 * S)
    d.text((x2 + w2 / 2, 97 * S), topic, font=f, anchor="mm", fill=BORDO)
    return down(img, W, 170)


HOOK_BOX = (30, 190, 1050, 900)


def hook_layer(text):
    x0, y0, x1, y1 = HOOK_BOX
    w, h = x1 - x0, y1 - y0
    img, d = canvas(w, h)
    lines = text.split("\n")
    size = 150
    f, size = fit(d, max(lines, key=len), size, w - 170)
    lh = size * 1.12 * S
    # «SAVOL» belgisi
    pf = font(52 * S, "ExtraBold")
    pw = d.textlength("SAVOL", font=pf) + 80 * S
    cy = h * S / 2 - (len(lines) - 1) * lh / 2
    py = cy - lh / 2 - 70 * S
    d.rounded_rectangle([w * S / 2 - pw / 2, py - 44 * S, w * S / 2 + pw / 2, py + 44 * S], radius=44 * S, fill=GOLD, outline=BORDO, width=5 * S)
    d.text((w * S / 2, py + 2 * S), "SAVOL", font=pf, anchor="mm", fill=BORDO)
    for i, l in enumerate(lines):
        stroke_text(d, (w * S / 2, cy + i * lh), l, f, WHITE, BORDO, int(16 * S))
    return down(img, w, h)


CARD = (50, 230, 1030, 960)


def card_layers(c):
    """Kartochka: qatorlar navbat bilan chiqishi uchun [k ta qator ko‘rinadigan rasm]."""
    x0, y0, x1, y1 = CARD
    w, h = x1 - x0, y1 - y0
    items = c.get("rows") or c.get("steps") or []
    states = []
    for k in range(0, max(len(items), 1) + 1 if items else 2):
        img, d = canvas(w, h)
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([20 * S, 26 * S, (w - 4) * S, (h - 4) * S], radius=44 * S, fill=(60, 20, 20, 80))
        img.alpha_composite(sh)
        d.rounded_rectangle([4 * S, 4 * S, (w - 20) * S, (h - 26) * S], radius=44 * S, fill=WHITE, outline=BORDO, width=8 * S)
        cw = (w - 24) * S
        # pill
        pf, _ = fit(d, c["pill"], 50, w - 160)
        pw = d.textlength(c["pill"], font=pf) + 90 * S
        d.rounded_rectangle([cw / 2 - pw / 2, 46 * S, cw / 2 + pw / 2, 136 * S], radius=45 * S, fill=BORDO, outline=GOLD, width=5 * S)
        d.text((cw / 2, 92 * S), c["pill"], font=pf, anchor="mm", fill=GOLD_L)
        top, bot = 175 * S, (h - 60) * S
        if "rows" in c:
            n = len(c["rows"])
            rh = (bot - top - (60 * S if c.get("note") else 0)) / n
            for i, (lab, val) in enumerate(c["rows"][:k]):
                cy = top + rh * (i + 0.5)
                d.rounded_rectangle([60 * S, cy - rh * 0.40, cw - 60 * S, cy + rh * 0.40], radius=30 * S, fill=(252, 240, 214), outline=GOLD, width=4 * S)
                d.text((110 * S, cy), lab, font=font(70 * S, "ExtraBold"), anchor="lm", fill=INK)
                # qiymat yorliq ustiga chiqib ketmasligi uchun bo‘sh joyga moslab kichraytiriladi
                labw = d.textlength(lab, font=font(70 * S, "ExtraBold")) / S
                vf, _ = fit(d, val, 110, max(200, (cw / S) - 120 - 110 - labw - 50))
                stroke_text(d, (cw - 120 * S, cy), val, vf, BORDO, GOLD_L, int(6 * S), shadow=False, anchor="rm")
            if c.get("note") and k >= n:
                d.text((cw / 2, bot - 10 * S), c["note"], font=font(46 * S, "Bold"), anchor="mm", fill=(110, 70, 60))
        elif "steps" in c:
            n = len(c["steps"])
            rh = (bot - top) / n
            for i, st in enumerate(c["steps"][:k]):
                cy = top + rh * (i + 0.5)
                d.ellipse([70 * S, cy - 52 * S, 174 * S, cy + 52 * S], fill=GOLD, outline=BORDO, width=5 * S)
                d.text((122 * S, cy + 3 * S), str(i + 1), font=font(66 * S, "ExtraBold"), anchor="mm", fill=BORDO)
                f = font(56 * S, "Bold")
                ls = wrap(d, st, f, (w - 290) * S)
                if len(ls) > 2:
                    f = font(48 * S, "Bold")
                    ls = wrap(d, st, f, (w - 290) * S)
                lh = (f.size * 1.2)
                for j, l in enumerate(ls):
                    d.text((210 * S, cy + (j - (len(ls) - 1) / 2) * lh), l, font=f, anchor="lm", fill=INK)
        else:
            big = c.get("big", "")
            if k >= 1:
                f, _ = fit(d, big, 300, w - 140)
                stroke_text(d, (cw / 2, top + (bot - top) * 0.42), big, f, BORDO, GOLD, int(14 * S))
                if c.get("note"):
                    nf = font(56 * S, "Bold")
                    for j, l in enumerate(wrap(d, c["note"], nf, cw - 160 * S)):
                        d.text((cw / 2, top + (bot - top) * 0.80 + j * 66 * S), l, font=nf, anchor="mm", fill=INK)
        states.append(down(img, w, h))
    return states


def bubble_layer(text):
    """Qizning qisqa savoli — yuqorida nutq pufakchasi."""
    x0, y0, x1, y1 = 70, 300, 1010, 820
    w, h = x1 - x0, y1 - y0
    img, d = canvas(w, h)
    f = font(84 * S, "ExtraBold")
    ls = wrap(d, text, f, (w - 140) * S)
    while len(ls) > 3:
        f = font(f.size - 6 * S, "ExtraBold")
        ls = wrap(d, text, f, (w - 140) * S)
    lh = f.size * 1.18
    bh = len(ls) * lh + 120 * S
    by0 = (h * S - bh) / 2
    d.rounded_rectangle([10 * S, by0, (w - 10) * S, by0 + bh], radius=60 * S, fill=WHITE, outline=BORDO, width=8 * S)
    tx = (w - 220) * S
    d.polygon([(tx, by0 + bh - 4 * S), (tx + 90 * S, by0 + bh - 4 * S), (tx + 120 * S, by0 + bh + 110 * S)], fill=WHITE)
    d.line([(tx, by0 + bh), (tx + 120 * S, by0 + bh + 110 * S), (tx + 90 * S, by0 + bh)], fill=BORDO, width=8 * S)
    for j, l in enumerate(ls):
        d.text((w * S / 2, by0 + 60 * S + lh * (j + 0.5)), l, font=f, anchor="mm", fill=BORDO)
    return down(img, w, h), (x0, y0)


SUB = (24, 1718, 1056, 1898)


def sub_states(text):
    """Karaoke subtitr: [(bo‘lak qatorlari, so‘zlar soni, [har bir faol so‘z uchun rasm])]."""
    tmp = Image.new("RGB", (10, 10))
    dd = ImageDraw.Draw(tmp)
    f0 = font(50, "ExtraBold")
    lines = wrap(dd, text, f0, SUB[2] - SUB[0] - 80)
    chunks = [lines[i:i + 2] for i in range(0, len(lines), 2)]
    out = []
    for ch in chunks:
        words = [w for l in ch for w in l.split()]
        imgs = []
        for a in range(len(words)):
            x0, y0, x1, y1 = SUB
            img, d = canvas(x1 - x0, y1 - y0)
            d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=30 * S, fill=INK + (235,), outline=GOLD + (255,), width=4 * S)
            f = font(50 * S, "ExtraBold")
            lh = 66 * S
            y = img.height / 2 - (len(ch) - 1) * lh / 2 + 2 * S
            wi = 0
            for l in ch:
                ws = l.split()
                tw = d.textlength(l, font=f)
                x = img.width / 2 - tw / 2
                for w_ in ws:
                    col = GOLD_L if wi == a else WHITE
                    d.text((x, y), w_, font=f, anchor="lm", fill=col)
                    x += d.textlength(w_ + " ", font=f)
                    wi += 1
                y += lh
            imgs.append(down(img, x1 - x0, y1 - y0))
        out.append((ch, words, imgs))
    return out


END = (60, 250, 1020, 1000)


def end_layer():
    x0, y0, x1, y1 = END
    w, h = x1 - x0, y1 - y0
    img, d = canvas(w, h)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([22 * S, 28 * S, (w - 2) * S, (h - 2) * S], radius=50 * S, fill=(30, 0, 10, 110))
    img.alpha_composite(sh)
    d.rounded_rectangle([4 * S, 4 * S, (w - 22) * S, (h - 28) * S], radius=50 * S, fill=BORDO, outline=GOLD, width=9 * S)
    cw = (w - 26) * S
    stroke_text(d, (cw / 2, 150 * S), "OBUNA BO‘LING!", font(104 * S, "ExtraBold"), GOLD_L, INK, int(10 * S))
    d.text((cw / 2, 262 * S), "Layk bosing · Do‘stlarga yuboring", font=font(50 * S, "Bold"), anchor="mm", fill=WHITE)
    rows = [("Instagram", "@qonun_sharhi_uz"), ("YouTube", "Qonun sharhi"), ("Telegram", "@huquq_ustuvor")]
    for i, (a, b) in enumerate(rows):
        cy = (390 + i * 118) * S
        d.rounded_rectangle([60 * S, cy - 50 * S, cw - 60 * S, cy + 50 * S], radius=50 * S, fill=(250, 240, 220), outline=GOLD, width=4 * S)
        d.text((110 * S, cy + 2 * S), a, font=font(50 * S, "ExtraBold"), anchor="lm", fill=BORDO)
        d.text((cw - 110 * S, cy + 2 * S), b, font=font(50 * S, "Bold"), anchor="rm", fill=INK)
    return down(img, w, h)


def scale_paste(fr, layer, xy, k, alpha=1.0):
    """layer'ni markazidan k marta kattalashtirib, alpha bilan joylaydi."""
    if k <= 0.01 or alpha <= 0.01:
        return
    lw, lh = layer.size
    if abs(k - 1) > 0.004:
        nw, nh = max(1, int(lw * k)), max(1, int(lh * k))
        lay = layer.resize((nw, nh), Image.BICUBIC)
        x = int(xy[0] + (lw - nw) / 2)
        y = int(xy[1] + (lh - nh) / 2)
    else:
        lay, x, y = layer, xy[0], xy[1]
    if alpha < 0.999:
        lay = lay.copy()
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha)))
    fr.paste(lay, (x, y), lay)


def ease(x):
    x = min(max(x, 0), 1)
    return 0.5 - 0.5 * math.cos(math.pi * x)


def back(x):
    """easeOutBack: sakrab joyiga tushish."""
    x = min(max(x, 0), 1)
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


# ---------------------------------------------------------------- ovoz: musiqa va effektlar
def synth_music(total, seed):
    rng = np.random.default_rng(seed)
    n = int(total * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    bpm = 92
    beat = 60 / bpm
    prog = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 60], [55, 59, 62, 67]]   # Am7 Fmaj7 C G
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    bar = beat * 4
    for bi in range(int(total / bar) + 1):
        chord = prog[bi % 4]
        st = bi * bar
        for m in chord:
            i0 = int(st * SR)
            ln = int(bar * SR)
            if i0 >= n:
                break
            tt = np.arange(min(ln, n - i0)) / SR
            env = np.exp(-tt * 1.4) * (1 - np.exp(-tt * 60))
            f = hz(m)
            tone = np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2 * f * tt) + 0.12 * np.sin(2 * np.pi * 3 * f * tt)
            out[i0:i0 + len(tt)] += 0.06 * env * tone
        # bas
        i0 = int(st * SR)
        tt = np.arange(min(int(bar * SR), n - i0)) / SR if i0 < n else np.array([])
        if len(tt):
            out[i0:i0 + len(tt)] += 0.09 * np.sin(2 * np.pi * hz(chord[0] - 12) * tt) * np.exp(-tt * 0.9)
    # yumshoq kik va hat
    for k in range(int(total / beat) + 1):
        i0 = int(k * beat * SR)
        if i0 >= n:
            break
        tt = np.arange(min(int(0.25 * SR), n - i0)) / SR
        if k % 2 == 0:
            out[i0:i0 + len(tt)] += 0.22 * np.sin(2 * np.pi * (55 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
        j0 = int((k + 0.5) * beat * SR)
        if j0 < n:
            ln = min(int(0.05 * SR), n - j0)
            hat = rng.standard_normal(ln)
            hat = np.diff(hat, prepend=0)
            out[j0:j0 + ln] += 0.025 * hat * np.exp(-np.arange(ln) / SR * 80)
    # fade in/out
    fi = np.minimum(1, t / 0.6)
    fo = np.minimum(1, (total - t) / 1.2)
    return out * fi * np.clip(fo, 0, 1)


def sfx_whoosh(seed):
    rng = np.random.default_rng(seed)
    ln = int(0.42 * SR)
    x = rng.standard_normal(ln)
    tt = np.arange(ln) / ln
    # oddiy past chastotali filtr, chastota o‘sib boradi
    y = np.zeros(ln)
    a = 0.0
    for i in range(ln):
        c = 0.02 + 0.25 * tt[i]
        a += c * (x[i] - a)
        y[i] = a
    env = np.sin(np.pi * tt) ** 1.5
    return 0.5 * y * env / (np.abs(y).max() + 1e-9)


def sfx_pop():
    ln = int(0.09 * SR)
    tt = np.arange(ln) / SR
    return 0.35 * np.sin(2 * np.pi * (900 - 4000 * tt) * tt) * np.exp(-tt * 45)


def sfx_ding():
    ln = int(1.2 * SR)
    tt = np.arange(ln) / SR
    s = sum(a * np.sin(2 * np.pi * f * tt) for f, a in [(1318.5, 0.5), (1975.5, 0.3), (2637, 0.15)])
    return 0.28 * s * np.exp(-tt * 3.2)


def add(buf, sig, t0, gain=1.0):
    i0 = int(t0 * SR)
    if i0 >= len(buf):
        return
    m = min(len(sig), len(buf) - i0)
    buf[i0:i0 + m] += gain * sig[:m]


# ---------------------------------------------------------------- asosiy
def main():
    key, ttsdir, outpath = sys.argv[1], sys.argv[2], sys.argv[3]
    preview = float(sys.argv[sys.argv.index("--preview") + 1]) if "--preview" in sys.argv else None
    v = next(x for x in HS.VIDEOS if x["key"] == key)
    lines = v["lines"]
    mp3 = [os.path.join(ttsdir, f"{i:02d}.mp3") for i in range(len(lines))]
    assert all(os.path.exists(p) for p in mp3), mp3
    random.seed(key)
    import zlib
    seed = zlib.crc32(key.encode())
    pal = PALETTES[v.get("palette", "teal")]

    LEAD, GAP, TAIL = 0.12, 0.28, 1.3
    durs = [dur(p) for p in mp3]
    starts, t = [], LEAD
    for dd in durs:
        starts.append(t)
        t += dd + GAP
    total = t - GAP + TAIL

    work = outpath + ".tmp"
    os.makedirs(work, exist_ok=True)
    # ovozni bitta yo‘lakka yig‘ish
    voice = np.zeros(int(total * SR) + SR)
    for i, p in enumerate(mp3):
        pcm = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]), dtype=np.int16).astype(np.float32) / 32768
        add(voice, pcm, starts[i])
    voice = voice[:int(total * SR)]
    # og‘iz uchun konvert
    nfr = int(total * FPS)
    hop = SR // FPS
    env = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(nfr)])
    env = env / (np.percentile(env, 95) + 1e-9)

    # ---- qatlamlar
    P = plates(background(pal))
    header = header_layer(v["topic"])
    hook = hook_layer(v["hook"])
    endl = end_layer()
    cards, bubbles, subs = {}, {}, []
    for i, l in enumerate(lines):
        if l.get("card"):
            cards[i] = card_layers(l["card"])
        elif l["who"] == "qiz" and i > 0 and not l.get("end"):
            bubbles[i] = bubble_layer(l["sub"])
        st = sub_states(l["sub"].replace("ʻ", "‘"))
        tot = sum(len(" ".join(c[1])) for c in st) or 1
        t0 = starts[i]
        for ch, words, imgs in st:
            clen = len(" ".join(words))
            t1 = t0 + durs[i] * clen / tot
            # so‘z vaqtlari belgilar soniga mutanosib
            wl = [len(w_) + 1 for w_ in words]
            acc, wt = t0, []
            for x in wl:
                wt.append(acc)
                acc += (t1 - t0) * x / sum(wl)
            subs.append((t0, t1 + (GAP * 0.8 if (ch, words, imgs) == st[-1] else 0), wt, imgs))
            t0 = t1
    end_i = next((i for i, l in enumerate(lines) if l.get("end")), len(lines) - 1)

    # ---- ovoz: musiqa (ovoz paytida pasayadi) + effektlar
    music = synth_music(total, seed)
    venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
    duck = 1 - 0.62 * np.clip(venv / (np.percentile(venv, 90) + 1e-9), 0, 1)
    mix = voice * 1.0 + music * 0.55 * duck
    sfx = np.zeros_like(mix)
    add(sfx, sfx_whoosh(seed), 0.0, 0.55)
    pop_times = []
    for i in cards:
        add(sfx, sfx_whoosh(seed + i), starts[i] - 0.18, 0.45)
        k = len(cards[i]) - 1
        for r in range(1, k + 1):
            pt = starts[i] + 0.12 + 0.42 * (r - 1)
            pop_times.append(pt)
            add(sfx, sfx_pop(), pt, 0.8)
    for i in bubbles:
        add(sfx, sfx_pop(), starts[i] - 0.05, 0.7)
    add(sfx, sfx_ding(), starts[end_i] - 0.05, 0.9)
    mix = mix + sfx
    mix = mix / max(1.0, np.abs(mix).max() / 0.95)
    wav = os.path.join(work, "a.wav")
    pcm16 = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    st2 = np.repeat(pcm16[:, None], 2, axis=1)
    import wave
    with wave.open(wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(st2.tobytes())

    # ---- ko‘z pirpiratish
    def blinks():
        b, tt = set(), random.uniform(1, 3)
        while tt < total:
            f0 = int(tt * FPS)
            b.update(range(f0, f0 + 7))
            tt += random.uniform(2.2, 4.5)
        return b
    bb, gb = blinks(), blinks()

    # bokeh zarrachalar
    rng = random.Random(seed)
    dots = [(rng.uniform(0, W), rng.uniform(150, 1000), rng.uniform(8, 26), rng.uniform(0.2, 0.7), rng.uniform(0, 6.28)) for _ in range(22)]

    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
           "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-movflags", "+faststart", "-shortest", outpath]
    enc = None if preview is not None else subprocess.Popen(cmd, stdin=subprocess.PIPE)
    frames = [int(preview * FPS)] if preview is not None else range(nfr)
    mlev, mhold = 0, 0
    camx, camz = W / 2, 1.0
    for fi in frames:
        t = fi / FPS
        si = max(i for i in range(len(lines)) if starts[i] - 0.15 <= t or i == 0)
        who = lines[si]["who"]
        speaking = starts[si] <= t <= starts[si] + durs[si]
        e = env[min(fi, nfr - 1)] if speaking else 0
        want = 2 if e > 0.55 else 1 if e > 0.15 else 0
        if mhold <= 0 or preview is not None:
            mlev, mhold = want, 4
        mhold -= 1
        bm = mlev if who == "yigit" else 0
        gm = mlev if who == "qiz" else 0
        hand = 1 if who == "qiz" and speaking and math.sin(t * 5.2) > 0.2 else 0
        fr = P[(int(fi in bb), int(fi in gb), bm, gm, hand)]
        # kamera: gapirayotgan tomonga yumshoq yaqinlashish + pop paytida turtki
        tx = 285 if who == "yigit" else 792
        target_x = W / 2 + (tx - W / 2) * 0.32
        target_z = 1.075 if speaking else 1.02
        if preview is not None:
            camx, camz = target_x, target_z
        camx += (target_x - camx) * 0.06
        camz += (target_z - camz) * 0.05
        punch = 0.0
        for pt in pop_times:
            if 0 <= t - pt < 0.25:
                punch = max(punch, 0.018 * (1 - (t - pt) / 0.25))
        z = camz + punch + 0.008 * math.sin(t * 0.9)
        cw_, ch_ = W / z, H / z
        ox = min(max(camx - cw_ / 2, 0), W - cw_)
        oy = (H - ch_) * 0.78
        fr = fr.resize((W, H), Image.BICUBIC, box=(ox, oy, ox + cw_, oy + ch_)).convert("RGBA")
        # yuqori yarmini yumshoq oqartirish (matn o‘qilishi uchun)
        # bokeh
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for (x, y, r, sp, ph) in dots:
            yy = (y - t * 22 * sp) % 900 + 140
            a = int(60 + 50 * math.sin(t * 1.5 + ph))
            od.ellipse([x - r, yy - r, x + r, yy + r], fill=GOLD + (a,))
        fr.alpha_composite(ov)
        # progress chizig‘i
        pd = ImageDraw.Draw(fr)
        pd.rectangle([0, 0, W, 12], fill=(0, 0, 0, 90))
        pd.rectangle([0, 0, int(W * t / total), 12], fill=GOLD + (255,))
        # ilmoq-savol (1-segment) yoki sarlavha
        if si == 0:
            k = 1.06 - 0.06 * back(t / 0.35) + 0.012 * math.sin(t * 6)
            scale_paste(fr, hook, HOOK_BOX[:2], k)
        else:
            a = ease((t - (starts[1] - 0.15)) / 0.3)
            scale_paste(fr, header, (0, 0), 1.0, a)
            # hook chiqib ketishi
            if t < starts[1] + 0.05:
                ko = 1 - ease((t - (starts[1] - 0.15)) / 0.2)
                scale_paste(fr, hook, HOOK_BOX[:2], 1 + 0.25 * (1 - ko), ko * ko)
        if si in cards and si < end_i:
            st_ = cards[si]
            kk = back((t - (starts[si] - 0.15)) / 0.4)
            nrows = len(st_) - 1
            vis = 1 + sum(1 for r in range(1, nrows) if t >= starts[si] + 0.12 + 0.42 * r)
            vis = min(vis, nrows) if nrows >= 1 else 0
            scale_paste(fr, st_[vis], CARD[:2], 0.6 + 0.4 * kk, min(1, kk * 1.6))
        elif si in bubbles:
            img, xy = bubbles[si]
            kk = back((t - (starts[si] - 0.1)) / 0.35)
            scale_paste(fr, img, xy, 0.5 + 0.5 * kk, min(1, kk * 1.8))
        if si >= end_i:
            kk = back((t - (starts[end_i] - 0.1)) / 0.5)
            bounce = 10 * math.sin(t * 4)
            scale_paste(fr, endl, (END[0], int(END[1] + bounce + 400 * (1 - min(kk, 1)))), 0.9 + 0.1 * kk, min(1, kk * 1.5))
        # subtitr
        for t0, t1, wt, imgs in subs:
            if t0 <= t < t1:
                a = max([j for j, x in enumerate(wt) if x <= t] or [0])
                fr.paste(imgs[a], (SUB[0], SUB[1]), imgs[a])
                break
        fr = fr.convert("RGB")
        if preview is not None:
            fr.save(outpath)
            return
        enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    enc.wait()
    print("tayyor", outpath, f"{total:.1f}s")


if __name__ == "__main__":
    main()
