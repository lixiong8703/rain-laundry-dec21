"""Tiny raster painter: flat cartoon shapes on an RGB canvas, PNG out.

Only the standard library is used so the grader image needs nothing extra.
Coordinates are in final-image pixels; the canvas supersamples by SS and
box-downscales, which keeps edges smooth at thumbnail size.
"""
import math
import struct
import zlib

SS = 2
W = 1024
H = 1024


class Canvas:
    def __init__(self, w=W, h=H):
        self.w, self.h = w, h
        self.px = bytearray(w * SS * h * SS * 3)

    def _set(self, x, y, rgb):
        if 0 <= x < self.w * SS and 0 <= y < self.h * SS:
            i = (y * self.w * SS + x) * 3
            self.px[i:i + 3] = bytes(rgb)

    def fill(self, rgb):
        self.px[:] = bytes(rgb) * (self.w * SS * self.h * SS)

    def _span(self, y, xa, xb, rgb):
        xa = max(0, xa); xb = min(self.w * SS - 1, xb)
        if xb < xa or not (0 <= y < self.h * SS):
            return
        i = (y * self.w * SS + xa) * 3
        self.px[i:i + (xb - xa + 1) * 3] = bytes(rgb) * (xb - xa + 1)

    def rect(self, x0, y0, x1, y1, rgb):
        for y in range(int(y0 * SS), int(y1 * SS)):
            self._span(y, int(x0 * SS), int(x1 * SS) - 1, rgb)

    def ellipse(self, cx, cy, rx, ry, rgb):
        for y in range(int((cy - ry) * SS), int((cy + ry) * SS) + 1):
            dy = (y / SS - cy) / ry
            if abs(dy) > 1.0:
                continue
            half = rx * math.sqrt(1.0 - dy * dy)
            self._span(y, int((cx - half) * SS), int((cx + half) * SS), rgb)

    def circle(self, cx, cy, r, rgb):
        self.ellipse(cx, cy, r, r, rgb)

    def poly(self, pts, rgb):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        for y in range(int(min(ys) * SS), int(max(ys) * SS) + 1):
            fy = y / SS
            nodes = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= fy < y1) or (y1 <= fy < y0):
                    nodes.append(x0 + (fy - y0) * (x1 - x0) / (y1 - y0))
            nodes.sort()
            for a, b in zip(nodes[::2], nodes[1::2]):
                self._span(y, int(a * SS), int(b * SS), rgb)

    def line(self, x0, y0, x1, y1, width, rgb):
        steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * SS))
        for s in range(steps + 1):
            t = s / steps
            self.circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, width / 2, rgb)

    def outlined_poly(self, pts, fill, ink, width=7):
        n = len(pts)
        self.poly(pts, fill)
        for i in range(n):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % n]
            self.line(x0, y0, x1, y1, width, ink)

    def outlined_ellipse(self, cx, cy, rx, ry, fill, ink, width=7):
        self.ellipse(cx, cy, rx + width / 2, ry + width / 2, ink)
        self.ellipse(cx, cy, rx, ry, fill)

    def drop(self, cx, cy, size, rgb, ink):
        """A fat cartoon raindrop: round belly, pointed top."""
        pts = []
        for a in range(0, 360, 10):
            t = math.radians(a)
            r = size * (0.62 + 0.38 * math.sin(t)) if math.sin(t) > 0 else size * 0.62
            pts.append((cx + r * math.cos(t) * 0.72, cy - r * math.sin(t) * 1.25))
        self.outlined_poly(pts, rgb, ink, width=5)
        self.ellipse(cx - size * 0.18, cy + size * 0.22, size * 0.14, size * 0.22,
                     (235, 248, 255))

    def png_bytes(self):
        out = bytearray()
        stride = self.w * SS * 3
        for y in range(self.h):
            out.append(0)
            rows = [self.px[(y * SS + k) * stride:(y * SS + k + 1) * stride]
                    for k in range(SS)]
            for x in range(self.w):
                for c in range(3):
                    total = sum(rows[k][(x * SS + j) * 3 + c]
                                for k in range(SS) for j in range(SS))
                    out.append(total // (SS * SS))

        def chunk(kind, data):
            body = kind + data
            return (struct.pack(">I", len(data)) + body +
                    struct.pack(">I", zlib.crc32(body) & 0xffffffff))

        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
                chunk(b"IDAT", zlib.compress(bytes(out), 9)) +
                chunk(b"IEND", b""))
