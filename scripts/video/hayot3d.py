# -*- coding: utf-8 -*-
"""Hayotiy qisqa video, zamonaviy 3D uslub (2026-12-18 dan).

hayot3d.py <kalit> <tts_out_dir> <chiqish.mp4> [--clips <papka>] [--preview SONIYA]

Har bir gap uchun gapirayotgan boshlovchining videosi (clips/<kalit>/NN.mp4, lab harakati ovozga mos,
OpenArt'da img/hosts/<qiz|yigit>.png va o‘sha gapning ovozidan yaratiladi; 2026-12-30 dan har videoning
birinchi gapi — 00.mp4, 4:3 yotiq, pastki oynada ko‘rsatiladi). Video bo‘lmasa — o‘sha boshlovchining 3D
portreti yengil «tirik» harakat bilan (nafas, sekin zoom) ishlatiladi.

Montaj: gapiruvchiga kesim (zoom-punch + yorug‘ chaqnash), kartochka paytida ekran ikkiga bo‘linadi
(yuqorida xira fon ustida kartochka, pastda yumaloq burchakli oynada boshlovchi), ilmoq-savol birinchi
kadrdanoq, karaoke subtitr, progress chizig‘i, oltin zarrachalar, yakuniy obuna kartasi, musiqa va effektlar
(hayot.py dagi bilan bir xil).
"""
import math, os, random, subprocess, sys, wave, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
import hayot as HY
import face_anim as FA
import hayot_spec as HS
from render import W, H, dur, font, wrap

FPS = 60
SR = 48000
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HOSTS = {w: os.path.join(ROOT, "img", "hosts", f"{w}.png") for w in ("qiz", "yigit")}

# pastki oyna (bo‘lingan ekran): boshlovchi shu yerda
WIN = (40, 975, 1040, 1700)
# manba kadrdan yuz atrofidagi kesim (1080×1920 ga moslangandan keyin), oynaga joylanadi
FACE_BAND = {"qiz": (0, 440, 1080, 1400), "yigit": (0, 180, 1080, 1140)}


def cover(img, w=W, h=H):
    iw, ih = img.size
    k = max(w / iw, h / ih)
    nw, nh = int(iw * k + 0.5), int(ih * k + 0.5)
    img = img.resize((nw, nh), Image.LANCZOS)
    x, y = (nw - w) // 2, (nh - h) // 2
    return img.crop((x, y, x + w, y + h))


def clip_audio_offset(clip, ref_audio, sr=8000):
    """Klip ichida bizning ovoz necha soniyadan boshlanishini topadi (model ovoz oldidan pauza qo‘shadi).

    Klipning o‘z ovozi bilan gap ovozini (tts/out/.../NN.mp3) solishtiradi; aniq mos kelmasa 0 qaytaradi.
    """
    def pcm(path):
        try:
            b = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                                        stderr=subprocess.DEVNULL)
        except Exception:
            return np.zeros(0, dtype=np.float32)
        return np.frombuffer(b, dtype=np.int16).astype(np.float32) / 32768
    a, b = pcm(clip), pcm(ref_audio)
    if len(a) < sr or len(b) < sr // 2:
        return 0.0
    n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
    cc = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)
    pos = np.abs(cc[:min(len(a), 3 * sr)])            # faqat 0…3 s kechikish
    i = int(np.argmax(pos))
    if pos[i] < 8 * (np.median(np.abs(cc)) + 1e-9):
        return 0.0
    return i / sr


class ClipReader:
    """Gap videosini kadrma-kadr (60 fps) o‘qiydi; tugasa oxirgi kadr qoladi.

    Tik (9:16) klip 1080×1920 ga moslanadi. Yotiq klip (masalan OpenArt'dan 4:3, 960×720) pastki oyna
    o‘lchamiga (WIN) moslanadi va oynada to‘g‘ridan-to‘g‘ri ko‘rsatiladi (self.land = True).
    """

    def __init__(self, path, ref_audio=None):
        self.off = clip_audio_offset(path, ref_audio) if ref_audio else 0.0
        try:
            cw, ch = (int(x) for x in subprocess.check_output(
                ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                 "-of", "csv=p=0:s=x", path]).decode().strip().split("x")[:2])
        except Exception:
            cw, ch = W, H
        self.land = cw > ch
        self.size = (WIN[2] - WIN[0], WIN[3] - WIN[1]) if self.land else (W, H)
        w, h = self.size
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf",
                                   f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},setsar=1",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None
        self.n = 0

    def get(self, idx):
        w, h = self.size
        while self.n <= idx:
            b = self.p.stdout.read(w * h * 3)
            if len(b) < w * h * 3:
                break
            self.last = Image.frombuffer("RGB", (w, h), b, "raw", "RGB", 0, 1)
            self.n += 1
        return self.last


def rounded_mask(w, h, r):
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], radius=r * 2, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def question_layer(text):
    """Qizning qisqa savoli — tepada, yuzni yopmaydigan ixcham pufakcha."""
    x0, y0, x1, y1 = 60, 175, 1020, 560
    w, h = x1 - x0, y1 - y0
    S = HY.S
    img, d = HY.canvas(w, h)
    f = font(84 * S, "ExtraBold")
    ls = wrap(d, text, f, (w - 140) * S)
    while len(ls) > 2:
        f = font(f.size - 6 * S, "ExtraBold")
        ls = wrap(d, text, f, (w - 140) * S)
    lh = f.size * 1.18
    bh = len(ls) * lh + 110 * S
    by0 = 20 * S
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([22 * S, by0 + 22 * S, (w - 2) * S, by0 + bh + 22 * S], radius=60 * S, fill=(20, 0, 10, 90))
    img.alpha_composite(sh)
    d.rounded_rectangle([10 * S, by0, (w - 10) * S, by0 + bh], radius=60 * S, fill=HY.WHITE, outline=HY.BORDO, width=8 * S)
    tx = (w - 260) * S
    d.polygon([(tx, by0 + bh - 4 * S), (tx + 90 * S, by0 + bh - 4 * S), (tx + 60 * S, by0 + bh + 90 * S)], fill=HY.WHITE)
    d.line([(tx, by0 + bh), (tx + 60 * S, by0 + bh + 90 * S), (tx + 90 * S, by0 + bh)], fill=HY.BORDO, width=8 * S)
    for j, l in enumerate(ls):
        d.text((w * S / 2, by0 + 55 * S + lh * (j + 0.5)), l, font=f, anchor="mm", fill=HY.BORDO)
    return HY.down(img, w, h), (x0, y0)


def sfx_boom(dur_=0.9):
    tt = np.arange(int(dur_ * SR)) / SR
    return 0.9 * np.sin(2 * np.pi * (40 + 70 * np.exp(-tt * 9)) * tt) * np.exp(-tt * 4.5)


def sfx_riser(dur_=1.1):
    tt = np.arange(int(dur_ * SR)) / SR
    f = 200 + 1400 * (tt / dur_) ** 2
    ph = 2 * np.pi * np.cumsum(f) / SR
    return 0.25 * np.sin(ph) * (tt / dur_) ** 1.5


def sfx_shimmer(seed):
    rng = np.random.default_rng(seed)
    tt = np.arange(int(0.7 * SR)) / SR
    out = np.zeros_like(tt)
    for k_ in range(5):
        f = rng.uniform(1800, 3600)
        d = k_ * 0.06
        out += np.where(tt >= d, np.sin(2 * np.pi * f * (tt - d)) * np.exp(-(tt - d) * 7), 0)
    return 0.12 * out


def sfx_click():
    tt = np.arange(int(0.03 * SR)) / SR
    return 0.4 * np.sin(2 * np.pi * 2400 * tt) * np.exp(-tt * 180)


def main():
    a = sys.argv
    key, ttsdir, outpath = a[1], a[2], a[3]
    preview = float(a[a.index("--preview") + 1]) if "--preview" in a else None
    clipdir = a[a.index("--clips") + 1] if "--clips" in a else os.path.join(ROOT, "clips", key)
    v = next(x for x in HS.VIDEOS if x["key"] == key)
    lines = v["lines"]
    mp3 = [os.path.join(ttsdir, f"{i:02d}.mp3") for i in range(len(lines))]
    assert all(os.path.exists(p) for p in mp3), mp3
    seed = zlib.crc32(key.encode())
    random.seed(key)
    pal = HY.PALETTES[v.get("palette", "teal")]

    LEAD, GAP, TAIL = 0.12, 0.28, 1.3
    durs = [dur(p) for p in mp3]
    starts, t = [], LEAD
    for dd in durs:
        starts.append(t)
        t += dd + GAP
    total = t - GAP + TAIL
    nfr = int(total * FPS)

    work = outpath + ".tmp"
    os.makedirs(work, exist_ok=True)

    # ---- ovoz (hayot.py bilan bir xil: ovoz + pasayadigan musiqa + effektlar)
    voice = np.zeros(int(total * SR) + SR)
    for i, p in enumerate(mp3):
        pcm = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]), dtype=np.int16).astype(np.float32) / 32768
        HY.add(voice, pcm, starts[i])
    voice = voice[:int(total * SR)]

    header = HY.header_layer(v["topic"])
    hook = HY.hook_layer(v["hook"])
    endl = HY.end_layer()
    end_i = next((i for i, l in enumerate(lines) if l.get("end")), len(lines) - 1)
    cards, bubbles, subs = {}, {}, []
    for i, l in enumerate(lines):
        if l.get("card"):
            cards[i] = HY.card_layers(l["card"])
        elif l["who"] == "qiz" and 0 < i < end_i:
            bubbles[i] = question_layer(l["sub"])
        st = HY.sub_states(l["sub"].replace("ʻ", "‘"))
        tot = sum(len(" ".join(c[1])) for c in st) or 1
        t0 = starts[i]
        for ch, words, imgs in st:
            clen = len(" ".join(words))
            t1 = t0 + durs[i] * clen / tot
            wl = [len(w_) + 1 for w_ in words]
            acc, wt = t0, []
            for x in wl:
                wt.append(acc)
                acc += (t1 - t0) * x / sum(wl)
            subs.append((t0, t1 + (GAP * 0.8 if (ch, words, imgs) == st[-1] else 0), wt, imgs))
            t0 = t1

    if preview is None:
        music = HY.synth_music(total, seed)
        venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
        duck = 1 - 0.62 * np.clip(venv / (np.percentile(venv, 90) + 1e-9), 0, 1)
        mix = voice + music * 0.55 * duck
        sfx = np.zeros_like(mix)
        HY.add(sfx, HY.sfx_whoosh(seed), 0.0, 0.55)
        for i in range(1, len(lines)):
            HY.add(sfx, HY.sfx_whoosh(seed + i), starts[i] - 0.2, 0.35)
        for i in cards:
            for r in range(1, len(cards[i])):
                HY.add(sfx, HY.sfx_pop(), starts[i] + 0.12 + 0.42 * (r - 1), 0.8)
        for i in bubbles:
            HY.add(sfx, HY.sfx_pop(), starts[i] - 0.05, 0.7)
        HY.add(sfx, HY.sfx_ding(), starts[end_i] - 0.05, 0.9)
        HY.add(sfx, sfx_boom(), 0.0, 0.9)                       # ilmoq: past chastotali zarba
        HY.add(sfx, sfx_riser(), max(0, starts[end_i] - 1.1), 0.5)  # yakun oldidan ko‘tariluvchi tovush
        for i in cards:
            HY.add(sfx, sfx_boom(0.5), starts[i] - 0.02, 0.45)  # kartochka chiqishi
            HY.add(sfx, sfx_shimmer(seed + i), starts[i] + 0.05, 0.35)
        for i in range(1, len(lines)):
            HY.add(sfx, sfx_click(), starts[i] - 0.12, 0.5)      # kesim
        mix = mix + sfx
        mix = mix / max(1.0, np.abs(mix).max() / 0.95)
        wav = os.path.join(work, "a.wav")
        pcm16 = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
        with wave.open(wav, "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(np.repeat(pcm16[:, None], 2, axis=1).tobytes())

    # ovoz konverti (boshlovchi harakati uchun)
    hop = SR // FPS
    venv_f = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(nfr + 2)])
    venv_f = np.nan_to_num(venv_f)
    venv_f = venv_f / (np.percentile(venv_f, 95) + 1e-9)
    sm = np.zeros_like(venv_f)
    for i in range(1, len(sm)):
        sm[i] = sm[i - 1] + (min(venv_f[i], 1.3) - sm[i - 1]) * 0.25

    # og‘iz ochilishi (tez ko‘tariladi, sekinroq yopiladi) va ko‘z pirpiratish jadvali
    mo = np.zeros_like(venv_f)
    for i in range(1, len(mo)):
        tgt = min(max((venv_f[i] - 0.10) / 0.85, 0), 1) ** 0.65
        mo[i] = mo[i - 1] + (tgt - mo[i - 1]) * (0.55 if tgt > mo[i - 1] else 0.32)
    brng = random.Random(seed + 7)
    blink_t, bt = [], brng.uniform(0.8, 2.0)
    while bt < total:
        blink_t.append(bt)
        bt += brng.uniform(2.0, 4.2)

    def blink_at(t):
        for b0 in blink_t:
            d = t - b0
            if 0 <= d < 0.20:
                return math.sin(math.pi * d / 0.20) ** 0.6
        return 0.0

    # ---- boshlovchi kadrlari
    stills = {w: cover(Image.open(p).convert("RGB")) for w, p in HOSTS.items()}
    faces = {w: FA.Face(np.array(im), w) for w, im in stills.items()}
    clip_paths = {i: os.path.join(clipdir, f"{i:02d}.mp4") for i in range(len(lines))}
    readers = {}

    def host_frame(i, t):
        p = clip_paths[i]
        if os.path.exists(p):
            if i not in readers:
                readers[i] = ClipReader(p, mp3[i])
            fr = readers[i].get(max(0, int((t - starts[i] + readers[i].off) * FPS)))
            if fr is not None:
                if readers[i].land:
                    # yotiq klip: oynada o‘zi, fon uchun esa o‘rtasidan 9:16 kesim (baribir xiralashtiriladi)
                    bw = fr.height * W / H
                    port = fr.resize((W, H), Image.BILINEAR, box=((fr.width - bw) / 2, 0, (fr.width + bw) / 2, fr.height))
                    return port, fr
                return fr, None
        # zaxira: portret, nafas olish + ovozga mos «jonli» harakat (bosh qimirlashi, yengil sakrash)
        fi_ = min(int(t * FPS), len(mo) - 1)
        talking = starts[i] <= t <= starts[i] + durs[i] + 0.1
        img = Image.fromarray(faces[lines[i]["who"]].render(mo[fi_] if talking else 0.0, blink_at(t)))
        e = sm[min(int(t * FPS), len(sm) - 1)]
        k = 1.03 + 0.010 * math.sin(t * 1.6) + 0.025 * min(1, max(0, (t - starts[i]) / 6)) + 0.018 * e
        cw, ch = W / k, H / k
        dx = (W - cw) / 2 + (W - cw) * 0.35 * math.sin(t * 0.7 + i) + 6 * e * math.sin(t * 9)
        dy = (H - ch) * 0.45 - 10 * e
        dx = min(max(dx, 0), W - cw)
        dy = min(max(dy, 0), H - ch)
        return img.resize((W, H), Image.BICUBIC, box=(dx, dy, dx + cw, dy + ch)), None

    win_w, win_h = WIN[2] - WIN[0], WIN[3] - WIN[1]
    win_mask = rounded_mask(win_w, win_h, 46)
    tint = Image.new("RGB", (W, H), tuple(int(c * 0.55) for c in pal["cur"]))
    rng = random.Random(seed)
    dots = [(rng.uniform(0, W), rng.uniform(150, 1000), rng.uniform(6, 18), rng.uniform(0.2, 0.7), rng.uniform(0, 6.28)) for _ in range(18)]

    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", os.path.join(work, "a.wav"),
           "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-movflags", "+faststart", "-shortest", outpath]
    enc = None if preview is not None else subprocess.Popen(cmd, stdin=subprocess.PIPE)
    frames = [int(preview * FPS)] if preview is not None else range(nfr)
    split_cur = None

    def is_split(i):
        return i == 0 or i in cards or i >= end_i

    for fi in frames:
        t = fi / FPS
        si = max(i for i in range(len(lines)) if starts[i] - 0.12 <= t or i == 0)
        who = lines[si]["who"]
        src, win_src = host_frame(si, t)
        if preview is not None and os.path.exists(clip_paths[si]):
            for r in list(readers.values()):
                r.p.kill()
            readers.clear()
        # ekran holati: 0 = to‘liq ekran, 1 = bo‘lingan
        target = 1.0 if is_split(si) else 0.0
        if split_cur is None or preview is not None:
            split_cur = target
        split_cur += (target - split_cur) * 0.14
        sp = HY.ease(split_cur)
        # gap boshidagi kesim: zoom-punch va chaqnash
        dt = t - (starts[si] - 0.12)
        punch = 0.06 * max(0, 1 - dt / 0.35) if si > 0 else 0
        flash = int(110 * max(0, 1 - dt / 0.18)) if si > 0 else 0
        z = 1.03 + 0.035 * min(1, max(0, dt) / max(durs[si], 1)) + punch
        cw, ch = W / z, H / z
        full = src.resize((W, H), Image.BICUBIC, box=((W - cw) / 2, (H - ch) * 0.4, (W + cw) / 2, (H - ch) * 0.4 + ch))
        if si > 0 and dt < 0.22:
            # «whip» o‘tish: yangi kadr yon tomondan tez kirib keladi (harakat xiraligi bilan)
            off = int((1 - HY.ease(dt / 0.22)) * W * 0.22) * (1 if si % 2 else -1)
            blur = full.filter(ImageFilter.BoxBlur(int(18 * (1 - dt / 0.22)) + 1))
            full = Image.new("RGB", (W, H))
            full.paste(blur, (off, 0))
            if off > 0:
                full.paste(blur.crop((W - off, 0, W, H)).transpose(Image.FLIP_LEFT_RIGHT), (0, 0))
            elif off < 0:
                full.paste(blur.crop((0, 0, -off, H)).transpose(Image.FLIP_LEFT_RIGHT), (W + off, 0))
        if sp < 0.02:
            fr = full.convert("RGBA")
        else:
            # fon: xira va qoraytirilgan kadr
            bg = full.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
            bg = Image.blend(bg, tint, 0.45)
            # oyna: yuz atrofidagi kesim
            fx0, fy0, fx1, fy1 = FACE_BAND[who]
            if win_src is not None:
                # yotiq «jonli» klip: yengil zoom bilan oynaga to‘g‘ridan-to‘g‘ri
                zw, zh = win_src.width / z, win_src.height / z
                wx, wy = (win_src.width - zw) / 2, (win_src.height - zh) * 0.35
                fb = win_src.resize((win_w, win_h), Image.BICUBIC, box=(wx, wy, wx + zw, wy + zh))
            else:
                fb = full.resize((win_w, win_h), Image.BICUBIC, box=(fx0, fy0, fx1, fy0 + (fx1 - fx0) * win_h / win_w))
            # to‘liq ekrandan oynaga silliq o‘tish
            x0 = int(WIN[0] * sp)
            y0 = int(WIN[1] * sp)
            ww = int(W + (win_w - W) * sp)
            hh = int(H + (win_h - H) * sp)
            if sp > 0.98:
                lay, mask = fb, win_mask
                x0, y0 = WIN[0], WIN[1]
            else:
                lay = full.resize((ww, hh), Image.BICUBIC)
                mask = rounded_mask(ww, hh, int(46 * sp))
            fr = Image.blend(full, bg, sp).convert("RGBA")
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(sh).rounded_rectangle([x0 + 10, y0 + 16, x0 + ww + 10, y0 + hh + 16], radius=int(46 * sp), fill=(0, 0, 0, int(90 * sp)))
            fr.alpha_composite(sh)
            fr.paste(lay, (x0, y0), mask)
            if sp > 0.5:
                ImageDraw.Draw(fr).rounded_rectangle([x0, y0, x0 + ww, y0 + hh], radius=int(46 * sp), outline=HY.GOLD + (int(255 * sp),), width=6)
        if flash:
            fr.alpha_composite(Image.new("RGBA", (W, H), (255, 248, 230, flash)))
        # pastki qorong‘ilik (subtitr o‘qilishi uchun)
        grad = Image.linear_gradient("L").resize((W, 520)).point(lambda x: int(x * 0.55))
        fr.paste((10, 4, 6), (0, H - 520), grad)
        # oltin zarrachalar
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for (x, y, r, spd, ph) in dots:
            yy = (y - t * 22 * spd) % 900 + 140
            al = int(40 + 40 * math.sin(t * 1.5 + ph))
            od.ellipse([x - r, yy - r, x + r, yy + r], fill=HY.GOLD + (al,))
        fr.alpha_composite(ov)
        pd = ImageDraw.Draw(fr)
        pd.rectangle([0, 0, W, 12], fill=(0, 0, 0, 90))
        pd.rectangle([0, 0, int(W * t / total), 12], fill=HY.GOLD + (255,))
        if si == 0:
            k = 1.06 - 0.06 * HY.back(t / 0.35) + 0.012 * math.sin(t * 6)
            HY.scale_paste(fr, hook, (HY.HOOK_BOX[0], HY.HOOK_BOX[1] - 40), k * 0.92)
        else:
            HY.scale_paste(fr, header, (0, 0), 1.0, HY.ease((t - (starts[1] - 0.15)) / 0.3))
            if t < starts[1] + 0.05:
                ko = 1 - HY.ease((t - (starts[1] - 0.15)) / 0.2)
                HY.scale_paste(fr, hook, (HY.HOOK_BOX[0], HY.HOOK_BOX[1] - 40), 0.92 + 0.25 * (1 - ko), ko * ko)
        if si in cards and si < end_i:
            st_ = cards[si]
            kk = HY.back((t - (starts[si] - 0.15)) / 0.4)
            nrows = len(st_) - 1
            vis = 1 + sum(1 for r in range(1, nrows) if t >= starts[si] + 0.12 + 0.42 * r)
            vis = min(vis, nrows) if nrows >= 1 else 0
            HY.scale_paste(fr, st_[vis], (HY.CARD[0], HY.CARD[1] - 60), (0.6 + 0.4 * kk) * 0.97, min(1, kk * 1.6))
        elif si in bubbles:
            img, xy = bubbles[si]
            kk = HY.back((t - (starts[si] - 0.1)) / 0.35)
            HY.scale_paste(fr, img, xy, 0.5 + 0.5 * kk, min(1, kk * 1.8))
        if si >= end_i:
            kk = HY.back((t - (starts[end_i] - 0.1)) / 0.5)
            bounce = 8 * math.sin(t * 4)
            HY.scale_paste(fr, endl, (HY.END[0], int(HY.END[1] - 70 + bounce + 400 * (1 - min(kk, 1)))), (0.9 + 0.1 * kk) * 0.96, min(1, kk * 1.5))
        for t0, t1, wt, imgs in subs:
            if t0 <= t < t1:
                ai = max([j for j, x in enumerate(wt) if x <= t] or [0])
                fr.paste(imgs[ai], (HY.SUB[0], HY.SUB[1]), imgs[ai])
                break
        fr = fr.convert("RGB")
        if preview is not None:
            fr.save(outpath)
            return
        enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    enc.wait()
    for r in readers.values():
        r.p.kill()
    print("tayyor", outpath, f"{total:.1f}s")


if __name__ == "__main__":
    main()
