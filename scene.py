"""The scene: one small cloud that waited for the last sock.

Left half still sunny, right half under a single dark cloud parked
exactly over the clothesline. The owner has just pinned the last sock,
clothespin still in hand, staring up at the first fat drops. One white
shirt already carries three dark wet spots; the empty basket lies
tipped over at his feet. No text anywhere.
"""
import math

INK = (29, 39, 51)
SKY_SUN = (168, 220, 245)
SKY_GREY = (148, 168, 186)
SUN = (255, 201, 60)
CLOUD = (74, 88, 108)
CLOUD_DARK = (52, 64, 82)
GRASS = (96, 176, 92)
GRASS_DARK = (70, 145, 70)
RAIN = (64, 156, 255)
SKIN = (246, 195, 154)
HAIR = (62, 42, 32)
SHIRT_OWNER = (240, 126, 52)
PANTS = (52, 84, 140)


def sky(c):
    c.fill(SKY_SUN)
    # grey half, diagonal edge so the split reads at thumbnail size
    c.poly([(470, 0), (1024, 0), (1024, 850), (620, 850)], SKY_GREY)
    # sun, top left, still shining on the dry half
    for a in range(0, 360, 30):
        t = math.radians(a)
        c.line(150 + 92 * math.cos(t), 150 + 92 * math.sin(t),
               150 + 128 * math.cos(t), 150 + 128 * math.sin(t), 14, SUN)
    c.outlined_ellipse(150, 150, 82, 82, SUN, INK, 7)
    # a smug little sun face: it knows
    c.circle(122, 138, 9, INK)
    c.circle(178, 138, 9, INK)
    for a in range(15, 166, 15):
        t = math.radians(a)
        c.circle(150 + 38 * math.cos(t), 158 + 30 * math.sin(t), 6, INK)


def ground(c):
    c.rect(0, 850, 1024, 1024, GRASS)
    c.rect(0, 850, 1024, 866, GRASS_DARK)
    # wet dark patch only under the cloud's half
    c.ellipse(760, 940, 270, 58, (74, 140, 84))


def cloud(c):
    # one cloud, parked over the line, bottom edge flat and deliberate
    blobs = [(560, 205, 105), (680, 160, 130), (810, 150, 140),
             (925, 195, 105), (740, 215, 150)]
    for cx, cy, r in blobs:
        c.circle(cx, cy, r + 5, INK)
    for cx, cy, r in blobs:
        c.circle(cx, cy, r, CLOUD)
    c.rect(500, 200, 990, 258, CLOUD)
    c.line(500, 258, 990, 258, 9, INK)
    # darker belly where the rain is coming from
    c.ellipse(745, 238, 235, 34, CLOUD_DARK)
    # grumpy cloud eyes looking down at the laundry
    c.circle(690, 185, 13, (235, 242, 248))
    c.circle(800, 185, 13, (235, 242, 248))
    c.circle(690, 192, 7, INK)
    c.circle(800, 192, 7, INK)
    c.line(662, 158, 716, 172, 11, INK)
    c.line(828, 158, 774, 172, 11, INK)


def line_y(x):
    """Sagging clothesline height at x."""
    return 392 - 26 * math.sin(math.pi * (x - 70) / 884)


def clothesline(c):
    # poles
    c.line(70, 392, 70, 880, 16, (122, 84, 52))
    c.line(954, 392, 954, 880, 16, (122, 84, 52))
    c.line(70, 392, 954, 392, 6, INK)
    for x in range(70, 955, 22):
        c.circle(x, line_y(x), 4, INK)


def pin(c, x, y, color=(232, 84, 84)):
    c.rect(x - 8, y - 26, x + 8, y + 14, color)
    c.line(x - 8, y - 26, x + 8, y - 26, 5, INK)
    c.line(x - 8, y + 14, x + 8, y + 14, 5, INK)


def garment_shirt(c, cx, top, body, spots=()):
    pts = [(cx - 88, top + 18), (cx - 40, top), (cx + 40, top),
           (cx + 88, top + 18), (cx + 108, top + 92), (cx + 62, top + 112),
           (cx + 62, top + 252), (cx - 62, top + 252), (cx - 62, top + 112),
           (cx - 108, top + 92)]
    c.outlined_poly(pts, body, INK, 7)
    c.ellipse(cx, top + 8, 40, 16, body)
    for sx, sy, r in spots:  # wet spots where the first drops landed
        c.ellipse(cx + sx, top + sy, r, r * 0.8, (150, 178, 205))
        c.ellipse(cx + sx, top + sy, r * 0.55, r * 0.42, (116, 150, 184))
    pin(c, cx - 52, top)
    pin(c, cx + 52, top)


def garment_towel(c, cx, top, body, stripe):
    c.outlined_poly([(cx - 58, top), (cx + 58, top), (cx + 58, top + 238),
                     (cx - 58, top + 238)], body, INK, 7)
    for dy in (52, 96, 196):
        c.rect(cx - 58, top + dy, cx + 58, top + dy + 22, stripe)
    pin(c, cx - 44, top)
    pin(c, cx + 44, top)


def garment_pants(c, cx, top, body):
    pts = [(cx - 58, top), (cx + 58, top), (cx + 66, top + 252),
           (cx + 14, top + 252), (cx, top + 104), (cx - 14, top + 252),
           (cx - 66, top + 252)]
    c.outlined_poly(pts, body, INK, 7)
    c.rect(cx - 58, top, cx + 58, top + 30, (38, 62, 104))
    pin(c, cx - 44, top)
    pin(c, cx + 44, top)


def sock(c, cx, top, body, stripe):
    pts = [(cx - 24, top), (cx + 24, top), (cx + 24, top + 74),
           (cx + 58, top + 104), (cx + 58, top + 138), (cx - 24, top + 138)]
    c.outlined_poly(pts, body, INK, 6)
    c.rect(cx - 24, top + 16, cx + 24, top + 34, stripe)
    pin(c, cx, top, (64, 156, 255))


def laundry(c):
    # dry side (sun): striped towel, still safe
    garment_towel(c, 205, int(line_y(205)), (250, 214, 92), (232, 84, 84))
    # the white shirt: first three drops have already spotted it
    garment_shirt(c, 520, int(line_y(520)), (250, 250, 248),
                  spots=[(-26, 84, 30), (30, 150, 24), (-6, 205, 19)])
    garment_pants(c, 700, int(line_y(700)), (64, 110, 180))
    garment_shirt(c, 868, int(line_y(868)), (120, 200, 150),
                  spots=[(18, 96, 22)])
    # the last sock, just pinned, nearest the owner's raised hand
    sock(c, 452, int(line_y(452)) - 4, (250, 250, 248), (232, 84, 84))


def rain(c):
    # first fat drops, only under the cloud, none on the sunny half
    drops = [(545, 325, 38), (625, 295, 30), (705, 340, 40),
             (795, 300, 32), (885, 335, 38), (955, 295, 28),
             (565, 700, 26), (745, 720, 28), (905, 705, 26)]
    for cx, cy, s in drops:
        c.drop(cx, cy, s, RAIN, INK)
    # splash crowns where drops hit the white shirt and the grass
    for cx, cy in [(494, 452), (550, 518), (700, 640), (868, 470)]:
        for dx, dy in [(-26, -14), (0, -24), (26, -14)]:
            c.line(cx, cy, cx + dx, cy + dy, 7, RAIN)
    for cx, cy in [(610, 905), (790, 925), (920, 900)]:
        c.ellipse(cx, cy, 44, 12, (120, 190, 235))
        c.ellipse(cx, cy, 26, 8, (168, 216, 248))


def owner(c):
    # legs and shoes
    c.outlined_poly([(300, 760), (352, 760), (356, 918), (306, 918)],
                    PANTS, INK, 7)
    c.outlined_poly([(368, 760), (420, 760), (432, 918), (382, 918)],
                    PANTS, INK, 7)
    c.ellipse(322, 930, 46, 20, (60, 48, 44))
    c.ellipse(416, 930, 46, 20, (60, 48, 44))
    # torso
    c.outlined_poly([(292, 600), (428, 600), (446, 776), (274, 776)],
                    SHIRT_OWNER, INK, 8)
    # left arm hanging, defeated
    c.line(300, 626, 238, 748, 44, SHIRT_OWNER)
    c.line(300, 626, 238, 748, 50, INK)
    c.line(300, 626, 238, 748, 38, SHIRT_OWNER)
    c.circle(234, 762, 26, SKIN)
    c.ellipse(234, 762, 27, 27, SKIN)
    # right arm still up at the sock he just pinned
    c.line(424, 622, 462, 458, 50, INK)
    c.line(424, 622, 462, 458, 38, SHIRT_OWNER)
    c.circle(464, 446, 27, SKIN)
    # spare clothespin still pinched in the raised hand
    pin(c, 464, 420, (255, 201, 60))
    # head, tilted up at the cloud
    c.outlined_ellipse(360, 512, 86, 92, SKIN, INK, 8)
    # hair cap swept back
    c.ellipse(360, 452, 84, 44, HAIR)
    c.rect(276, 452, 444, 470, SKIN)
    c.ellipse(360, 446, 84, 40, HAIR)
    # ears
    c.circle(274, 522, 18, SKIN)
    c.circle(446, 522, 18, SKIN)
    # eyes rolled up toward the cloud, brows up in betrayal
    c.ellipse(326, 508, 20, 24, (255, 255, 255))
    c.ellipse(396, 508, 20, 24, (255, 255, 255))
    c.circle(334, 492, 10, INK)
    c.circle(404, 492, 10, INK)
    c.line(302, 466, 348, 452, 11, INK)
    c.line(420, 466, 374, 452, 11, INK)
    # nose, and the O mouth of a man the sky has personally wronged
    c.line(362, 516, 352, 542, 8, INK)
    c.outlined_ellipse(360, 572, 20, 26, (122, 52, 48), INK, 6)
    # one drop about to land on his forehead: the sky waited
    c.drop(360, 392, 26, RAIN, INK)


def basket(c):
    # empty laundry basket tipped over at his feet: job done, too late
    pts = [(470, 872), (610, 872), (588, 962), (492, 962)]
    c.outlined_poly(pts, (196, 140, 84), INK, 7)
    for x in range(496, 600, 26):
        c.line(x, 880, x - 8, 954, 7, (150, 104, 58))
    c.line(462, 872, 618, 872, 16, (150, 104, 58))
    # the one sock that escaped, on the grass
    c.outlined_poly([(648, 918), (692, 918), (692, 962), (724, 986),
                     (724, 1010), (648, 1010)], (250, 250, 248), INK, 6)
    c.rect(648, 934, 692, 948, (64, 156, 255))


def render(c):
    sky(c)
    ground(c)
    cloud(c)
    laundry(c)
    clothesline(c)
    owner(c)
    basket(c)
    rain(c)
