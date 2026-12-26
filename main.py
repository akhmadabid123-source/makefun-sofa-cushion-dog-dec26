#!/usr/bin/env python3
"""Nothing Happened: golden retriever proud amid exploded cushion fluff.

Deterministic flat-cartoon PNG drawn with the standard library only.
"""
import math
import os
import struct
import zlib

W = H = 1024
BUF = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        BUF[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            px(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = 1 - ((y - cy) / ry) ** 2
        if t < 0:
            continue
        dx = int(rx * math.sqrt(t))
        for x in range(cx - dx, cx + dx + 1):
            px(x, y, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if y1 == y2:
                continue
            if min(y1, y2) <= y < max(y1, y2):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(int(xs[i]), int(xs[i + 1]) + 1):
                px(x, y, c)


def line(x1, y1, x2, y2, w, c):
    n = max(abs(x2 - x1), abs(y2 - y1), 1)
    for i in range(n + 1):
        circle(int(x1 + (x2 - x1) * i / n), int(y1 + (y2 - y1) * i / n), w, c)


def arc(cx, cy, rx, ry, a0, a1, w, c):
    steps = 220
    for i in range(steps + 1):
        t = math.radians(a0 + (a1 - a0) * i / steps)
        circle(int(cx + rx * math.cos(t)), int(cy + ry * math.sin(t)), w, c)


# palette
WALL = (168, 205, 198); FLOOR = (196, 158, 116); FLOOR2 = (178, 140, 100)
SOFA = (84, 122, 168); SOFA2 = (66, 100, 142); SOFA3 = (104, 142, 188)
FLUFF = (252, 250, 246); FLUFF2 = (228, 226, 220)
GOLD = (232, 178, 92); GOLD2 = (205, 148, 66); CREAM = (252, 240, 214)
DARK = (52, 38, 28); PINK = (238, 150, 158); TEAL = (46, 130, 124)


def fluff_pile(cx, cy, r):
    for dx, dy, rr in [(-r, 6, r * 2 // 3), (0, -r // 3, r), (r, 8, r * 2 // 3),
                       (-r // 2, -r // 2, r * 3 // 5), (r // 2, -r // 2, r * 3 // 5)]:
        circle(cx + dx, cy + dy, rr, FLUFF)
    arc(cx, cy, r, r * 2 // 3, 200, 340, 4, FLUFF2)


def scene():
    rect(0, 0, W, 760, WALL)
    rect(0, 760, W, H, FLOOR)
    for i in range(5):
        rect(0, 760 + i * 56, W, 764 + i * 56, FLOOR2)
    # picture frame, knocked crooked
    poly([(760, 70), (960, 105), (940, 275), (740, 240)], (120, 84, 52))
    poly([(782, 95), (938, 124), (924, 250), (768, 222)], (250, 244, 224))
    circle(855, 165, 34, (240, 196, 80))
    poly([(790, 222), (855, 150), (920, 222)], TEAL)
    # ---- sofa behind ----
    rect(90, 300, 934, 640, SOFA)                       # back
    rect(90, 300, 934, 345, SOFA3)
    rect(118, 360, 430, 600, SOFA3)                     # left back cushion
    rect(594, 360, 906, 600, SOFA3)                     # right back cushion
    poly([(700, 420), (800, 405), (830, 500), (760, 565), (695, 520)],
         (40, 52, 78))                                  # second rip, visible
    fluff_pile(762, 482, 46)
    # middle cushion: ripped open, dark hole with fluff bursting out
    rect(448, 360, 576, 600, SOFA2)
    poly([(470, 400), (560, 385), (575, 480), (545, 575), (475, 560),
          (455, 470)], (40, 52, 78))
    fluff_pile(512, 470, 62)
    fluff_pile(470, 545, 44)
    fluff_pile(560, 400, 40)
    rect(60, 470, 190, 780, SOFA2)                      # arms
    rect(834, 470, 964, 780, SOFA2)
    ellipse(125, 470, 68, 42, SOFA3)
    ellipse(899, 470, 68, 42, SOFA3)
    rect(160, 610, 864, 760, SOFA)                      # seat base
    rect(180, 615, 480, 700, SOFA3)
    rect(544, 615, 844, 700, SOFA3)
    rect(120, 760, 160, 830, (90, 62, 40))
    rect(864, 760, 904, 830, (90, 62, 40))
    # fluff explosion: airborne puffs + piles on seat and floor
    for (x, y, r) in [(210, 300, 34), (320, 215, 28), (700, 240, 36),
                      (820, 330, 30), (610, 150, 24), (420, 130, 26),
                      (150, 470, 30), (880, 500, 28)]:
        fluff_pile(x, y, r)
    fluff_pile(250, 690, 66)
    fluff_pile(790, 690, 66)
    fluff_pile(150, 905, 84)
    fluff_pile(880, 915, 88)
    fluff_pile(330, 965, 70)
    fluff_pile(700, 970, 72)
    # torn cushion cover remnant on the floor, paw-sized hole
    poly([(120, 800), (300, 780), (330, 880), (150, 905)], SOFA2)
    circle(225, 840, 34, (40, 52, 78))
    fluff_pile(225, 835, 30)
    # ---- golden retriever, sitting proudly centre ----
    ellipse(512, 968, 250, 52, (160, 124, 88))          # shadow
    line(680, 880, 830, 800, 42, GOLD2)                 # tail up, wagging proud
    circle(842, 792, 46, GOLD)
    ellipse(512, 790, 195, 190, GOLD)                   # body
    ellipse(512, 838, 122, 132, CREAM)                  # chest
    ellipse(345, 915, 88, 54, GOLD)                     # haunches
    ellipse(679, 915, 88, 54, GOLD)
    ellipse(345, 952, 76, 34, CREAM)                    # feet
    ellipse(679, 952, 76, 34, CREAM)
    for fx in (318, 348, 378, 652, 682, 712):
        line(fx, 932, fx, 964, 4, GOLD2)
    # front legs straight, one paw resting on a chunk of cushion
    line(440, 790, 432, 935, 40, GOLD)
    line(584, 790, 592, 935, 40, GOLD)
    ellipse(432, 948, 46, 30, CREAM)
    poly([(540, 905), (650, 890), (665, 965), (555, 978)], SOFA2)
    fluff_pile(600, 915, 34)
    ellipse(596, 940, 48, 30, CREAM)
    # head held high, chin up
    ellipse(512, 452, 205, 190, GOLD)
    ellipse(330, 470, 58, 145, GOLD2)                   # ears
    ellipse(694, 470, 58, 145, GOLD2)
    ellipse(512, 345, 115, 72, (242, 198, 120))
    ellipse(512, 545, 128, 92, CREAM)                   # muzzle
    ellipse(512, 498, 44, 31, DARK)                     # nose
    ellipse(497, 487, 13, 8, (130, 112, 104))
    # smug closed eyes: happy arcs, brows raised in innocence
    arc(425, 440, 46, 34, 195, 345, 9, DARK)
    arc(599, 440, 46, 34, 195, 345, 9, DARK)
    arc(425, 392, 44, 26, 200, 340, 7, GOLD2)
    arc(599, 392, 44, 26, 200, 340, 7, GOLD2)
    # satisfied smile with tongue tip
    arc(512, 545, 72, 52, 25, 155, 9, DARK)
    ellipse(512, 612, 34, 30, PINK)
    line(512, 592, 512, 630, 4, (205, 110, 122))
    # blush of pride
    ellipse(372, 520, 34, 20, (246, 196, 160))
    ellipse(652, 520, 34, 20, (246, 196, 160))
    # fluff wig perched on the head like a powdered judge
    fluff_pile(512, 272, 58)
    fluff_pile(425, 305, 40)
    fluff_pile(600, 305, 40)
    # stray fluff stuck to chest and ear
    fluff_pile(455, 745, 30)
    fluff_pile(700, 560, 26)
    # teal collar
    poly([(398, 622), (626, 622), (602, 672), (422, 672)], TEAL)
    circle(512, 678, 24, (240, 196, 80))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(BUF[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)


def main():
    scene()
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
