# -*- coding: utf-8 -*-
"""Boshlovchi portretini bepul, tashqi xizmatsiz jonlantirish (og‘iz ochilishi + ko‘z pirpiratish).

Portret (img/hosts/<who>.png, 768×1376) 1080×1920 ga «cover» qilib keltirilgan RGB massiv ustida ishlaydi.
- og‘iz: lab chizig‘idan pastki qism (pastki lab, iyak) pastga suriladi, ochilgan joy og‘iz ichi rangi bilan
  to‘ldiriladi (qizda yuqori tishlar chizig‘i qo‘shiladi; yigitda tishlar rasmda bor);
- ko‘z: yuqori qovoq terisi pastga cho‘zilib ko‘zni yopadi, chetiga kiprik chizig‘i tushadi.
Nuqtalar qo‘lda belgilangan (asl rasm koordinatalarida), SC bilan 1080×1920 ga o‘tkaziladi.
"""
import numpy as np
import cv2

SC = 1080 / 768
OY = -(1376 * SC - 1920) / 2


def P(x, y):
    return x * SC, y * SC + OY


FACES = {
    # mouth: chap burchak, markaz, o‘ng burchak (lab chizig‘i), chin: iyak pasti, D: eng katta ochilish (asl px)
    "qiz": dict(mouth=[(346, 762), (398, 768), (452, 759)], chin=852, D=15, teeth=True,
                eyes=[(327, 655, 34, 15), (456, 650, 34, 16)], inner=(70, 22, 28)),
    "yigit": dict(mouth=[(328, 547), (388, 561), (447, 542)], chin=662, D=13, teeth=False,
                  eyes=[(312, 414, 34, 14), (454, 409, 34, 14)], inner=(58, 18, 22)),
}


class Face:
    def __init__(self, rgb, who):
        self.src = np.ascontiguousarray(rgb)
        f = FACES[who]
        self.f = f
        (lx, ly), (cx, cy), (rx, ry) = [P(*p) for p in f["mouth"]]
        self.lx, self.rx = lx, rx
        # lab chizig‘i: uch nuqtadan o‘tuvchi parabola
        self.coef = np.polyfit([lx, cx, rx], [ly, cy, ry], 2)
        self.chin = f["chin"] * SC + OY + 30
        self.D = f["D"] * SC
        x0, x1 = int(lx - 12), int(rx + 12)
        y0, y1 = int(min(ly, ry) - 10), int(self.chin + 6)
        self.roi = (x0, y0, x1, y1)
        xs = np.arange(x0, x1, dtype=np.float32)
        ys = np.arange(y0, y1, dtype=np.float32)
        self.X, self.Y = np.meshgrid(xs, ys)
        self.seam = np.polyval(self.coef, self.X).astype(np.float32)
        u = np.clip((self.X - lx) / (rx - lx), 0, 1)
        self.wx = (np.clip(np.sin(np.pi * u), 0, 1) ** 0.8).astype(np.float32)        # burchaklarda 0, o‘rtada 1
        self.eyes = []
        for (ex, ey, hw, hh) in f["eyes"]:
            px, py = P(ex, ey)
            self.eyes.append((px, py, hw * SC, hh * SC))

    def render(self, o, blink):
        """o — og‘iz ochilishi 0..1, blink — ko‘z yopilishi 0..1. RGB uint8 qaytaradi."""
        out = self.src
        if o > 0.02 or blink > 0.02:
            out = self.src.copy()
        if o > 0.02:
            x0, y0, x1, y1 = self.roi
            h = (o * self.D) * self.wx                                   # har ustundagi ochilish
            below = self.Y - self.seam                                   # lab chizig‘idan pastga masofa
            span = np.maximum(self.chin - self.seam, 1.0)
            # chiqish [seam+h, chin] -> manba [seam, chin]
            t = (below - h) / np.maximum(span - h, 1.0)
            srcY = np.where(below > h, self.seam + t * span, self.Y)
            srcY = np.where(below > span, self.Y, srcY).astype(np.float32)
            warped = cv2.remap(self.src, self.X, srcY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            roi = warped.astype(np.float32)
            # og‘iz ichi
            a = np.clip(below + 0.5, 0, 1) * np.clip(h - below + 0.5, 0, 1) * np.clip(h, 0, 1)
            depth = np.clip(below / np.maximum(h, 1e-3), 0, 1)
            inner = np.array(self.f["inner"], np.float32)
            col = inner[None, None, :] * (0.75 + 0.5 * depth[..., None])
            if self.f["teeth"]:
                th = np.minimum(h * 0.42, 7.0 * SC / 1.4)
                ta = np.clip(th - below + 0.5, 0, 1) * (self.wx > 0.35) * np.clip((self.wx - 0.35) * 6, 0, 1)
                teeth = np.array((236, 230, 222), np.float32)
                col = col * (1 - ta[..., None]) + teeth[None, None, :] * (0.86 + 0.14 * (1 - depth[..., None])) * ta[..., None]
            roi = roi * (1 - a[..., None]) + col * a[..., None]
            out[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)
        if blink > 0.02:
            for (px, py, hw, hh) in self.eyes:
                m = 16 * SC / 1.4
                x0, x1 = int(px - hw - 4), int(px + hw + 4)
                ytop = py - hh - 2
                y0, y1 = int(ytop - m), int(py + hh + 6)
                xs = np.arange(x0, x1, dtype=np.float32)
                ys = np.arange(y0, y1, dtype=np.float32)
                X, Y = np.meshgrid(xs, ys)
                ux = np.clip(1 - ((X - px) / hw) ** 2, 0, 1)
                drop = blink * (2 * hh + 3) * np.sqrt(ux)                # qovoq qancha tushadi
                edge = ytop + drop
                # chiqish [ytop-m, edge] -> manba [ytop-m, ytop]
                k = m / np.maximum(m + drop, 1.0)
                srcY = np.where(Y < edge, (ytop - m) + (Y - (ytop - m)) * k, Y).astype(np.float32)
                warped = cv2.remap(self.src, X, srcY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
                orig = out[y0:y1, x0:x1].astype(np.float32)
                a = np.clip(edge - Y + 0.5, 0, 1) * np.clip(ux * 8, 0, 1) * np.clip(drop, 0, 1)
                res = orig * (1 - a[..., None]) + warped * a[..., None]
                # kiprik chizig‘i
                la = np.clip(1.6 - np.abs(Y - edge), 0, 1) * np.clip(ux * 6, 0, 1) * min(1.0, blink * 2) * 0.75
                res = res * (1 - la[..., None]) + np.array((38, 24, 22), np.float32)[None, None, :] * la[..., None]
                out[y0:y1, x0:x1] = np.clip(res, 0, 255).astype(np.uint8)
        return out
