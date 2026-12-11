#!/usr/bin/env python3
"""The Fridge at 3 A.M. — caught mid-disco.

Stdlib-only flat illustration rendered at 2x and downsampled.
Writes one 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
"""
import math
import os
import struct
import zlib

S = 2            # supersample factor
W = 1024
N = W * S

# palette
INK = (18, 32, 44)
NIGHT = (10, 22, 38)
FRIDGE = (214, 232, 226)
FRIDGE_D = (150, 190, 184)
INSIDE = (18, 58, 74)
INSIDE_D = (12, 42, 58)
WALL = (26, 76, 92)
CONE = (44, 104, 108)
CONE2 = (70, 132, 124)
SHELF = (168, 214, 210)
SHELF_D = (96, 150, 152)
YELLOW = (255, 196, 64)
CHEESE_D = (232, 150, 40)
GREEN = (88, 190, 92)
GREEN_D = (46, 138, 66)
CREAM = (255, 246, 224)
WHITE = (252, 252, 248)
RED = (238, 84, 84)
PINK = (255, 138, 168)
PURPLE = (150, 110, 230)
BLUE = (84, 160, 240)
ORANGE = (255, 140, 56)
BROWN = (146, 92, 52)
BLACK = (24, 24, 34)
SILVER = (206, 220, 228)
SILVER_D = (140, 164, 178)
GLOW = (255, 236, 160)


class Canvas:
    def __init__(self):
        self.buf = bytearray(bytes(NIGHT) * (N * N))

    def span(self, y, x0, x1, color):
        if y < 0 or y >= N:
            return
        x0 = max(0, x0)
        x1 = min(N - 1, x1)
        if x1 < x0:
            return
        off = (y * N + x0) * 3
        self.buf[off:off + (x1 - x0 + 1) * 3] = bytes(color) * (x1 - x0 + 1)

    def rect(self, x, y, w, h, color):
        x0, y0 = int(x * S), int(y * S)
        x1, y1 = int((x + w) * S) - 1, int((y + h) * S) - 1
        for yy in range(y0, y1 + 1):
            self.span(yy, x0, x1, color)

    def rrect(self, x, y, w, h, r, color):
        for yy in range(int(y * S), int((y + h) * S)):
            cy = yy / S
            dy = 0.0
            if cy < y + r:
                dy = (y + r) - cy
            elif cy > y + h - r:
                dy = cy - (y + h - r)
            inset = 0.0
            if dy > 0:
                inset = r - math.sqrt(max(0.0, r * r - dy * dy))
            self.span(yy, int((x + inset) * S), int((x + w - inset) * S) - 1, color)

    def ellipse(self, cx, cy, rx, ry, color):
        y0, y1 = int((cy - ry) * S), int((cy + ry) * S)
        for yy in range(y0, y1 + 1):
            t = (yy / S - cy) / ry
            if abs(t) > 1:
                continue
            dx = rx * math.sqrt(1 - t * t)
            self.span(yy, int((cx - dx) * S), int((cx + dx) * S) - 1, color)

    def circle(self, cx, cy, r, color):
        self.ellipse(cx, cy, r, r, color)

    def poly(self, pts, color):
        ys = [p[1] for p in pts]
        for yy in range(int(min(ys) * S), int(max(ys) * S) + 1):
            cy = yy / S
            xs = []
            for i in range(len(pts)):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % len(pts)]
                if (y1 <= cy < y2) or (y2 <= cy < y1):
                    xs.append(x1 + (cy - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self.span(yy, int(xs[i] * S), int(xs[i + 1] * S) - 1, color)

    def line(self, x1, y1, x2, y2, w, color):
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        px, py = -dy / ln * w / 2, dx / ln * w / 2
        self.poly([(x1 + px, y1 + py), (x2 + px, y2 + py),
                   (x2 - px, y2 - py), (x1 - px, y1 - py)], color)
        self.circle(x1, y1, w / 2, color)
        self.circle(x2, y2, w / 2, color)

    def arc(self, cx, cy, rx, ry, a0, a1, w, color):
        steps = max(12, int(abs(a1 - a0) * 40))
        for i in range(steps + 1):
            a = a0 + (a1 - a0) * i / steps
            self.circle(cx + rx * math.cos(a), cy + ry * math.sin(a), w / 2, color)

    def ring(self, cx, cy, rx, ry, w, color):
        self.arc(cx, cy, rx, ry, 0, math.tau, w, color)


def eyes(c, x, y, gap=34, r=17, look=0):
    """Wide caught-in-the-act eyes staring at the viewer."""
    for sgn in (-1, 1):
        ex = x + sgn * gap
        c.circle(ex, y, r + 4, INK)
        c.circle(ex, y, r, WHITE)
        c.circle(ex + look, y + 2, r * 0.42, INK)
        c.circle(ex + look + 3, y - 3, r * 0.16, WHITE)


def o_mouth(c, x, y, r=11):
    c.ellipse(x, y, r, r * 1.25, INK)
    c.ellipse(x, y + r * 0.35, r * 0.55, r * 0.5, (150, 60, 70))


def note(c, x, y, color, flip=1):
    c.ellipse(x, y, 20, 15, color)
    c.line(x + flip * 17, y - 4, x + flip * 17, y - 66, 9, color)
    c.poly([(x + flip * 17, y - 66), (x + flip * 52, y - 52),
            (x + flip * 52, y - 26), (x + flip * 17, y - 40)], color)


def draw(c):
    # ---- fridge shell ----
    c.rrect(56, 36, 912, 952, 46, FRIDGE_D)
    c.rrect(56, 36, 912, 952, 46, FRIDGE) if False else None
    c.rrect(70, 50, 884, 924, 38, FRIDGE)
    c.rrect(104, 84, 816, 856, 26, INSIDE_D)
    c.rrect(118, 98, 788, 828, 20, INSIDE)
    # side walls (slight perspective)
    c.poly([(118, 98), (168, 140), (168, 884), (118, 926)], WALL)
    c.poly([(906, 98), (856, 140), (856, 884), (906, 926)], WALL)
    c.rect(168, 140, 688, 744, INSIDE)
    # back panel vent slots
    for i in range(4):
        c.rrect(452, 128 + i * 22, 120, 10, 5, INSIDE_D)

    # ---- bulb + light cone ----
    c.poly([(512, 150), (250, 800), (774, 800)], CONE)
    c.poly([(512, 150), (340, 800), (684, 800)], CONE2)
    c.rrect(486, 96, 52, 30, 8, SILVER_D)
    c.circle(512, 150, 58, (120, 140, 110))
    c.circle(512, 150, 44, GLOW)
    c.circle(512, 150, 30, (255, 250, 210))

    # ---- top shelf: sleepy jars (the party is below them) ----
    c.rect(168, 318, 688, 16, SHELF_D)
    c.rect(168, 318, 688, 7, SHELF)
    # jam jar
    c.rrect(196, 222, 86, 96, 16, INK)
    c.rrect(202, 228, 74, 84, 12, RED)
    c.rrect(202, 206, 74, 26, 8, PURPLE)
    eyes(c, 239, 264, gap=17, r=10)
    # milk bottle
    c.rrect(306, 200, 70, 118, 14, INK)
    c.rrect(312, 206, 58, 106, 10, WHITE)
    c.rrect(324, 182, 34, 26, 6, BLUE)
    c.rect(312, 252, 58, 34, BLUE)
    eyes(c, 341, 238, gap=15, r=9)
    # ketchup
    c.rrect(692, 214, 66, 104, 16, INK)
    c.rrect(698, 220, 54, 92, 12, (220, 60, 60))
    c.poly([(712, 214), (738, 214), (730, 182), (720, 182)], RED)
    eyes(c, 725, 256, gap=14, r=9)
    # mustard
    c.rrect(776, 230, 62, 88, 16, INK)
    c.rrect(782, 236, 50, 76, 12, YELLOW)
    c.poly([(794, 230), (820, 230), (812, 202), (802, 202)], CHEESE_D)
    eyes(c, 807, 268, gap=13, r=8)

    # clock showing 3:00, top right of back wall
    c.circle(640, 200, 52, INK)
    c.circle(640, 200, 44, CREAM)
    for a in range(12):
        ang = a * math.tau / 12
        c.circle(640 + 36 * math.sin(ang), 200 - 36 * math.cos(ang), 3.5, INK)
    c.line(640, 200, 640, 168, 8, INK)          # minute hand up
    c.line(640, 200, 666, 200, 10, RED)         # hour hand at 3
    c.circle(640, 200, 6, INK)

    # ---- disco ball (an onion in a silver jacket) ----
    c.line(512, 334, 512, 392, 6, SILVER_D)
    c.circle(512, 448, 62, INK)
    c.circle(512, 448, 56, SILVER)
    for dy in (-36, -12, 12, 36):
        wdt = math.sqrt(max(0, 56 * 56 - dy * dy))
        c.line(512 - wdt, 448 + dy, 512 + wdt, 448 + dy, 4, SILVER_D)
    for dx in (-36, -12, 12, 36):
        hgt = math.sqrt(max(0, 56 * 56 - dx * dx))
        c.line(512 + dx, 448 - hgt, 512 + dx, 448 + hgt, 4, SILVER_D)
    c.circle(488, 424, 12, WHITE)
    # sparkles
    for (sx, sy, sr) in [(408, 408, 14), (624, 396, 11), (596, 512, 13), (424, 528, 10)]:
        c.poly([(sx, sy - sr), (sx + sr * 0.3, sy - sr * 0.3), (sx + sr, sy),
                (sx + sr * 0.3, sy + sr * 0.3), (sx, sy + sr),
                (sx - sr * 0.3, sy + sr * 0.3), (sx - sr, sy),
                (sx - sr * 0.3, sy - sr * 0.3)], GLOW)

    # music notes frozen mid-air
    note(c, 248, 452, PINK)
    note(c, 726, 486, BLUE, flip=-1)
    note(c, 660, 600, PURPLE, flip=-1)

    # string lights sagging under the top shelf
    for i in range(13):
        lx = 216 + i * 49
        ly = 348 + 26 * math.sin(i / 12 * math.pi)
        if i:
            px = 216 + (i - 1) * 49
            py = 348 + 26 * math.sin((i - 1) / 12 * math.pi)
            c.line(px, py, lx, ly, 4, INK)
        c.circle(lx, ly + 12, 11, [PINK, YELLOW, BLUE, GREEN][i % 4])
        c.circle(lx - 3, ly + 8, 3.5, WHITE)

    # ---- dance floor shelf ----
    c.rect(168, 800, 688, 18, SHELF_D)
    c.rect(168, 800, 688, 8, SHELF)
    # checkered dance-floor glow strip on the shelf
    for i in range(10):
        c.rect(232 + i * 56, 808, 56, 10, PINK if i % 2 == 0 else PURPLE)

    # shadows
    c.ellipse(300, 796, 86, 16, INSIDE_D)
    c.ellipse(512, 796, 150, 18, INSIDE_D)
    c.ellipse(724, 796, 86, 16, INSIDE_D)

    # ---- pickle dancer (left), caught mid-spin ----
    # legs
    c.line(282, 726, 252, 786, 17, GREEN_D)
    c.line(322, 726, 360, 776, 17, GREEN_D)
    c.ellipse(246, 790, 24, 11, INK)
    c.ellipse(368, 782, 24, 11, INK)
    # arms up
    c.line(262, 640, 196, 566, 16, GREEN_D)
    c.line(344, 640, 404, 560, 16, GREEN_D)
    c.circle(192, 560, 15, GREEN)
    c.circle(408, 554, 15, GREEN)
    # body: tilted capsule
    c.ellipse(303, 652, 62, 96, INK)
    c.ellipse(303, 652, 54, 88, GREEN)
    for (bx, by) in [(278, 610), (330, 636), (286, 700), (332, 716), (262, 660)]:
        c.circle(bx, by, 7, GREEN_D)
    # party hat
    c.poly([(268, 578), (338, 578), (306, 486)], PINK)
    c.poly([(282, 544), (326, 544), (318, 518), (292, 518)], YELLOW)
    c.circle(306, 482, 15, YELLOW)
    eyes(c, 303, 634, gap=26, r=15)
    o_mouth(c, 303, 682, 12)
    c.ellipse(262, 672, 13, 8, PINK)
    c.ellipse(344, 672, 13, 8, PINK)

    # ---- egg dancer (right), shell cracked like a tutu ----
    c.line(700, 730, 668, 788, 15, ORANGE)
    c.line(748, 730, 786, 780, 15, ORANGE)
    c.ellipse(662, 792, 22, 10, INK)
    c.ellipse(794, 786, 22, 10, INK)
    c.line(668, 646, 606, 586, 15, CREAM)
    c.line(780, 646, 842, 578, 15, CREAM)
    c.circle(602, 580, 14, CREAM)
    c.circle(846, 572, 14, CREAM)
    c.ellipse(724, 640, 66, 92, INK)
    c.ellipse(724, 640, 58, 84, CREAM)
    # yolk belly
    c.circle(724, 684, 28, ORANGE)
    c.circle(712, 676, 11, YELLOW)
    # cracked shell tutu
    skirt = [(648, 706)]
    for i in range(7):
        skirt.append((648 + 22 + i * 22, 738 if i % 2 == 0 else 714))
    skirt.append((800, 706))
    c.poly(skirt, INK)
    c.poly([(x, y - 7) for x, y in skirt], WHITE)
    eyes(c, 724, 612, gap=27, r=15)
    o_mouth(c, 724, 652, 11)
    c.ellipse(682, 644, 13, 8, PINK)
    c.ellipse(766, 644, 13, 8, PINK)
    # tiny bow
    c.poly([(724, 548), (688, 530), (688, 566)], RED)
    c.poly([(724, 548), (760, 530), (760, 566)], RED)
    c.circle(724, 548, 10, (190, 50, 60))

    # ---- cheese DJ (center) behind cracker turntables ----
    # wedge body
    c.poly([(512, 520), (408, 724), (616, 724)], INK)
    c.poly([(512, 532), (422, 716), (602, 716)], YELLOW)
    for (hx, hy, hr) in [(478, 640, 20), (548, 668, 15), (512, 700, 12), (452, 696, 11)]:
        c.circle(hx, hy, hr, CHEESE_D)
    # headphones
    c.arc(512, 596, 86, 92, math.pi * 1.02, math.pi * 1.98, 17, PURPLE)
    c.rrect(408, 578, 40, 66, 16, PURPLE)
    c.rrect(576, 578, 40, 66, 16, PURPLE)
    c.rrect(418, 592, 20, 38, 9, PINK)
    c.rrect(586, 592, 20, 38, 9, PINK)
    eyes(c, 512, 606, gap=32, r=17)
    o_mouth(c, 512, 654, 13)
    c.ellipse(462, 644, 15, 9, PINK)
    c.ellipse(562, 644, 15, 9, PINK)
    # arms to the decks
    c.line(448, 690, 404, 742, 17, CHEESE_D)
    c.line(576, 690, 622, 736, 17, CHEESE_D)
    c.circle(400, 746, 15, YELLOW)
    c.circle(626, 740, 15, YELLOW)
    # cracker table
    c.rrect(392, 724, 240, 76, 12, INK)
    c.rrect(400, 732, 224, 60, 9, (222, 178, 110))
    for gx in range(424, 610, 34):
        for gy in (748, 772):
            c.circle(gx, gy, 4, BROWN)
    # vinyl records
    for vx in (458, 566):
        c.circle(vx, 730, 40, BLACK)
        c.ring(vx, 730, 30, 30, 3, (70, 70, 90))
        c.circle(vx, 730, 13, RED if vx < 512 else BLUE)
        c.circle(vx, 730, 4, WHITE)
    c.circle(438, 706, 14, YELLOW)   # hands frozen on the vinyl
    c.circle(588, 706, 14, YELLOW)
    # mixer lights
    for i, col in enumerate([GREEN, YELLOW, RED, GREEN, YELLOW]):
        c.circle(488 + i * 12, 768, 4.5, col)

    # ---- crisper drawer below ----
    c.rrect(196, 838, 632, 72, 14, (30, 92, 104))
    c.rrect(196, 838, 632, 72, 14, INK) if False else None
    c.rrect(452, 862, 120, 16, 8, SHELF_D)

    # panic sweat drops: frozen mid-party, caught by the door light
    for (dx, dy) in [(222, 596), (392, 610), (640, 584), (806, 600)]:
        c.poly([(dx, dy - 18), (dx + 11, dy + 8), (dx - 11, dy + 8)], BLUE)
        c.circle(dx, dy + 8, 11, BLUE)
        c.circle(dx - 3, dy + 4, 3.5, WHITE)


def downsample(buf):
    out = bytearray(W * W * 3)
    stride = N * 3
    for y in range(W):
        r0 = (2 * y) * stride
        r1 = r0 + stride
        o = y * W * 3
        for x in range(W):
            i = x * 6
            j = o + x * 3
            out[j] = (buf[r0 + i] + buf[r0 + i + 3] + buf[r1 + i] + buf[r1 + i + 3]) >> 2
            out[j + 1] = (buf[r0 + i + 1] + buf[r0 + i + 4] + buf[r1 + i + 1] + buf[r1 + i + 4]) >> 2
            out[j + 2] = (buf[r0 + i + 2] + buf[r0 + i + 5] + buf[r1 + i + 2] + buf[r1 + i + 5]) >> 2
    return bytes(out)


def png_bytes(rgb):
    raw = bytearray()
    row = W * 3
    for y in range(W):
        raw.append(0)
        raw += rgb[y * row:(y + 1) * row]

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    c = Canvas()
    draw(c)
    data = png_bytes(downsample(c.buf))
    tmp = os.path.join(out_dir, ".entry.png.tmp")
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
