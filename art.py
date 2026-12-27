"""Original PIL illustration: a tiny flour-dusted robot proudly presenting
a hilariously lopsided sourdough loaf. Drawn at 2x, downscaled to 1024."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (247, 227, 195))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(27)

def C(hexs, a=255):
    h = hexs.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (a,)

def box(x0, y0, x1, y1):
    return [x0*S, y0*S, x1*S, y1*S]

def ell(x0, y0, x1, y1, fill, outline=None, width=1):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=int(width*S) if outline else 1)

def rr(x0, y0, x1, y1, r, fill, outline=None, width=1):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=r*S, fill=fill,
                        outline=outline, width=int(width*S) if outline else 1)

def line(pts, fill, width):
    p = [(x*S, y*S) for x, y in pts]
    d.line(p, fill=fill, width=int(width*S), joint="curve")
    for x, y in (p[0], p[-1]):
        r = width*S/2
        d.ellipse([x-r, y-r, x+r, y+r], fill=fill)

def poly(pts, fill, outline=None, width=1):
    p = [(x*S, y*S) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=int(width*S), joint="curve")

def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        out.append((mt**3*p0[0] + 3*mt*mt*t*p1[0] + 3*mt*t*t*p2[0] + t**3*p3[0],
                    mt**3*p0[1] + 3*mt*mt*t*p1[1] + 3*mt*t*t*p2[1] + t**3*p3[1]))
    return out

def blob(cx, cy, r, fill, n=9, seed=1):
    r2 = random.Random(seed)
    for _ in range(n):
        a = r2.uniform(0, 6.28); dist = r2.uniform(0, r*0.75)
        rr_ = r2.uniform(r*0.35, r*0.7)
        x, y = cx + math.cos(a)*dist, cy + math.sin(a)*dist*0.7
        ell(x-rr_, y-rr_*0.75, x+rr_, y+rr_*0.75, fill)

def sparkle(cx, cy, r, fill):
    poly([(cx, cy-r), (cx+r*0.22, cy-r*0.22), (cx+r, cy), (cx+r*0.22, cy+r*0.22),
          (cx, cy+r), (cx-r*0.22, cy+r*0.22), (cx-r, cy), (cx-r*0.22, cy-r*0.22)], fill)

# ---------- background: warm kitchen ----------
for y in range(0, 1024, 4):
    t = y / 1024
    col = tuple(int(a + (b-a)*t) for a, b in zip((250, 233, 201), (243, 201, 152)))
    d.rectangle([0, y*S, W, (y+4)*S], fill=col + (255,))
# big arch window glow behind robot
d.pieslice(box(212, 40, 812, 640), 180, 360, fill=C("#fff6de"))
d.rectangle(box(212, 340, 812, 860), fill=C("#fff6de"))
d.arc(box(212, 40, 812, 640), 180, 360, fill=C("#e8b57e"), width=10*S)
line([(212, 340), (212, 860)], C("#e8b57e"), 10)
line([(812, 340), (812, 860)], C("#e8b57e"), 10)
# sun disc + shelf silhouettes in arch
ell(660, 110, 760, 210, C("#ffd98a"))
for x, y, w, h, col in [(258, 210, 34, 74, "#d98c5f"), (302, 232, 28, 52, "#7fb5a8"),
                        (690, 300, 30, 62, "#c96f5a"), (728, 322, 24, 40, "#7fb5a8")]:
    rr(x, y, x+w, y+h, 8, C(col))
rr(240, 284, 350, 296, 5, C("#b97a4e"))
rr(676, 362, 764, 374, 5, C("#b97a4e"))
# bunting
line(bez((60, 60), (300, 150), (724, 150), (964, 60)), C("#a96a42"), 4)
cols = ["#e2725b", "#f2b04e", "#5da9a0", "#e88ca0", "#f2b04e", "#5da9a0", "#e2725b"]
for i, col in enumerate(cols):
    t = 0.08 + i * 0.14
    pts = bez((60, 60), (300, 150), (724, 150), (964, 60))
    x, y = pts[int(t * 40)]
    poly([(x-30, y), (x+30, y), (x, y+58)], C(col))
# teal tile band
d.rectangle(box(0, 700, 1024, 852), fill=C("#4e8d84"))
for x in range(0, 1025, 86):
    line([(x, 700), (x, 852)], C("#3f776e"), 4)
line([(0, 776), (1024, 776)], C("#3f776e"), 4)
# counter
d.rectangle(box(0, 852, 1024, 1024), fill=C("#96603a"))
d.rectangle(box(0, 852, 1024, 884), fill=C("#b57a4a"))
for y in (920, 968):
    line([(0, y), (1024, y)], C("#7d4f2d"), 4)
ell(262, 838, 762, 892, C("#000000", 38))  # soft shadow under robot

# ---------- robot legs / feet (one foot kicked up with pride) ----------
line([(462, 770), (452, 838)], C("#fdf6e9"), 34)
line([(562, 770), (618, 806)], C("#fdf6e9"), 34)
line([(462, 770), (452, 838)], C("#cbb693"), 6)
ell(402, 828, 506, 868, C("#e2725b"), C("#b34a38"), 6)
ell(598, 786, 700, 828, C("#e2725b"), C("#b34a38"), 6)
ell(416, 836, 492, 852, C("#f0917c"))
ell(614, 794, 686, 810, C("#f0917c"))
for mx, my in [(716, 772), (730, 800), (714, 828)]:
    line([(mx, my), (mx+26, my-8)], C("#e8b57e"), 7)

# ---------- body + apron ----------
rr(392, 452, 632, 792, 90, C("#5da9a0"), C("#38655e"), 7)
rr(392, 452, 632, 560, 90, C("#71bcb1"))
# apron
poly([(448, 540), (576, 540), (604, 790), (420, 790)], C("#fff3df"), C("#d9b98c"), 5)
line([(462, 470), (462, 540)], C("#e2725b"), 14)
line([(562, 470), (562, 540)], C("#e2725b"), 14)
line([(448, 540), (576, 540)], C("#e2725b"), 12)
rr(468, 736, 556, 782, 12, C("#ffe3c2"), C("#d9b98c"), 4)
# heart patch on apron pocket, below the board
for dx in (-10, 10):
    ell(512+dx-13, 742, 512+dx+13, 768, C("#e2725b"))
poly([(490, 758), (534, 758), (512, 782)], C("#e2725b"))

# ---------- arms raised to the board ----------
line([(410, 540), (300, 622), (256, 696)], C("#38655e"), 40)
line([(614, 540), (716, 612), (792, 722)], C("#38655e"), 40)
line([(410, 540), (300, 622), (256, 696)], C("#5da9a0"), 30)
line([(614, 540), (716, 612), (792, 722)], C("#5da9a0"), 30)

# ---------- head ----------
ell(322, 330, 382, 414, C("#e2725b"), C("#b34a38"), 6)   # ear caps
ell(642, 330, 702, 414, C("#e2725b"), C("#b34a38"), 6)
ell(340, 352, 364, 392, C("#f6c177"))
ell(660, 352, 684, 392, C("#f6c177"))
rr(352, 238, 672, 492, 96, C("#fdf6e9"), C("#cbb693"), 7)
# face screen
rr(392, 282, 632, 452, 72, C("#23403e"))
rr(392, 282, 632, 360, 72, C("#2b4f4b"))
# eyes: big, looking up-right at the loaf, starry with pride
for cx in (462, 562):
    ell(cx-34, 322, cx+34, 390, C("#ffffff"))
    ell(cx-20, 330, cx+26, 382, C("#f2b04e"))
    ell(cx-11, 336, cx+19, 376, C("#33241a"))
    ell(cx+2, 340, cx+16, 354, C("#ffffff"))
    sparkle(cx-16, 366, 9, C("#ffffff"))
# raised happy brows
line(bez((428, 312), (448, 296), (478, 296), (496, 310)), C("#8fe3d4"), 9)
line(bez((528, 310), (548, 294), (578, 294), (596, 308)), C("#8fe3d4"), 9)
# open proud smile
d.pieslice(box(482, 390, 542, 440), 0, 180, fill=C("#7c3f2c"))
d.pieslice(box(496, 412, 528, 440), 0, 180, fill=C("#e88ca0"))
line(bez((482, 402), (502, 418), (522, 418), (542, 402)), C("#8fe3d4"), 6)
# rosy cheeks
ell(404, 392, 452, 424, C("#f2a49a", 200))
ell(572, 392, 620, 424, C("#f2a49a", 200))

# chef hat, tilted with effort
hat = [(408, 252), (402, 196), (448, 168), (486, 128), (548, 128), (588, 168), (632, 198), (622, 254)]
poly(hat, C("#ffffff"), C("#d9c9ae"), 6)
for cx, cy, r in [(452, 196, 52), (520, 168, 62), (586, 198, 50)]:
    ell(cx-r, cy-r, cx+r, cy+r, C("#ffffff"), C("#d9c9ae"), 5)
rr(410, 230, 620, 272, 18, C("#fff3df"), C("#d9c9ae"), 5)
blob(470, 190, 26, C("#f3e2c8"), seed=3)

# flour dusting: hat corner, cheek handprint, shoulders
blob(420, 520, 26, C("#ffffff", 190), seed=7)
blob(612, 528, 22, C("#ffffff", 190), seed=8)
for fx, fy in [(618, 396), (636, 386), (652, 398)]:
    ell(fx-7, fy-13, fx+7, fy+13, C("#ffffff", 225))
ell(612, 408, 646, 440, C("#ffffff", 225))

# ---------- the hilariously lopsided loaf on its tilted board ----------
# board tilts down toward the heavy drooping side
poly([(214, 690), (812, 724), (812, 760), (214, 726)], C("#a96a42"), C("#7d4f2d"), 6)
poly([(214, 690), (812, 724), (812, 740), (214, 706)], C("#c08454"))
# loaf: tall proud peak left-of-centre, concave sag, ear drooping over the edge
loaf = (bez((300, 702), (288, 606), (336, 534), (442, 514)) +
        bez((442, 514), (516, 502), (552, 540), (604, 578)) +
        bez((604, 578), (690, 622), (776, 648), (782, 706)) +
        bez((782, 706), (786, 748), (748, 770), (716, 748)) +
        bez((716, 748), (700, 728), (676, 720), (640, 718)) +
        bez((640, 718), (470, 710), (362, 708), (300, 702)))
poly(loaf, C("#d98a3d"), C("#9c5a22"), 7)
# crust shading: lit peak, shadowed droop
poly(bez((300, 702), (288, 606), (336, 534), (442, 514)) +
     bez((442, 514), (410, 600), (410, 662), (438, 710)) +
     [(300, 702)], C("#e8a34e"))
poly(bez((640, 610), (736, 640), (782, 680), (716, 748)) +
     bez((716, 748), (672, 706), (646, 656), (640, 610)), C("#b96f2a"))
ell(332, 538, 536, 616, C("#f0b45e", 140))
# light flour dusting on crust
blob(448, 550, 40, C("#fff6e3", 150), seed=11)
blob(612, 604, 28, C("#fff6e3", 125), seed=12)
# scoring slashes: short diagonal cuts following the sag
for (x, y) in [(356, 596), (442, 570), (532, 590)]:
    poly(bez((x, y+16), (x+22, y-14), (x+48, y-18), (x+66, y-8)) +
         bez((x+66, y-8), (x+44, y+8), (x+20, y+14), (x, y+16)),
         C("#ffe9c4"))
# crust speckles
for _ in range(42):
    x, y = rng.uniform(320, 740), rng.uniform(560, 700)
    r = rng.uniform(2, 5)
    ell(x-r, y-r, x+r, y+r, C("#9c5a22", rng.randint(50, 110)))
# droop tip highlight, hanging in front of the board
ell(716, 700, 778, 762, C("#e8a34e", 190))
line(bez((730, 716), (748, 736), (744, 754), (728, 762)), C("#9c5a22"), 5)
# hands gripping the tilted board ends
for cx, cy in [(256, 696), (800, 734)]:
    ell(cx-33, cy-25, cx+33, cy+29, C("#fdf6e9"), C("#cbb693"), 5)
    for i in range(3):
        line([(cx-17+i*17, cy-19), (cx-17+i*17, cy+3)], C("#cbb693"), 5)
blob(256, 682, 18, C("#ffffff", 220), seed=16)
blob(800, 720, 18, C("#ffffff", 220), seed=17)

# steam curls rising off the loaf (clear of the face)
line(bez((306, 540), (282, 500), (322, 478), (302, 440)), C("#ffffff", 170), 11)
line(bez((716, 600), (748, 562), (706, 538), (732, 498)), C("#ffffff", 170), 11)

# ---------- counter props ----------
# spilled flour sack (left)
poly([(86, 852), (96, 756), (176, 756), (190, 852)], C("#e8d3ae"), C("#bfa071"), 5)
rr(92, 736, 182, 768, 12, C("#d9bd8a"), C("#bfa071"), 4)
blob(140, 742, 34, C("#ffffff"), seed=13)
blob(216, 856, 46, C("#ffffff", 235), seed=14)
ell(118, 792, 158, 832, C("#e2725b"))
sparkle(138, 812, 13, C("#fff3df"))
# rolling pin (right), floury
line([(806, 838), (948, 792)], C("#c08454"), 44)
line([(806, 838), (948, 792)], C("#d9a468"), 32)
line([(772, 850), (812, 836)], C("#8a5632"), 18)
line([(942, 794), (982, 780)], C("#8a5632"), 18)
blob(876, 812, 30, C("#ffffff", 200), seed=15)
# wheat sprigs in a jar (far right edge)
rr(936, 664, 992, 760, 14, C("#7fb5a8", 220), C("#4e8d84"), 4)
for a in (-0.5, -0.18, 0.18, 0.5):
    x1, y1 = 964 + math.sin(a)*86, 664 - math.cos(a)*120
    line([(964, 676), (x1, y1)], C("#c99a4a"), 6)
    for t in (0.55, 0.75, 0.95):
        gx, gy = 964 + (x1-964)*t, 676 + (y1-676)*t
        ell(gx-11, gy-20, gx+11, gy+20, C("#e8b95e"), C("#c99a4a"), 3)
# scattered flour + sparkles
for _ in range(70):
    x, y = rng.uniform(30, 994), rng.uniform(858, 1000)
    r = rng.uniform(2, 7)
    ell(x-r, y-r*0.5, x+r, y+r*0.5, C("#ffffff", rng.randint(90, 200)))
for cx, cy, r in [(196, 430, 26), (838, 420, 30), (150, 560, 20),
                  (876, 560, 22), (286, 300, 18), (748, 252, 20)]:
    sparkle(cx, cy, r, C("#f2b04e"))
# airborne flour motes
for _ in range(46):
    x, y = rng.uniform(60, 964), rng.uniform(120, 760)
    r = rng.uniform(2.5, 6.5)
    ell(x-r, y-r, x+r, y+r, C("#ffffff", rng.randint(70, 160)))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
