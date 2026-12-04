# Hand-drawn pixel art rooms for The Den. Draws at 336x188, upscales 4x (nearest).
import sys, os, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixfont import draw_text, text_w

W, H, S = 336, 188, 4

def bmp(d, x, y, rows, pal):
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in pal:
                d.point((x + c, y + r), fill=pal[ch])

TROPHY = ["  yyyyy  ","yyyyyyyyy","y yyyyy y","y yyyyy y"," yyyyyyy ","  yyyyy  ","   yyy   ","    y    ","    y    ","  bbbbb  ","  bbbbb  "]
HORSE = ["          kk  ","         kkkk ","        kkkkkk","kk     kkkk  k"," kkkkkkkkk    ","  kkkkkkkk    ","  kkkkkkkk    ","  k  k  k  k  ","  k  k  k  k  ","  k  k   k k  "]
DOG = ["            k ","           kkk","kk        kkkk"," kkkkkkkkkkk  ","  kkkkkkkkk   ","  k k    k k  "," k   k  k   k "]
CANNON = ["      kk  ","  kkkkkkkk","kkkkkkkkkk","  kkkkkkk ","   k   k  ","  kkk kkk ","   k   k  "]
BELT = ["    bbbbbbbbbb    ","bbbbyyyyyyyyyybbbb","bbbyyrrryyrrryybbb","bbbyyyyyyyyyyyybbb","bbbbyyyyyyyyyybbbb","    bbbbbbbbbb    "]
GLOVE = [" rrrr ","rrrrrr","rrrrrr","rrrrrr"," rrrr ","  ww  "]
RACKET = ["  www  "," w...w ","w.....w","w.....w","w.....w"," w...w ","  www  ","   b   ","   b   ","   b   ","   b   "]

def base(theme):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    wall, wall2, trim = theme["wall"], theme["wall2"], theme["trim"]
    # back wall with panels
    d.rectangle((0, 0, W, 82), fill=wall)
    for x in range(0, W, 28):
        d.rectangle((x + 3, 8, x + 25, 60), outline=wall2)
    # ceiling beams
    d.rectangle((0, 0, W, 4), fill=(52, 28, 18))
    for x in (40, 112, 184, 256, 320):
        d.rectangle((x, 0, x + 5, 6), fill=(70, 36, 22))
    # wainscot cabinets
    d.rectangle((0, 64, W, 82), fill=theme["wood"])
    d.line((0, 64, W, 64), fill=trim)
    for x in range(4, W, 22):
        d.rectangle((x, 67, x + 18, 80), outline=(60, 28, 16))
        d.point((x + 15, 73), fill=trim)
    # floor
    d.rectangle((0, 83, W, H), fill=theme["floor"])
    for y in range(86, H, 6):
        d.line((0, y, W, y), fill=theme["floor_line"])
        off = (y // 6 % 3) * 17
        for x in range(off, W, 52):
            d.line((x, y, x, y + 5), fill=theme["floor_line"])
    rnd = random.Random(7)
    for _ in range(70):  # light glints
        x, y = rnd.randrange(W), rnd.randrange(88, H)
        d.line((x, y, x + rnd.randrange(3, 10), y), fill=theme["glint"])
    d.line((0, 83, W, 83), fill=trim)
    return img, d

def window(d, theme):
    d.rectangle((3, 9, 41, 58), fill=(40, 24, 14))
    d.rectangle((6, 12, 38, 55), fill=(14, 18, 40))
    rnd = random.Random(3)
    for i in range(7):
        bx, bh = 6 + i * 5, rnd.randrange(12, 30)
        d.rectangle((bx, 55 - bh, bx + 4, 55), fill=(24, 26, 52))
        for _ in range(4):
            d.point((bx + rnd.randrange(1, 4), 55 - rnd.randrange(2, bh)), fill=(250, 210, 110))
    d.ellipse((28, 15, 34, 21), fill=(245, 240, 210))
    d.line((22, 12, 22, 55), fill=(40, 24, 14)); d.line((6, 33, 38, 33), fill=(40, 24, 14))
    for y in range(10, 26, 2):
        d.line((6, y, 38, y), fill=(70, 40, 24))  # blinds
    d.rectangle((1, 58, 43, 61), fill=theme["wood"])

def pendant(d, x, glow):
    d.line((x, 4, x, 10), fill=(30, 20, 14))
    d.polygon([(x - 6, 16), (x - 3, 10), (x + 3, 10), (x + 6, 16)], fill=(160, 100, 40))
    d.line((x - 4, 16, x + 4, 16), fill=glow)

def neon(img, x, y, text, col):
    w = text_w(text) + 6
    layer = Image.new("RGB", (W, H))
    ld = ImageDraw.Draw(layer)
    ld.rectangle((x, y, x + w, y + 12), outline=col)
    draw_text(lambda a, b, c: ld.point((a, b), fill=c), x + 3, y + 3, text, col)
    glow = layer.filter(ImageFilter.GaussianBlur(2.2))
    out = Image.composite(img, img, Image.new("L", (W, H), 255))
    from PIL import ImageChops
    img.paste(ImageChops.add(img, glow))
    d = ImageDraw.Draw(img)
    light = tuple(min(255, c + 90) for c in col)
    d.rectangle((x, y, x + w, y + 12), outline=col)
    draw_text(lambda a, b, c: d.point((a, b), fill=c), x + 3, y + 3, text, light)

def screens(d, theme):
    d.rectangle((115, 13, 227, 63), fill=(18, 18, 22))
    cells = [(117, 15, 151, 37), (154, 15, 188, 37), (191, 15, 225, 37),
             (117, 40, 151, 61), (154, 40, 188, 61), (191, 40, 225, 61)]
    for i, (a, b, c, e) in enumerate(cells):
        d.rectangle((a, b, c, e), fill=(10, 22, 16))
        theme["screen"](d, i, a, b, c, e)
    d.rectangle((115, 63, 227, 64), fill=(40, 40, 46))

def chart(d, a, b, c, e, col=(90, 230, 120)):
    pts, rnd = [], random.Random(a * 7 + b)
    y = e - 4
    for x in range(a + 3, c - 2, 4):
        y = max(b + 4, min(e - 3, y + rnd.randrange(-4, 3)))
        pts.append((x, y))
    d.line(pts, fill=col)

def bars(d, a, b, c, e, col=(90, 230, 120)):
    rnd = random.Random(a + b * 3)
    for x in range(a + 4, c - 3, 5):
        h = rnd.randrange(3, e - b - 4)
        d.rectangle((x, e - 2 - h, x + 2, e - 2), fill=col)

def table(d, a, b, c, e, col=(90, 230, 120)):
    for y in range(b + 4, e - 2, 4):
        d.line((a + 3, y, c - 3, y), fill=(40, 90, 60))
        d.line((a + 3, y, a + 10, y), fill=col)

def monitor(d, x, y, col):
    d.rectangle((x, y, x + 13, y + 9), fill=(20, 20, 24))
    d.rectangle((x + 1, y + 1, x + 12, y + 8), fill=(12, 40, 26))
    d.line([(x + 2, y + 7), (x + 5, y + 5), (x + 8, y + 6), (x + 11, y + 2)], fill=col)
    d.rectangle((x + 6, y + 10, x + 7, y + 11), fill=(30, 30, 34))

def lamp(d, x, y):
    d.rectangle((x, y + 6, x + 4, y + 7), fill=(170, 130, 50))
    d.line((x + 2, y + 2, x + 2, y + 6), fill=(170, 130, 50))
    d.polygon([(x - 1, y + 3), (x + 1, y), (x + 4, y), (x + 6, y + 3)], fill=(60, 170, 70))

def desk(d, x0, x1, top, theme):
    cx = (x0 + x1) // 2
    monitor(d, cx - 15, top - 12, theme["accent_screen"])
    monitor(d, cx + 1, top - 12, theme["accent_screen"])
    lamp(d, x0 + 3, top - 8)
    d.rectangle((x1 - 9, top - 3, x1 - 4, top - 1), fill=(235, 230, 215))
    d.rectangle((x0, top, x1, top + 4), fill=(150, 80, 36))
    d.line((x0, top, x1, top), fill=(190, 110, 50))
    d.rectangle((x0 + 1, top + 5, x0 + 16, top + 22), fill=(120, 60, 28))
    d.rectangle((x1 - 16, top + 5, x1 - 1, top + 22), fill=(120, 60, 28))
    for yy in range(top + 8, top + 22, 5):
        d.line((x0 + 4, yy, x0 + 13, yy), fill=(80, 38, 18))
        d.line((x1 - 13, yy, x1 - 4, yy), fill=(80, 38, 18))
        d.point((x0 + 8, yy - 2), fill=(210, 170, 70)); d.point((x1 - 8, yy - 2), fill=(210, 170, 70))
    # chair (back to viewer)
    d.rectangle((cx - 7, top + 4, cx + 7, top + 16), fill=(44, 46, 56))
    d.rectangle((cx - 6, top + 5, cx + 6, top + 15), fill=(58, 60, 72))
    d.rectangle((cx - 1, top + 17, cx + 1, top + 21), fill=(30, 30, 34))
    d.line((cx - 7, top + 22, cx + 7, top + 22), fill=(30, 30, 34))
    d.point((cx - 7, top + 23), fill=(20, 20, 20)); d.point((cx + 7, top + 23), fill=(20, 20, 20))

def director(d, theme):
    d.rectangle((222, 86, 334, 98), fill=(100, 46, 26))
    d.line((222, 86, 334, 86), fill=theme["trim"])
    d.line((222, 98, 334, 98), fill=theme["accent"])
    d.rectangle((268, 56, 284, 74), fill=(80, 30, 20))  # big chair back
    d.rectangle((270, 58, 282, 72), fill=(110, 44, 28))
    for yy in (61, 66):
        for xx in (272, 276, 280):
            d.point((xx, yy), fill=(160, 90, 50))
    d.rectangle((232, 70, 314, 74), fill=(150, 80, 36))
    d.line((232, 70, 314, 70), fill=(190, 110, 50))
    d.rectangle((234, 75, 312, 88), fill=(120, 60, 28))
    for xx in range(238, 310, 12):
        d.rectangle((xx, 77, xx + 9, 86), outline=(80, 38, 18))
    lamp(d, 238, 62)
    d.rectangle((292, 67, 300, 69), fill=(40, 30, 20))  # books

def plant(d, x, y):
    d.polygon([(x - 6, y), (x + 6, y), (x + 4, y + 12), (x - 4, y + 12)], fill=(150, 80, 40))
    for i, (dx, dy) in enumerate([(-8, -10), (-4, -16), (0, -19), (5, -15), (9, -9), (-10, -4), (10, -3)]):
        d.line((x, y, x + dx, y + dy), fill=(50, 140, 60) if i % 2 else (70, 170, 70))
        d.point((x + dx, y + dy), fill=(110, 200, 90))

def frame(d, x, y, w, h, inner, outline=(170, 130, 60)):
    d.rectangle((x, y, x + w, y + h), fill=outline)
    d.rectangle((x + 1, y + 1, x + w - 1, y + h - 1), fill=inner)

def jersey(d, x, y, body, stripe, num_col=(255, 255, 255)):
    frame(d, x, y, 18, 20, (30, 30, 34))
    d.rectangle((x + 4, y + 4, x + 14, y + 17), fill=body)
    d.rectangle((x + 2, y + 4, x + 16, y + 8), fill=body)
    d.rectangle((x + 4, y + 9, x + 14, y + 10), fill=stripe)

def finish(img, name, theme):
    d = ImageDraw.Draw(img)
    pendant(d, 60, (255, 220, 140)); pendant(d, 166, (255, 220, 140)); pendant(d, 290, (255, 220, 140))
    plant(d, 8, 172); plant(d, 326, 172)
    big = img.resize((W * S, H * S), Image.NEAREST)
    big.save(name)

# ---------------- themes ----------------
def common(theme, sign, feature, right_wall, floor_feature, extras=None):
    img, d = base(theme)
    window(d, theme)
    screens(d, theme)
    right_wall(d)
    feature(d)
    floor_feature(d)
    director(d, theme)
    desk(d, 62, 128, 98, theme)
    desk(d, 200, 268, 98, theme)
    if extras: extras(d)
    desk(d, 40, 116, 140, theme)
    desk(d, 212, 290, 140, theme)
    neon(img, 44, 16, sign, theme["neon"])
    return img

def tennis():
    t = dict(wall=(26, 58, 40), wall2=(36, 74, 52), trim=(214, 180, 96), wood=(110, 62, 34), floor=(96, 52, 34),
             floor_line=(78, 40, 26), glint=(140, 84, 52), neon=(236, 212, 120), accent=(214, 180, 96),
             accent_screen=(120, 230, 120))
    def screen(d, i, a, b, c, e):
        if i in (0, 1, 2) and i != 1:
            col = (46, 120, 60) if i == 0 else (40, 90, 160)
            d.rectangle((a + 3, b + 3, c - 3, e - 3), fill=col)
            d.rectangle((a + 6, b + 5, c - 6, e - 5), outline=(240, 240, 240))
            d.line(((a + c) // 2, b + 5, (a + c) // 2, e - 5), fill=(240, 240, 240))
        elif i == 1:
            d.rectangle((a + 3, b + 3, c - 3, e - 3), fill=(176, 92, 52))
            d.rectangle((a + 6, b + 5, c - 6, e - 5), outline=(240, 240, 240))
            d.ellipse(((a + c) // 2 + 5, b + 9, (a + c) // 2 + 7, b + 11), fill=(220, 240, 60))
        else:
            [chart, bars, table][i - 3](d, a, b, c, e)
    t["screen"] = screen
    def feature(d):  # crossed rackets + trophy
        bmp(d, 52, 32, RACKET, {"w": (240, 240, 235), ".": (190, 190, 180), "b": (120, 70, 40)})
        bmp(d, 92, 32, RACKET, {"w": (240, 240, 235), ".": (190, 190, 180), "b": (120, 70, 40)})
        bmp(d, 68, 40, TROPHY, {"y": (236, 196, 80), "b": (90, 50, 30)})
        d.rectangle((50, 53, 104, 56), fill=(120, 70, 40))
    def right(d):
        frame(d, 232, 12, 34, 22, (240, 236, 222))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 235, 15, "GRASS", (40, 110, 60))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 235, 24, "CLAY", (176, 92, 52))
        # chandelier
        for k in range(5):
            d.point((166 - 8 + k * 4, 9), fill=(255, 230, 160))
        frame(d, 272, 12, 18, 20, (40, 90, 160)); frame(d, 296, 12, 18, 20, (176, 92, 52))
        bmp(d, 299, 16, TROPHY, {"y": (236, 196, 80), "b": (90, 50, 30)})
        bmp(d, 275, 16, TROPHY, {"y": (220, 220, 230), "b": (90, 50, 30)})
    def floor(d):  # grass-court rug
        d.rectangle((126, 108, 206, 186), fill=(54, 120, 60))
        for y in range(110, 186, 8):
            d.rectangle((127, y, 205, y + 3), fill=(62, 134, 66))
        d.rectangle((132, 114, 200, 180), outline=(240, 240, 235))
        d.line((166, 114, 166, 180), fill=(240, 240, 235))
        d.line((132, 147, 200, 147), fill=(220, 220, 210))
    def extras(d):  # champagne bucket on a side table
        d.rectangle((176, 116, 186, 118), fill=(150, 80, 36)); d.line((181, 119, 181, 128), fill=(120, 60, 28))
        d.rectangle((178, 110, 184, 116), fill=(200, 200, 210)); d.line((180, 104, 180, 110), fill=(40, 90, 50))
        d.point((180, 103), fill=(236, 196, 80))
    return common(t, "TENNIS CLUB", feature, right, floor, extras), t

def ufc():
    t = dict(wall=(30, 30, 36), wall2=(44, 44, 52), trim=(200, 40, 40), wood=(52, 44, 44), floor=(40, 36, 38),
             floor_line=(30, 26, 28), glint=(70, 60, 64), neon=(255, 60, 50), accent=(220, 40, 40),
             accent_screen=(255, 90, 80))
    def screen(d, i, a, b, c, e):
        cx, cy = (a + c) // 2, (b + e) // 2
        if i == 1:
            pts = [(cx - 6, cy - 9), (cx + 6, cy - 9), (cx + 12, cy - 3), (cx + 12, cy + 3), (cx + 6, cy + 9),
                   (cx - 6, cy + 9), (cx - 12, cy + 3), (cx - 12, cy - 3)]
            d.polygon(pts, fill=(200, 200, 200), outline=(40, 40, 40))
            d.point((cx - 3, cy), fill=(200, 40, 40)); d.point((cx + 3, cy), fill=(40, 60, 200))
        elif i in (0, 2):
            d.rectangle((a + 4, b + 4, c - 4, e - 4), fill=(30, 30, 30))
            for k in range(3):
                w = random.Random(i * 10 + k).randrange(6, 26)
                col = (220, 60, 50) if i == 0 else (60, 90, 220)
                d.rectangle((a + 6, b + 6 + k * 5, a + 6 + w, b + 8 + k * 5), fill=col)
        else:
            [chart, bars, table][i - 3](d, a, b, c, e, (255, 110, 90))
    t["screen"] = screen
    def feature(d):
        bmp(d, 58, 34, BELT, {"b": (20, 20, 20), "y": (236, 196, 80), "r": (200, 40, 40)})
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 56, 46, "JUDGES??", (240, 240, 240))
    def right(d):
        frame(d, 232, 12, 40, 22, (240, 230, 200), (200, 40, 40))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 235, 15, "NO TAP", (30, 30, 30))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 235, 24, "OUTS", (200, 40, 40))
        bmp(d, 282, 16, GLOVE, {"r": (200, 40, 40), "w": (240, 240, 240)})
        bmp(d, 292, 16, GLOVE, {"r": (40, 60, 200), "w": (240, 240, 240)})
        # chain link fence panel
        for k in range(0, 20, 3):
            d.line((304 + k % 9, 10 + k, 312, 10 + k), fill=(120, 120, 130))
    def floor(d):
        cx, cy = 166, 146
        pts = [(cx - 22, cy - 34), (cx + 22, cy - 34), (cx + 40, cy - 16), (cx + 40, cy + 16), (cx + 22, cy + 36),
               (cx - 22, cy + 36), (cx - 40, cy + 16), (cx - 40, cy - 16)]
        d.polygon(pts, fill=(24, 24, 26), outline=(210, 40, 40))
        d.ellipse((cx - 10, cy - 8, cx + 10, cy + 8), outline=(210, 40, 40))
    def extras(d):  # punching bag + rubber chicken on director desk
        d.line((176, 4, 176, 92), fill=(40, 40, 40))
        d.rectangle((171, 92, 181, 116), fill=(150, 30, 30)); d.rectangle((171, 92, 181, 94), fill=(30, 30, 30))
        d.rectangle((171, 114, 181, 116), fill=(30, 30, 30))
        d.rectangle((304, 64, 309, 69), fill=(250, 220, 60)); d.point((310, 65), fill=(240, 120, 40))
    return common(t, "UFC ROOM", feature, right, floor, extras), t

def racing():
    t = dict(wall=(26, 54, 38), wall2=(36, 70, 50), trim=(230, 196, 100), wood=(110, 62, 34), floor=(104, 48, 32),
             floor_line=(84, 38, 24), glint=(140, 74, 48), neon=(240, 200, 90), accent=(230, 196, 100),
             accent_screen=(120, 230, 120))
    def screen(d, i, a, b, c, e):
        if i in (0, 1):
            d.rectangle((a + 2, b + 2, c - 2, e - 2), fill=(50, 120, 50))
            d.rectangle((a + 2, b + 10, c - 2, e - 6), fill=(150, 100, 60))
            d.line((a + 2, b + 9, c - 2, b + 9), fill=(240, 240, 240))
            for k, col in enumerate([(220, 50, 50), (50, 80, 220), (240, 200, 60), (240, 240, 240)]):
                d.rectangle((a + 6 + k * 7, b + 12 + (k % 2) * 3, a + 9 + k * 7, b + 13 + (k % 2) * 3), fill=col)
        elif i == 2:
            table(d, a, b, c, e, (240, 200, 90))
        else:
            [chart, bars, table][i - 3](d, a, b, c, e)
    t["screen"] = screen
    def feature(d):  # form guide board
        frame(d, 50, 30, 54, 30, (20, 30, 24))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 53, 32, "FORM", (240, 200, 90))
        for k, row in enumerate(["1 5/1", "2 9/2", "3 12/1"]):
            draw_text(lambda a, b, c: d.point((a, b), fill=c), 53, 41 + k * 6, row[:1], (240, 240, 240))
            d.line((61, 44 + k * 6, 84, 44 + k * 6), fill=(120, 160, 120))
    def right(d):
        frame(d, 232, 12, 24, 20, (230, 220, 190)); bmp(d, 237, 17, HORSE, {"k": (50, 30, 20)})
        frame(d, 262, 12, 24, 20, (230, 220, 190)); bmp(d, 267, 20, DOG, {"k": (60, 60, 70)})
        # horseshoe
        d.arc((296, 14, 310, 30), 200, 340, fill=(190, 190, 200), width=2)
        d.line((297, 24, 298, 30), fill=(190, 190, 200)); d.line((309, 24, 308, 30), fill=(190, 190, 200))
    def floor(d):  # track rug
        d.rounded_rectangle((124, 110, 208, 184), 30, fill=(150, 100, 60))
        d.rounded_rectangle((138, 124, 194, 170), 18, fill=(58, 120, 56))
        d.rounded_rectangle((124, 110, 208, 184), 30, outline=(240, 240, 235))
        d.line((166, 110, 166, 124), fill=(240, 240, 235))
    def extras(d):  # hay bale + armchair, chill corner
        d.rectangle((174, 108, 192, 118), fill=(220, 186, 90))
        for y in (110, 113, 116):
            d.line((174, y, 192, y), fill=(190, 150, 60))
        d.rectangle((150, 100, 162, 112), fill=(40, 90, 60)); d.rectangle((148, 104, 164, 114), fill=(50, 110, 70))
    return common(t, "RACING ROOM", feature, right, floor, extras), t

def soccer():
    t = dict(wall=(26, 50, 40), wall2=(36, 66, 52), trim=(220, 50, 50), wood=(110, 62, 34), floor=(100, 46, 32),
             floor_line=(82, 38, 24), glint=(140, 72, 48), neon=(255, 70, 70), accent=(220, 50, 50),
             accent_screen=(120, 230, 120))
    def screen(d, i, a, b, c, e):
        if i == 1:
            d.rectangle((a + 2, b + 2, c - 2, e - 2), fill=(50, 130, 60))
            for x in range(a + 2, c - 2, 6):
                d.rectangle((x, b + 2, x + 2, e - 2), fill=(60, 146, 70))
            d.rectangle((a + 4, b + 4, c - 4, e - 4), outline=(240, 240, 240))
            d.line(((a + c) // 2, b + 4, (a + c) // 2, e - 4), fill=(240, 240, 240))
            d.ellipse(((a + c) // 2 - 4, (b + e) // 2 - 4, (a + c) // 2 + 4, (b + e) // 2 + 4), outline=(240, 240, 240))
        elif i in (0, 2):
            table(d, a, b, c, e, (255, 120, 110) if i == 0 else (120, 230, 120))
        else:
            [chart, bars, table][i - 3](d, a, b, c, e)
    t["screen"] = screen
    def feature(d):  # scarves
        for k, (c1, c2) in enumerate([((220, 40, 40), (245, 245, 245)), ((220, 40, 40), (20, 40, 110)), ((245, 245, 245), (220, 40, 40))]):
            x = 54 + k * 17
            d.line((x - 2, 30, x + 14, 30), fill=(120, 70, 40))
            for y in range(31, 60, 4):
                d.rectangle((x, y, x + 4, y + 1), fill=c1); d.rectangle((x, y + 2, x + 4, y + 3), fill=c2)
            for y in range(31, 52, 4):
                d.rectangle((x + 8, y, x + 12, y + 1), fill=c1); d.rectangle((x + 8, y + 2, x + 12, y + 3), fill=c2)
    def right(d):
        jersey(d, 232, 12, (220, 40, 40), (245, 245, 245))
        jersey(d, 256, 12, (245, 245, 245), (220, 40, 40))
        frame(d, 282, 12, 26, 20, (240, 236, 222)); bmp(d, 290, 18, CANNON, {"k": (200, 40, 40)})
    def floor(d):  # pitch rug
        d.rectangle((126, 108, 206, 186), fill=(50, 126, 58))
        for x in range(126, 206, 10):
            d.rectangle((x, 108, x + 4, 186), fill=(58, 140, 66))
        d.rectangle((130, 112, 202, 182), outline=(240, 240, 235))
        d.line((130, 147, 202, 147), fill=(240, 240, 235))
        d.ellipse((156, 137, 176, 157), outline=(240, 240, 235))
    def extras(d):  # ball + mini goal
        d.ellipse((150, 110, 156, 116), fill=(245, 245, 245)); d.point((153, 113), fill=(20, 20, 20))
        d.rectangle((176, 100, 194, 112), outline=(240, 240, 240))
        for x in range(178, 194, 3):
            d.line((x, 101, x, 112), fill=(170, 170, 170))
    return common(t, "SOCCER ROOM", feature, right, floor, extras), t

def cricket():
    t = dict(wall=(30, 52, 36), wall2=(40, 68, 48), trim=(232, 222, 196), wood=(116, 70, 38), floor=(104, 58, 34),
             floor_line=(84, 44, 26), glint=(146, 90, 54), neon=(240, 230, 200), accent=(232, 222, 196),
             accent_screen=(120, 230, 120))
    def screen(d, i, a, b, c, e):
        cx, cy = (a + c) // 2, (b + e) // 2
        if i == 1:  # oval from above
            d.rectangle((a + 2, b + 2, c - 2, e - 2), fill=(30, 40, 50))
            d.ellipse((a + 4, b + 3, c - 4, e - 3), fill=(56, 134, 62))
            d.ellipse((a + 10, b + 7, c - 10, e - 7), outline=(80, 156, 84))
            d.rectangle((cx - 1, cy - 4, cx + 1, cy + 4), fill=(196, 170, 110))
        elif i in (0, 2):  # scorecard
            d.rectangle((a + 2, b + 2, c - 2, e - 2), fill=(16, 30, 20))
            for k, y in enumerate(range(b + 4, e - 3, 3)):
                d.line((a + 4, y, a + 4 + (k * 7) % 14 + 6, y), fill=(240, 236, 220))
                d.line((c - 8, y, c - 5, y), fill=(236, 196, 80))
        else:
            [chart, bars, table][i - 3](d, a, b, c, e)
    t["screen"] = screen
    def feature(d):  # crossed bats over a set of stumps
        wood, grip = (222, 196, 140), (40, 60, 120)
        for k in range(16):
            d.point((56 + k, 36 + k), fill=wood); d.point((57 + k, 36 + k), fill=wood); d.point((58 + k, 36 + k), fill=(196, 170, 110))
            d.point((98 - k, 36 + k), fill=wood); d.point((97 - k, 36 + k), fill=wood); d.point((96 - k, 36 + k), fill=(196, 170, 110))
        d.rectangle((52, 32, 55, 35), fill=grip); d.rectangle((99, 32, 102, 35), fill=grip)
        for x in (72, 77, 82):
            d.rectangle((x, 42, x + 1, 58), fill=(232, 222, 196))
        d.rectangle((72, 41, 77, 41), fill=(196, 150, 80)); d.rectangle((78, 41, 83, 41), fill=(196, 150, 80))
        d.ellipse((88, 54, 92, 58), fill=(190, 30, 36)); d.point((90, 56), fill=(240, 240, 240))
        d.rectangle((50, 59, 104, 61), fill=(120, 70, 40))
    def right(d):  # old scoreboard + honours board
        d.rectangle((230, 10, 286, 36), fill=(20, 40, 26)); d.rectangle((230, 10, 286, 36), outline=(170, 130, 60))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 233, 13, "TOTAL", (240, 236, 220))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 233, 23, "WKTS", (240, 236, 220))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 262, 13, "247", (236, 196, 80))
        draw_text(lambda a, b, c: d.point((a, b), fill=c), 268, 23, "6", (236, 196, 80))
        frame(d, 292, 10, 22, 26, (96, 56, 30))
        for y in range(14, 34, 4):
            d.line((295, y, 310, y), fill=(236, 196, 80))
    def floor(d):  # outfield rug with a pitch strip
        d.rectangle((126, 108, 206, 186), fill=(54, 124, 60))
        for y in range(108, 186, 8):
            d.rectangle((126, y, 206, y + 3), fill=(62, 138, 68))
        d.rectangle((158, 112, 174, 182), fill=(196, 172, 118))
        d.line((156, 120, 176, 120), fill=(240, 240, 235)); d.line((156, 174, 176, 174), fill=(240, 240, 235))
        for x in (163, 166, 169):
            d.line((x, 114, x, 119), fill=(240, 236, 220)); d.line((x, 175, x, 180), fill=(240, 236, 220))
    def extras(d):  # tea urn and scones on a side table
        d.rectangle((176, 116, 190, 118), fill=(150, 80, 36)); d.line((178, 119, 178, 128), fill=(120, 60, 28)); d.line((188, 119, 188, 128), fill=(120, 60, 28))
        d.rectangle((178, 106, 184, 115), fill=(200, 200, 210)); d.point((185, 112), fill=(160, 160, 170))
        d.rectangle((186, 113, 189, 115), fill=(220, 180, 120))
    return common(t, "CRICKET", feature, right, floor, extras), t

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for name, fn in [("tennis", tennis), ("ufc", ufc), ("racing", racing), ("soccer", soccer), ("cricket", cricket)]:
        img, theme = fn()
        finish(img, os.path.join(out, name + ".png"), theme)
        print("wrote", name)
