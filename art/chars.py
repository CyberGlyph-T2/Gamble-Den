# Hand-drawn pixel characters for The Den. Frames are 16x24; sheet is upscaled.
import sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixfont import draw_text, text_w

FW, FH = 16, 24
OUT = (24, 16, 14)

def frame_img():
    return Image.new("RGBA", (FW, FH), (0, 0, 0, 0))

def rect(d, x0, y0, x1, y1, c):
    d.rectangle((x0, y0, x1, y1), fill=c)

def draw(c, pose):
    """pose: front, talk, walk1, walk2, back, sit"""
    im = frame_img(); d = ImageDraw.Draw(im)
    skin, hair, top, pants, shoe = c["skin"], c["hair"], c["top"], c["pants"], c["shoes"]
    wide = c.get("wide", 0)
    side = pose in ("walk1", "walk2")
    back = pose in ("back", "sit")
    bx0, bx1 = 4 - wide, 11 + wide
    if side:
        bx0, bx1 = 5 - wide // 2, 10 + wide // 2
    # legs
    if pose == "sit":
        rect(d, 5, 18, 10, 19, pants)  # thighs hidden by chair, just a hint
    elif side:
        a = 1 if pose == "walk1" else -1
        rect(d, 6 + a, 18, 7 + a, 22, pants); rect(d, 8 - a, 18, 9 - a, 22, pants)
        rect(d, 6 + a, 23, 8 + a, 23, shoe); rect(d, 8 - a, 23, 10 - a, 23, shoe)
    else:
        rect(d, 5, 18, 7, 22, pants); rect(d, 8, 18, 10, 22, pants)
        rect(d, 4, 23, 7, 23, shoe); rect(d, 8, 23, 11, 23, shoe)
    # body
    rect(d, bx0, 10, bx1, 17, top)
    if c.get("hoops") and not side:
        for y in (12, 15):
            rect(d, bx0, y, bx1, y, c["hoops"][0])
        rect(d, bx0, 13, bx1, 13, c["hoops"][1])
    if c.get("trim"):
        rect(d, 6, 10, 9, 10, c["trim"])
    if c.get("bikini"):
        pk, dot = c["bikini"]
        rect(d, bx0, 10, bx1, 17, c["skin_body"])
        if not back or True:
            rect(d, bx0, 11, bx1, 12, pk)
        rect(d, bx0, 16, bx1, 17, pk)
        for (px, py) in ((bx0 + 1, 11), (bx1 - 1, 12), (bx0 + 2, 16), (bx1 - 2, 17)):
            d.point((px, py), fill=dot)
        if not side and not back:
            d.point((7, 12), fill=c["skin_body"]); d.point((8, 12), fill=c["skin_body"])
    if c.get("ruff"):
        a, b = c["ruff"]
        for x in range(bx0, bx1 + 1):
            d.point((x, 10), fill=a if x % 2 else b)
        for x in range(bx0 + 1, bx1):
            d.point((x, 9), fill=b if x % 2 else a)
    if c.get("plaid"):
        for x in range(bx0, bx1 + 1, 3):
            rect(d, x, 10, x, 17, c["plaid"])
        rect(d, bx0, 13, bx1, 13, c["plaid"])
    if c.get("qzip") and not back and not side:
        rect(d, 7, 10, 8, 10, c["qzip"]); d.point((7, 11), fill=(200, 200, 205)); d.point((7, 12), fill=(200, 200, 205))
    if c.get("hood"):
        if back: rect(d, 5, 10, 10, 12, c["hood"])
        elif not side: d.point((6, 11), fill=(240, 240, 240)); d.point((9, 11), fill=(240, 240, 240)); d.point((6, 12), fill=(240, 240, 240)); d.point((9, 12), fill=(240, 240, 240))
    if c.get("collar") and not back:
        rect(d, 6, 10, 9, 10, c["collar"])
    if c.get("jacket") and not back and not side:
        rect(d, bx0, 10, 6, 17, c["jacket"]); rect(d, 9, 10, bx1, 17, c["jacket"])
    # arms
    if side:
        rect(d, 7, 11, 8, 16, c.get("jacket", top)); rect(d, 7, 17, 8, 17, skin)
    else:
        ac = c.get("jacket", top)
        rect(d, bx0 - 1, 11, bx0 - 1, 16, ac); rect(d, bx1 + 1, 11, bx1 + 1, 16, ac)
        rect(d, bx0 - 1, 17, bx0 - 1, 17, skin); rect(d, bx1 + 1, 17, bx1 + 1, 17, skin)
    # neck + head
    rect(d, 7, 9, 8, 9, skin)
    if side:
        rect(d, 6, 2, 10, 8, skin)
    else:
        rect(d, 5, 2, 10, 8, skin)
    # hair styles
    style = c["style"]
    if back:
        rect(d, 5, 1, 10, 8, hair)
        if style == "bald_grey": rect(d, 5, 1, 10, 3, skin); rect(d, 5, 4, 10, 8, hair)
        if style == "mullet": rect(d, 5, 9, 10, 11, hair)
        if style == "ponytail": rect(d, 7, 9, 8, 13, hair)
        if style == "bun": rect(d, 6, 0, 9, 1, hair)
        if style == "cap_back": rect(d, 5, 1, 10, 3, c["cap"]); rect(d, 6, 4, 9, 5, c["cap"])
        if style == "curls": rect(d, 3, 0, 12, 9, hair); rect(d, 4, 10, 11, 10, hair)
        if style == "space_buns": rect(d, 2, 0, 4, 3, hair); rect(d, 11, 0, 13, 3, hair); rect(d, 7, 0, 8, 0, c["bow"])
        if style == "bald": rect(d, 5, 1, 10, 8, skin); d.point((6, 2), fill=c.get("shine", skin))
        if style == "long": rect(d, 4, 1, 11, 13, hair)
        if style == "fade": rect(d, 5, 0, 10, 2, hair); rect(d, 5, 3, 10, 8, c.get("fade_lo", hair))
        if style == "cap_fwd": rect(d, 5, 1, 10, 4, c["cap"]); rect(d, 5, 5, 10, 8, hair)
        if style == "slick": rect(d, 5, 1, 10, 7, hair)
        if style == "shortcurly": rect(d, 4, 0, 11, 6, hair)
        if style == "hijab": rect(d, 4, 0, 11, 11, hair); rect(d, 5, 12, 10, 12, hair)
        if style == "locs":
            rect(d, 4, 1, 11, 14, hair)
            for x in (5, 7, 9): rect(d, x, 4, x, 14, c.get("hair_hi", hair))
    else:
        if style == "short": rect(d, 5, 1, 10, 2, hair); rect(d, 5, 3, 5, 4, hair)
        if style == "bald_grey": rect(d, 5, 3, 5, 5, hair); rect(d, 10, 3, 10, 5, hair); rect(d, 6, 1, 9, 1, skin)
        if style == "ponytail":
            rect(d, 5, 1, 10, 3, hair)
            rect(d, 11 if not side else 4, 3, 11 if not side else 5, 9, hair)
        if style == "bun": rect(d, 5, 1, 10, 2, hair); rect(d, 6, 0, 9, 0, hair)
        if style == "mullet": rect(d, 5, 1, 10, 2, hair); rect(d, 4, 4, 4, 9, hair); rect(d, 11, 4, 11, 9, hair)
        if style == "buzz": rect(d, 5, 1, 10, 1, hair)
        if style == "space_buns":
            rect(d, 5, 1, 10, 2, hair); d.point((5, 3), fill=hair); d.point((10, 3), fill=hair)
            if side:
                rect(d, 4, 0, 6, 3, hair)
            else:
                rect(d, 2, 0, 4, 3, hair); rect(d, 11, 0, 13, 3, hair)
                d.point((3, 1), fill=c["hair_hi"]); d.point((12, 1), fill=c["hair_hi"])
            rect(d, 6, 0, 9, 0, c["bow"]); d.point((7, 0), fill=(255, 255, 255)) if not side else None
        if style == "curls":
            if side:
                rect(d, 4, 0, 10, 2, hair); rect(d, 3, 1, 6, 9, hair)
            else:
                rect(d, 4, 0, 11, 2, hair); rect(d, 3, 1, 4, 9, hair); rect(d, 11, 1, 12, 9, hair)
                d.point((5, 3), fill=hair); d.point((10, 3), fill=hair)
            for (px, py) in ((4, 0), (8, 0), (12, 2), (3, 5), (12, 7)):
                if not (side and px > 10): d.point((px, py), fill=c.get("hair_hi", hair))
        if style == "bald": d.point((6 if not side else 8, 2), fill=c.get("shine", skin))
        if style == "hijab":
            if side:
                rect(d, 5, 0, 10, 2, hair); rect(d, 4, 1, 7, 10, hair); rect(d, 6, 9, 10, 10, hair)
            else:
                rect(d, 4, 0, 11, 2, hair); rect(d, 4, 3, 4, 10, hair); rect(d, 11, 3, 11, 10, hair)
                rect(d, 5, 9, 10, 10, hair); d.point((5, 3), fill=hair); d.point((10, 3), fill=hair)
                if c.get("hair_hi"): rect(d, 5, 1, 7, 1, c["hair_hi"])
        if style == "locs":
            rect(d, 5, 1, 10, 2, hair)
            if side: rect(d, 4, 1, 6, 13, hair); d.point((5, 6), fill=c.get("hair_hi", hair)); d.point((5, 10), fill=c.get("hair_hi", hair))
            else:
                rect(d, 4, 2, 4, 13, hair); rect(d, 11, 2, 11, 13, hair); rect(d, 3, 5, 3, 12, hair); rect(d, 12, 5, 12, 12, hair)
                for (px, py) in ((4, 6), (11, 8), (3, 10), (12, 7), (7, 1)): d.point((px, py), fill=c.get("hair_hi", hair))
        if style == "long":
            rect(d, 5, 1, 10, 2, hair)
            if side: rect(d, 4, 1, 6, 12, hair)
            else: rect(d, 4, 2, 4, 12, hair); rect(d, 11, 2, 11, 12, hair); d.point((5, 3), fill=hair)
            if c.get("hair_hi"): d.point((6, 1), fill=c["hair_hi"])
        if style == "shortcurly":
            rect(d, 5, 0, 10, 2, hair)
            if side: rect(d, 5, 1, 6, 4, hair)
            else: rect(d, 4, 1, 4, 4, hair); rect(d, 11, 1, 11, 4, hair)
            for (px, py) in ((5, 0), (8, 0), (10, 1), (6, 2)):
                d.point((px, py), fill=c.get("hair_hi", hair))
        if style == "fade":
            rect(d, 5, 0, 10, 1, hair)
            if not side: rect(d, 5, 2, 5, 3, c.get("fade_lo", hair)); rect(d, 10, 2, 10, 3, c.get("fade_lo", hair))
            else: rect(d, 6, 2, 7, 3, c.get("fade_lo", hair))
        if style == "slick":
            rect(d, 5, 1, 10, 2, hair); d.point((5, 3), fill=hair)
            if c.get("hair_hi"): rect(d, 6, 1, 8, 1, c["hair_hi"])
        if style == "cap_fwd":
            rect(d, 5, 0, 10, 2, c["cap"])
            if side: rect(d, 9, 3, 12, 3, c.get("brim", c["cap"]))
            else: rect(d, 4, 3, 11, 3, c.get("brim", c["cap"]))
            rect(d, 5, 4, 5, 5, hair) if not side else None
        if style == "cap_back":
            rect(d, 5, 0, 10, 2, c["cap"]); rect(d, 9 if not side else 4, 3, 11 if not side else 5, 3, c["cap"])
            rect(d, 4, 4, 4, 9, hair); rect(d, 11, 4, 11, 9, hair)
        # face
        ex = (6, 9) if not side else (9,)
        for x in ex:
            d.point((x, 5), fill=OUT)
        if c.get("glasses"):
            gc = c.get("glasses_col", OUT)
            if side: rect(d, 8, 4, 10, 4, gc)
            else: rect(d, 5, 4, 10, 4, gc); d.point((7, 5), fill=gc); d.point((8, 5), fill=gc)
        if c.get("beard"):
            if side: rect(d, 7, 7, 10, 9, c["beard"])
            else: rect(d, 5, 6, 5, 8, c["beard"]); rect(d, 10, 6, 10, 8, c["beard"]); rect(d, 5, 8, 10, 9, c["beard"]); rect(d, 6, 7, 9, 7, c["beard"])
        if c.get("stubble"):
            if side: rect(d, 8, 7, 10, 8, c["stubble"])
            else: rect(d, 5, 7, 5, 8, c["stubble"]); rect(d, 10, 7, 10, 8, c["stubble"]); rect(d, 6, 8, 9, 8, c["stubble"])
        if c.get("goatee") and not side:
            rect(d, 7, 8, 8, 9, c["goatee"])
        if c.get("shades"):
            if side: rect(d, 8, 4, 10, 5, c["shades"])
            else: rect(d, 5, 4, 10, 4, c["shades"]); rect(d, 5, 5, 6, 5, c["shades"]); rect(d, 9, 5, 10, 5, c["shades"])
        if c.get("stache"):
            rect(d, 6 if not side else 8, 7, 9 if not side else 10, 7, c["stache"])
        if c.get("cheeks") and not side:
            d.point((5, 6), fill=c["cheeks"]); d.point((10, 6), fill=c["cheeks"])
        if c.get("nose"):
            d.point((8 if not side else 10, 6), fill=c["nose"])
        mouth_y = 8 if c.get("stache") else 7
        if pose == "talk":
            rect(d, 7, mouth_y, 8, mouth_y, (150, 50, 50))
        elif not side:
            d.point((7, mouth_y), fill=(120, 60, 50)); d.point((8, mouth_y), fill=(120, 60, 50))
    if c.get("chain") and not back and not side:
        rect(d, 6, 10, 9, 10, c["chain"]); d.point((7, 11), fill=c["chain"]); d.point((8, 11), fill=c["chain"])
    if c.get("pencil") and not back:
        rect(d, 11 if not side else 6, 2, 11 if not side else 6, 4, (236, 196, 80)); d.point((11 if not side else 6, 5), fill=(40, 30, 20))
    if c.get("studs") and not back and not side:
        d.point((4, 6), fill=c["studs"]); d.point((11, 6), fill=c["studs"])
    if c.get("earrings") and not back:
        if side: d.point((7, 7), fill=c["earrings"])
        else: d.point((4, 7), fill=c["earrings"]); d.point((11, 7), fill=c["earrings"])
    if c.get("headband"):
        rect(d, 5, 2, 10, 2, c["headband"])
    if c.get("headset"):
        rect(d, 4, 2, 4, 6, (40, 40, 44)); rect(d, 11, 2, 11, 6, (40, 40, 44)); rect(d, 5, 0, 10, 0, (40, 40, 44))
        if not back: rect(d, 5, 7, 6, 7, (40, 40, 44))
    # props (front poses only)
    if pose in ("front", "talk"):
        if c.get("clipboard"):
            rect(d, 12, 12, 14, 16, (150, 100, 60)); rect(d, 12, 13, 14, 15, (240, 240, 230))
        if c.get("whistle"):
            d.point((8, 11), fill=(220, 220, 230))
        if c.get("tie"):
            rect(d, 7, 11, 8, 15, c["tie"])
        if c.get("phone"):
            rect(d, 12, 15, 13, 17, (30, 30, 34))
        if c.get("bell"):
            rect(d, 12, 14, 14, 16, (214, 170, 70)); d.point((13, 13), fill=(120, 80, 30)); d.point((13, 17), fill=(120, 80, 30))
        if c.get("coffee"):
            rect(d, 2, 15, 3, 17, (240, 240, 235))
    if pose == "sit":
        # chair back over the lower body
        rect(d, 3, 14, 12, 23, (58, 60, 72)); rect(d, 3, 14, 12, 14, (44, 46, 56))
    return im

POSES = ["front", "talk", "walk1", "walk2", "back", "sit"]

NAVY, RED, WHITE = (16, 36, 84), (210, 40, 46), (240, 240, 238)

NRL_TEAM = [
    dict(id="gazza", name="GAZZA", full="Gary 'Gazza' Doyle", role="DIRECTOR",
         lines=["Ex-coach, 30 years on the sideline.", "Calm, old school, demands receipts.", "Nothing reaches the boardroom", "without his sign-off."],
         skin=(232, 186, 150), hair=(190, 190, 196), style="bald_grey", stache=(190, 190, 196),
         top=NAVY, trim=RED, pants=(60, 60, 70), shoes=(30, 30, 30), clipboard=True, whistle=True),
    dict(id="bec", name="BEC", full="Rebecca 'Bec' Lee", role="ANALYST . MODELS",
         lines=["The numbers brain. Builds a model", "for everything, trusts none of", "the hype. Bickers with Mick daily."],
         skin=(236, 200, 168), hair=(30, 26, 30), style="ponytail", glasses=True,
         top=WHITE, trim=RED, pants=(50, 60, 90), shoes=(240, 240, 240), coffee=True),
    dict(id="mick", name="MICK", full="Mick Callahan", role="ANALYST . GUT FEEL",
         lines=["Loud, funny, all hot takes.", "Reads form like nobody else.", "Best mates with Junior,", "nemesis of Bec's spreadsheets."],
         skin=(240, 190, 150), hair=(170, 110, 50), style="cap_back", cap=RED,
         top=NAVY, jacket=(30, 50, 110), pants=(30, 40, 80), shoes=(240, 240, 240), phone=True),
    dict(id="priya", name="PRIYA", full="Priya Nair", role="ANALYST . LINES",
         lines=["Line shopper. Always on the", "headset chasing the best price.", "Hates bad value. Gazza trusts", "her numbers most."],
         skin=(170, 110, 80), hair=(26, 20, 22), style="bun", headset=True,
         top=WHITE, jacket=RED, pants=(30, 30, 40), shoes=(30, 30, 30)),
    dict(id="junior", name="JUNIOR", full="Tevita 'Junior' Fifita", role="ANALYST . TEAM NEWS",
         lines=["Former junior rep forward.", "Knows every injury and team list", "first. Team hype man, gentle giant."],
         skin=(150, 96, 66), hair=(20, 18, 18), style="buzz", headband=WHITE, wide=1,
         top=NAVY, hoops=(RED, WHITE), pants=(40, 40, 50), shoes=(240, 240, 240)),
]

BOSS = [
    dict(id="tash", name="TASH", full="Latasha 'Tash' Boudreaux", role="HEAD BOSS",
         lines=["New Orleans to Newtown. Ex point guard", "and coach. Runs every director like a", "locker room: nicknames, bells, trophies.", "Love you, but I'll bench you."],
         skin=(123, 74, 45), hair=(34, 23, 26), hair_hi=(74, 53, 48), style="curls", earrings=(245, 205, 74),
         top=(231, 181, 60), jacket=(30, 30, 38), pants=(22, 22, 28), shoes=(231, 181, 60), bell=True),
    dict(id="cilla", name="CILLA", full="Priscilla 'Cilla' Ng", role="ACCOUNTANT . THE BOOKS",
         lines=["Penang-born CPA, ex finance director", "at a wagering company. Tracks every", "win, loss and unit in every room.", "Nothing is sexier than a ledger that balances."],
         skin=(232, 196, 160), hair=(20, 16, 18), hair_hi=(50, 44, 48), style="short", glasses=True, glasses_col=(201, 162, 74), studs=(231, 181, 60),
         top=(240, 236, 226), jacket=(20, 34, 74), trim=(231, 181, 60), pants=(14, 24, 54), shoes=(20, 20, 22), phone=True),
]

PINK, PINK_HI, WHITE_P = (255, 126, 182), (255, 179, 212), (255, 255, 255)
LOBBY = [
    dict(id="kiko", name="KIKO", full="Kiko 'Bubbles' Hartley", role="BARTENDER . FRONT DESK",
         lines=["Pink clown, Osaka-born, Gold Coast raised.", "Runs your bar and Tash's messages, logged", "on pink sticky notes and always on time.", "Yatta! Bell time, Tash!"],
         skin=(253, 240, 244), skin_body=(242, 205, 180), hair=PINK, hair_hi=PINK_HI, style="space_buns", bow=(255, 79, 154),
         cheeks=(255, 79, 154), nose=(255, 79, 154), ruff=(PINK, WHITE_P), bikini=((255, 95, 162), WHITE_P),
         top=(242, 205, 180), pants=(242, 205, 180), shoes=(255, 95, 162), coffee=False),
]

GOLD, BLACK_S = (201, 164, 76), (24, 24, 28)
NFL_TEAM = [
    dict(id="remy", name="REMY", full="Remy 'Boudin' Thibodeaux", role="DIRECTOR",
         lines=["Cajun trench coach from bayou country.", "26 years of high-school football,", "two state titles. Says a Hail Mary", "before kickoff. The line forgot something, cher."],
         skin=(217, 160, 116), hair=(107, 90, 74), style="cap_fwd", cap=GOLD, brim=(156, 125, 50), stache=(138, 123, 110),
         top=BLACK_S, collar=GOLD, pants=(60, 60, 66), shoes=(20, 20, 22), whistle=True, clipboard=True),
    dict(id="priya-v", name="PRIYA", full="Priya Venkataraman", role="ANALYST . DEPUTY DIRECTOR",
         lines=["The analytics assassin. Stats PhD,", "used to price games for the books.", "Now she beats the line instead.", "Runs the room when Remy's out."],
         skin=(185, 130, 90), hair=(22, 17, 15), hair_hi=(58, 44, 39), style="long", glasses=True, studs=(241, 237, 228),
         top=(241, 237, 228), jacket=(59, 31, 107), pants=(40, 20, 74), shoes=(22, 17, 15), coffee=True),
    dict(id="earl", name="EARL", full="Earl 'Big Smoke' Washington", role="ANALYST . INJURIES",
         lines=["Ex Arena defensive tackle, 20 years", "a college physio. Spots a bad ankle", "in warm-ups. Runs a smokehouse stall", "at Penrith markets on weekends."],
         skin=(94, 58, 34), hair=(185, 179, 170), style="bald", shine=(130, 88, 58), beard=(185, 179, 170), wide=1,
         top=(154, 47, 47), plaid=(94, 27, 27), pants=(50, 50, 60), shoes=(42, 20, 20)),
    dict(id="brett", name="BRETT", full="Brett Calloway", role="ANALYST . CONTRARIAN",
         lines=["Ex hedge fund volatility trader", "and long-suffering Falcons fan.", "Bets against the crowd. Argues", "with everyone, loses to Priya."],
         skin=(232, 187, 152), hair=(138, 106, 68), hair_hi=(176, 141, 94), style="short", shades=(38, 38, 44),
         top=(167, 25, 48), qzip=(110, 16, 32), pants=(70, 66, 58), shoes=(90, 60, 40), phone=True),
    dict(id="theo", name="THEO", full="Theo Okonkwo", role="ANALYST . PLAYER PROPS",
         lines=["Peckham's prop-bet prodigy.", "Fell for the NFL at Wembley aged 14.", "LSE economics, tracked record", "on player props. Calls his mum after wins."],
         skin=(106, 65, 40), hair=(20, 16, 16), fade_lo=(60, 44, 36), style="fade", goatee=(20, 16, 16), chain=(240, 200, 80),
         top=(13, 111, 120), hood=(8, 73, 79), pants=(30, 30, 36), shoes=(240, 240, 240)),
]

NBA_TEAM = [
    dict(id="zara", name="ZARA", full="Zara Haddad", role="DIRECTOR",
         lines=["Ex-bookie NBA trader from Bankstown.", "Nine years setting the lines, now", "she beats them. Actuarial brain,", "best iftar spread in the building."],
         skin=(214, 162, 124), hair=(35, 97, 146), hair_hi=(59, 123, 176), style="hijab", cheeks=(217, 139, 120),
         top=(120, 190, 32), jacket=(29, 29, 36), pants=(18, 18, 24), shoes=(18, 18, 24), clipboard=True),
    dict(id="gunnar", name="GUNNAR", full="Gunnar Lindqvist", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Minnesota advance scout, 22 years", "writing reports for coaches.", "Quiet Lutheran, hotdish on Sundays.", "Knows every Wolves set by heart."],
         skin=(240, 196, 162), hair=(201, 154, 90), hair_hi=(226, 187, 122), style="short", beard=(181, 134, 74), glasses=True,
         top=(12, 35, 64), qzip=(8, 24, 48), pants=(80, 76, 66), shoes=(60, 40, 30), coffee=True),
    dict(id="matej", name="MATEJ", full="Matej Kos", role="ANALYST . LINEUP DATA",
         lines=["Slovenian lineup-data nerd.", "Ex EuroLeague club analyst who", "watched a teenage Luka up close.", "Catholic about basketball."],
         skin=(233, 195, 164), hair=(74, 52, 38), hair_hi=(106, 80, 64), style="slick", stubble=(150, 118, 96),
         top=(85, 37, 131), hood=(58, 25, 96), trim=(253, 185, 39), pants=(30, 30, 36), shoes=(253, 185, 39)),
    dict(id="aaliyah", name="AALIYAH", full="Aaliyah Brooks", role="ANALYST . PLAYER PROPS",
         lines=["UConn, then six pro seasons", "overseas until her knee quit.", "Sports-science masters, now", "hunts player props. Writes the comp rules."],
         skin=(110, 66, 41), hair=(30, 20, 18), hair_hi=(58, 42, 34), style="locs", earrings=(255, 199, 44),
         top=(29, 66, 138), hood=(18, 44, 94), pants=(24, 24, 30), shoes=(240, 240, 240)),
    dict(id="danny", name="DANNY", full="Danny Reyes", role="ANALYST . MINUTES AND USAGE",
         lines=["Bronx daily-fantasy grinder.", "Self-taught coder, paid for college", "with DFS wins. Projects minutes", "faster than anyone. Knicks forever."],
         skin=(196, 138, 94), hair=(26, 20, 18), fade_lo=(70, 52, 40), style="fade", goatee=(26, 20, 18), chain=(240, 200, 80),
         top=(245, 132, 38), hood=(192, 101, 26), pants=(0, 107, 182), shoes=(240, 240, 240), phone=True),
]

TENNIS_TEAM = [
    dict(id="kwame", name="KWAME", full="Kwame Asante", role="DIRECTOR",
         lines=["Point-by-point modeller. Kumasi,", "then Croydon, now Balmain. Imperial", "College stats PhD. Sings in a church", "choir and argues cricket with the vicar."],
         skin=(90, 54, 34), hair=(20, 16, 16), style="buzz", goatee=(20, 16, 16), glasses=True, glasses_col=(201, 162, 74),
         top=(255, 255, 255), jacket=(233, 230, 223), tie=(46, 94, 58), pants=(201, 196, 184), shoes=(80, 50, 30), clipboard=True),
    dict(id="lucia", name="LUCIA", full="Lucia Ferrer", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Mallorcan clay-court coach.", "Top-200 WTA before her shoulder", "went at 25, then 12 years coaching.", "Virgin of Lluc medal on her bag."],
         skin=(224, 176, 138), hair=(58, 36, 24), hair_hi=(94, 60, 40), style="long", studs=(255, 255, 255), cheeks=(214, 150, 130),
         top=(200, 80, 42), collar=(255, 255, 255), pants=(240, 236, 226), shoes=(255, 255, 255), coffee=True),
    dict(id="yuki", name="YUKI", full="Yuki Tanabe", role="ANALYST . CHALLENGER TOUR",
         lines=["Ex-Challenger grinder from Fukuoka,", "peaked at No. 312 in the world.", "Knows every small-town draw.", "Never without his omamori charm."],
         skin=(236, 201, 164), hair=(26, 20, 22), hair_hi=(56, 48, 58), style="short",
         top=(188, 0, 45), hood=(138, 0, 32), pants=(30, 30, 36), shoes=(255, 255, 255), phone=True),
    dict(id="jasper", name="JASPER", full="Jasper Nguyen", role="ANALYST . WEATHER",
         lines=["Ex Bureau of Meteorology forecaster", "from Cabramatta. Bets the wind,", "heat, humidity and roofs.", "Lunar New Year at Bonnyrigg temple."],
         skin=(230, 192, 156), hair=(20, 16, 16), fade_lo=(58, 48, 48), style="fade",
         top=(0, 132, 61), hood=(0, 90, 42), trim=(255, 205, 0), pants=(30, 30, 36), shoes=(255, 205, 0)),
    dict(id="rosa", name="ROSA", full="Rosa Villanueva", role="ANALYST . DRAWS AND SCHEDULES",
         lines=["Ex tournament director from", "Guadalajara, 14 years running order", "of play. Knows who's tired and who's", "scheduled to lose. Born boss."],
         skin=(208, 152, 112), hair=(26, 18, 16), hair_hi=(58, 42, 34), style="long", earrings=(231, 181, 60),
         top=(255, 255, 255), jacket=(0, 104, 71), tie=(206, 17, 38), pants=(0, 74, 50), shoes=(20, 20, 22)),
]

NRL_HIRED = [
    dict(id="paddy", name="PADDY", full="Paddy Molloy", role="DIRECTOR",
         lines=["Ex first-grade hooker from Belmore", "who reads the ruck like a book.", "Bulldogs to the bone.", "Calm voice, hard marker."],
         skin=(232, 184, 150), hair=(122, 106, 90), style="buzz", stubble=(154, 138, 122),
         top=(10, 79, 160), collar=(255, 255, 255), pants=(40, 44, 56), shoes=(20, 20, 22), whistle=True, clipboard=True),
    dict(id="wei", name="WEI", full="Liang Wei", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Box Hill data scientist who", "prices tries for a living.", "Storm fan, spreadsheet purist.", "Runs the room when Paddy's out."],
         skin=(236, 200, 164), hair=(18, 16, 20), hair_hi=(48, 42, 48), style="short", glasses=True,
         top=(90, 45, 130), hood=(62, 30, 92), trim=(242, 193, 78), pants=(30, 30, 36), shoes=(240, 240, 240), coffee=True),
    dict(id="jarrah", name="JARRAH", full="Jarrah Simpson", role="ANALYST . JUNIORS AND PATHWAYS",
         lines=["Wiradjuri development officer", "who knows every kid coming", "through. Souths through and through.", "Spots a debut before the club does."],
         skin=(122, 74, 48), hair=(26, 20, 18), hair_hi=(58, 42, 36), style="shortcurly", beard=(26, 20, 18),
         top=(10, 107, 58), hood=(6, 74, 40), trim=(226, 39, 45), pants=(30, 30, 36), shoes=(240, 240, 240)),
    dict(id="raine", name="RAINE", full="Raine Fitzgerald", role="ANALYST . MENTOR",
         lines=["Retired principal, 40 years of", "form guides in exercise books.", "Sharks fan, the room's mentor.", "Retires 9 Oct 2027. Big party planned."],
         skin=(242, 208, 186), hair=(207, 200, 189), hair_hi=(255, 255, 255), style="short", glasses=True, studs=(255, 255, 255), cheeks=(230, 170, 160),
         top=(255, 255, 255), jacket=(0, 169, 224), pants=(60, 64, 80), shoes=(90, 60, 40)),
    dict(id="mo", name="MO", full="Mohammed 'Mo' Hamdan", role="ANALYST . REFEREES AND RULES",
         lines=["Referee-stats lawyer from Concord.", "Knows every whistle and every", "bunker call. Friday prayers at", "Lakemba. Tigers orange tie."],
         skin=(214, 162, 124), hair=(26, 20, 18), hair_hi=(58, 44, 38), style="short", beard=(26, 20, 18),
         top=(255, 255, 255), jacket=(20, 20, 24), tie=(244, 121, 32), pants=(20, 20, 24), shoes=(20, 20, 22)),
]
MLB_TEAM = [
    dict(id="rafi", name="RAFI", full="Rafi Mejia", role="DIRECTOR",
         lines=["Dominican scout from San Pedro de", "Macoris who signed big leaguers.", "Red Sox cap, never off.", "Knows a swing in three pitches."],
         skin=(154, 100, 64), hair=(20, 16, 16), style="cap_fwd", cap=(12, 35, 64), brim=(189, 48, 57), goatee=(20, 16, 16), chain=(240, 200, 80),
         top=(12, 35, 64), collar=(189, 48, 57), pants=(200, 196, 184), shoes=(20, 20, 22), clipboard=True),
    dict(id="naomi", name="NAOMI", full="Dr Naomi Feldman", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Ex front-office analyst from", "Park Slope. Projections, platoons", "and pitch models. Mets suffering", "is a personality trait."],
         skin=(240, 204, 176), hair=(74, 42, 26), hair_hi=(106, 64, 48), style="curls", glasses=True, studs=(255, 255, 255),
         top=(255, 89, 16), jacket=(0, 45, 114), pants=(0, 30, 78), shoes=(20, 20, 22), coffee=True),
    dict(id="dale", name="DALE", full="Dale Rourke", role="ANALYST . PARKS AND WEATHER",
         lines=["Ex groundskeeper from Kansas City", "who knows every ballpark's dirt,", "grass and wind. Royals cap.", "Says little, means all of it."],
         skin=(232, 184, 150), hair=(122, 106, 90), style="cap_fwd", cap=(0, 70, 135), brim=(0, 48, 96), beard=(154, 138, 122), wide=1,
         top=(58, 90, 58), plaid=(30, 58, 30), pants=(60, 56, 48), shoes=(80, 50, 30)),
    dict(id="cody", name="CODY", full="Cody 'Bananas' Brinkley", role="ANALYST . SHOWMAN AND PROPS",
         lines=["Banana Ball showman from Savannah.", "Yellow from cap to sneakers.", "Loud, fun, sneaky good at props.", "Dances when a pick lands."],
         skin=(240, 200, 168), hair=(138, 106, 68), style="cap_fwd", cap=(246, 213, 30), brim=(200, 168, 16), stubble=(170, 136, 100), chain=(240, 200, 80),
         top=(246, 213, 30), hood=(200, 168, 16), pants=(42, 42, 42), shoes=(246, 213, 30), phone=True),
    dict(id="gus", name="GUS", full="Gus Pappas", role="MENTOR . VISITS MON WED FRI",
         lines=["Cody's part-time mentor, 63.", "Drops in Monday, Wednesday and", "Friday evenings. Cubs cardigan,", "a story for every pitch count."],
         skin=(236, 196, 164), hair=(190, 190, 196), style="bald_grey", stache=(190, 190, 196), glasses=True,
         top=(255, 255, 255), jacket=(14, 51, 134), pants=(80, 76, 66), shoes=(60, 40, 30), coffee=True),
    dict(id="jake", name="JAKE", full="Jake 'Steam' Kowalski", role="ANALYST . LINES AND STEAM",
         lines=["Ex Vegas line maker from the", "South Side. Went broke, came back.", "GA meetings every Tuesday.", "Smells steam before it moves."],
         skin=(237, 195, 160), hair=(59, 42, 32), hair_hi=(94, 70, 54), style="slick", stubble=(154, 122, 100),
         top=(255, 255, 255), jacket=(29, 42, 74), tie=(224, 102, 42), pants=(18, 27, 51), shoes=(20, 20, 22)),
]
NHL_TEAM = [
    dict(id="matty", name="MATTY", full="Matias 'Matty' Ortega", role="DIRECTOR",
         lines=["22-year-old analytics prodigy", "from Phoenix. Youngest director", "in the building. Mammoth blue,", "expected goals in his sleep."],
         skin=(200, 148, 106), hair=(20, 16, 16), fade_lo=(46, 36, 32), style="fade",
         top=(17, 17, 17), hood=(0, 0, 0), trim=(108, 172, 228), pants=(30, 30, 36), shoes=(108, 172, 228), clipboard=True),
    dict(id="marc-andre", name="MARC-ANDRE", full="Marc-Andre Gagnon", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Quebecois video coach from", "Trois-Rivieres who reads systems.", "Habs red quarter-zip.", "Runs the room when Matty's out."],
         skin=(240, 200, 168), hair=(74, 58, 46), hair_hi=(106, 84, 68), style="short", stubble=(106, 90, 78),
         top=(175, 30, 45), qzip=(25, 33, 104), pants=(50, 50, 60), shoes=(60, 40, 30), coffee=True),
    dict(id="darnell", name="DARNELL", full="Darnell Jefferson", role="ANALYST . GOALTENDING",
         lines=["Ex-goalie from Scarborough", "who owns the goaltending edge.", "Knows who starts before the", "beat writers do. Leafs, sadly."],
         skin=(94, 58, 34), hair=(20, 16, 16), fade_lo=(46, 36, 32), style="fade", goatee=(20, 16, 16),
         top=(0, 32, 91), hood=(0, 22, 64), pants=(30, 30, 36), shoes=(240, 240, 240)),
    dict(id="kayla", name="KAYLA", full="Kayla Morningstar", role="ANALYST . SHOTS AND PROPS",
         lines=["Cree ex-PWHL defender from", "Prince Albert. Prices shots on", "goal like nobody else.", "Oilers through and through."],
         skin=(184, 128, 88), hair=(20, 16, 18), hair_hi=(48, 42, 42), style="long", studs=(255, 255, 255),
         top=(4, 30, 66), hood=(2, 20, 48), trim=(255, 76, 0), pants=(30, 30, 36), shoes=(255, 76, 0)),
    dict(id="sanna", name="SANNA", full="Dr Sanna Virtanen", role="ANALYST . EXPECTED GOALS",
         lines=["Finnish expected-goals modeller", "from Tampere. Quiet, precise,", "never wrong about a shot map.", "Birthday on 6 December."],
         skin=(244, 216, 196), hair=(232, 220, 168), hair_hi=(246, 238, 200), style="long", glasses=True, glasses_col=(201, 162, 74),
         top=(200, 16, 46), jacket=(4, 30, 66), pants=(2, 20, 48), shoes=(20, 20, 22), coffee=True),
]
RACING_TEAM = [
    dict(id="wazza", name="WAZZA", full="Warwick 'Wazza' Hayes", role="DIRECTOR",
         lines=["Scone strapper turned ratings man.", "Forty years around stables and", "the dogs. Pencil behind the ear,", "form guide in the back pocket."],
         skin=(232, 184, 150), hair=(138, 138, 138), style="cap_fwd", cap=(26, 58, 106), brim=(14, 40, 72), stache=(154, 138, 122), pencil=True,
         top=(232, 224, 200), collar=(200, 192, 168), pants=(110, 96, 70), shoes=(80, 50, 30), clipboard=True),
    dict(id="ahmed", name="AHMED", full="Ahmed Yousef", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Ex wagering trader who prices", "every runner before the market", "does. Charcoal suit, red tie.", "Runs the room when Wazza's out."],
         skin=(200, 148, 106), hair=(20, 16, 16), hair_hi=(46, 36, 32), style="short", stubble=(70, 52, 44), glasses=True,
         top=(255, 255, 255), jacket=(42, 42, 58), tie=(200, 16, 46), pants=(26, 26, 40), shoes=(20, 20, 22), coffee=True),
    dict(id="anjali", name="ANJALI", full="Dr Anjali Rao", role="ANALYST . FITNESS AND VET",
         lines=["Equine vet from Hyderabad who", "reads fitness from a parade lap.", "Spots a sore horse before", "the stewards do."],
         skin=(176, 122, 82), hair=(20, 16, 16), hair_hi=(48, 42, 42), style="long", studs=(255, 255, 255),
         top=(42, 106, 74), qzip=(26, 74, 50), pants=(60, 56, 48), shoes=(80, 50, 30)),
    dict(id="lenny", name="LENNY", full="Lenny Mifsud", role="ANALYST . GREYHOUNDS",
         lines=["Greyhound man from a Maltese", "racing family. Knows every box,", "every bend, every trainer.", "Loud, warm, never wrong on Wenty."],
         skin=(226, 176, 138), hair=(58, 44, 38), hair_hi=(90, 74, 68), style="short", stubble=(90, 70, 60), chain=(255, 210, 0),
         top=(10, 79, 160), collar=(255, 210, 0), pants=(40, 40, 50), shoes=(240, 240, 240), phone=True),
    dict(id="aiko", name="AIKO", full="Aiko Fujimoto", role="ANALYST . SPEED MAPS",
         lines=["Ex-jockey from Kyoto who reads", "speed maps and pace.", "Knows who leads, who sits,", "and who's going to get trapped."],
         skin=(242, 214, 192), hair=(20, 16, 18), hair_hi=(48, 42, 46), style="short", studs=(255, 255, 255),
         top=(176, 18, 58), hood=(128, 10, 40), pants=(30, 30, 36), shoes=(240, 240, 240)),
]
UFC_TEAM = [
    dict(id="ray", name="RAY", full="Ray Delgado", role="DIRECTOR",
         lines=["New Mexico fight coach who", "reads styles like scripture.", "Whistle on, arguments off.", "Has opinions about every judge."],
         skin=(200, 148, 106), hair=(58, 48, 48), style="buzz", goatee=(58, 48, 48),
         top=(26, 26, 26), qzip=(200, 16, 46), pants=(30, 30, 36), shoes=(20, 20, 22), whistle=True, clipboard=True),
    dict(id="tank", name="TANK", full="Dennis 'Tank' Moloney", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Ex-bouncer and boxing trainer", "from Geelong. Built like a door,", "laughs like a foghorn.", "Runs the room when Ray's out."],
         skin=(240, 196, 162), hair=(122, 90, 58), style="bald", shine=(255, 220, 190), beard=(122, 90, 58), wide=1, chain=(220, 220, 230),
         top=(10, 42, 106), plaid=(6, 28, 72), pants=(50, 50, 60), shoes=(30, 24, 20), coffee=True),
    dict(id="tav", name="TAV", full="Tav Leaupepe", role="ANALYST . FIGHT CAMPS",
         lines=["Samoan ex-pro heavyweight from", "Logan who knows every camp,", "every coach and every injury", "nobody's admitting to."],
         skin=(154, 100, 64), hair=(20, 16, 16), style="buzz", beard=(20, 16, 16), wide=1, chain=(242, 193, 78),
         top=(74, 42, 106), hood=(50, 28, 74), pants=(30, 30, 36), shoes=(242, 193, 78)),
    dict(id="carla", name="CARLA", full="Carla Ferreira", role="ANALYST . GRAPPLING",
         lines=["BJJ black belt who prices", "submissions. Knows exactly", "how long anyone survives on", "their back. Fun until you tap."],
         skin=(200, 148, 106), hair=(42, 26, 20), hair_hi=(74, 48, 36), style="long", earrings=(231, 181, 60),
         top=(138, 21, 56), collar=(96, 16, 40), pants=(30, 30, 36), shoes=(240, 240, 240), phone=True),
    dict(id="hannah", name="HANNAH", full="Dr Hannah Okafor", role="ANALYST . WEIGHT CUTS",
         lines=["Fight dietitian who reads weight", "cuts from the scales. Knows who", "drained too hard to last.", "Tash's pick for this room."],
         skin=(90, 54, 34), hair=(20, 16, 16), hair_hi=(46, 36, 32), style="curls", glasses=True, studs=(255, 255, 255),
         top=(240, 236, 226), jacket=(0, 135, 81), pants=(0, 96, 58), shoes=(20, 20, 22)),
]
SOCCER_TEAM = [
    dict(id="luis", name="LUIS", full="Luis Etxeberria", role="DIRECTOR",
         lines=["Basque scout from Bilbao who", "reads tactics like a chess game.", "Grey beard, red scarf, dry wit.", "Thinks in formations."],
         skin=(236, 196, 162), hair=(90, 90, 90), hair_hi=(122, 122, 122), style="short", beard=(106, 106, 106),
         top=(26, 26, 42), collar=(238, 37, 35), pants=(14, 14, 26), shoes=(30, 24, 20), clipboard=True),
    dict(id="jiwoo", name="JI-WOO", full="Dr Park Ji-woo", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Bundesliga data scientist from", "Suwon. Pressing maps, xG and", "a cardigan for every season.", "Runs the room when Luis is out."],
         skin=(242, 214, 188), hair=(20, 16, 18), hair_hi=(48, 42, 46), style="long", glasses=True, glasses_col=(201, 162, 74), studs=(255, 255, 255),
         top=(240, 236, 226), jacket=(19, 34, 87), pants=(10, 22, 58), shoes=(20, 20, 22), coffee=True),
    dict(id="kenny", name="KENNY", full="Kenny Wong", role="ANALYST . ASIAN HANDICAPS",
         lines=["Hong Kong Asian handicap trader", "from Kowloon. Quarter-goal lines", "are his native language.", "Sharp suit, sharper prices."],
         skin=(236, 200, 164), hair=(18, 16, 20), hair_hi=(48, 42, 48), style="slick", glasses=True,
         top=(255, 255, 255), jacket=(42, 42, 42), tie=(218, 41, 28), pants=(26, 26, 26), shoes=(20, 20, 22)),
    dict(id="callum", name="CALLUM", full="Callum Reid", role="ANALYST . SET PIECES",
         lines=["Glasgow set-piece analyst", "from Govan. Corners, free kicks", "and long throws. Celtic green,", "loudest laugh in the room."],
         skin=(246, 220, 200), hair=(200, 98, 42), hair_hi=(232, 130, 74), style="short", stubble=(200, 98, 42),
         top=(1, 135, 73), hood=(0, 96, 47), pants=(30, 30, 36), shoes=(240, 240, 240), phone=True),
    dict(id="samira", name="SAMIRA", full="Samira Benali", role="ANALYST . REFEREES",
         lines=["The Gooner who reads referees.", "From Saint-Denis, knows every", "official's card rate by heart.", "The one Arsenal fan in the room."],
         skin=(216, 168, 128), hair=(42, 26, 20), hair_hi=(74, 48, 36), style="curls", earrings=(231, 181, 60),
         top=(239, 1, 7), qzip=(176, 0, 4), pants=(30, 30, 36), shoes=(255, 255, 255)),
]
CRICKET_TEAM = [
    dict(id="marlon", name="MARLON", full="Marlon Clarke", role="DIRECTOR",
         lines=["Bajan ex-curator from Bridgetown", "who reads the pitch before the", "toss. Big laugh, bigger beard.", "Tea is at the interval, no exceptions."],
         skin=(90, 54, 32), hair=(20, 16, 16), style="bald", shine=(126, 84, 56), beard=(42, 36, 32), wide=1,
         top=(122, 30, 58), plaid=(86, 20, 40), pants=(50, 44, 40), shoes=(30, 24, 20), clipboard=True),
    dict(id="rahul", name="RAHUL", full="Rahul Menon", role="ANALYST . DEPUTY DIRECTOR",
         lines=["Ex Ranji player from Kochi who", "ran an IPL analysis team.", "Royals pink, always.", "Runs the room when Marlon's out."],
         skin=(168, 114, 74), hair=(20, 16, 16), hair_hi=(58, 48, 48), style="short", stache=(20, 16, 16), glasses=True,
         top=(234, 26, 133), collar=(176, 18, 106), pants=(40, 40, 50), shoes=(60, 40, 30), coffee=True),
    dict(id="fatima", name="FATIMA", full="Dr Fatima Qureshi", role="ANALYST . BALL-BY-BALL MODEL",
         lines=["Statistician from Lahore with a", "ball-by-ball model for every", "format. Quiet, exact and", "very hard to argue with."],
         skin=(216, 168, 128), hair=(10, 90, 42), hair_hi=(14, 122, 58), style="hijab", glasses=True, glasses_col=(201, 162, 74),
         top=(240, 236, 226), jacket=(26, 26, 42), pants=(14, 14, 26), shoes=(14, 14, 26)),
    dict(id="immy", name="IMMY", full="Immy Blackwood", role="ANALYST . FIRST HIRE",
         lines=["Hackney cricket analyst who", "switched to baseball and came back.", "Phillies hoodie, cricket brain.", "The pavilion's first hire."],
         skin=(242, 208, 184), hair=(168, 48, 42), hair_hi=(200, 74, 58), style="short", studs=(255, 255, 255),
         top=(232, 24, 40), hood=(176, 16, 32), pants=(30, 30, 36), shoes=(240, 240, 240)),
    dict(id="thandi", name="THANDI", full="Thandi Nkosi", role="ANALYST . PLAYER MARKETS",
         lines=["Soweto analyst who owns player", "markets: runs, wickets, sixes.", "Sang in a Zion church choir.", "Proteas green and gold."],
         skin=(90, 54, 34), hair=(20, 16, 16), hair_hi=(46, 36, 32), style="locs", earrings=(255, 182, 18),
         top=(0, 122, 77), hood=(0, 90, 56), trim=(255, 182, 18), pants=(30, 30, 36), shoes=(255, 182, 18)),
]

def strip(c):
    s = Image.new("RGBA", (FW * len(POSES), FH), (0, 0, 0, 0))
    for i, p in enumerate(POSES):
        s.paste(draw(c, p), (i * FW, 0))
    return s

def sheet(team, title, sub, accent, path):
    SC = 5
    rowh = FH * SC + 44
    Wd, Hd = 1344, 110 + rowh * len(team) + 20
    im = Image.new("RGB", (Wd, Hd), (11, 26, 21))
    d = ImageDraw.Draw(im)
    put = lambda x, y, col: d.point((x, y), fill=col)
    for y in range(0, Hd, 8):
        d.line((0, y, Wd, y), fill=(13, 30, 24))
    draw_text(put, 40, 30, title, accent, 4)
    draw_text(put, 42, 72, sub, (143, 167, 156), 2)
    labels = ["IDLE", "TALK", "WALK", "WALK", "BACK", "AT DESK"]
    for r, c in enumerate(team):
        y0 = 110 + r * rowh
        d.rectangle((30, y0, Wd - 30, y0 + rowh - 12), fill=(16, 38, 31), outline=(52, 92, 72))
        # sprites
        for i, p in enumerate(POSES):
            fr = draw(c, p).resize((FW * SC, FH * SC), Image.NEAREST)
            x = 44 + i * (FW * SC + 14)
            d.rectangle((x - 4, y0 + 8, x + FW * SC + 3, y0 + 8 + FH * SC + 2), fill=(22, 50, 40))
            im.paste(fr, (x, y0 + 10), fr)
            draw_text(put, x + (FW * SC - text_w(labels[i])) // 2, y0 + FH * SC + 16, labels[i], (110, 140, 125), 1)
        tx = 44 + 6 * (FW * SC + 14) + 20
        draw_text(put, tx, y0 + 14, c["name"], accent if r == 0 else (239, 233, 220), 4)
        draw_text(put, tx + text_w(c["name"], 4) + 16, y0 + 22, c["role"], (201, 162, 90), 2)
        for k, line in enumerate(c["lines"]):
            draw_text(put, tx, y0 + 54 + k * 18, line, (207, 217, 211), 2)
    im.save(path)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(os.path.join(out, "sprites", "nrl"), exist_ok=True)
    for c in NRL_TEAM:
        strip(c).save(os.path.join(out, "sprites", "nrl", c["id"] + ".png"))
    os.makedirs(os.path.join(out, "sprites", "boss"), exist_ok=True)
    for c in BOSS:
        strip(c).save(os.path.join(out, "sprites", "boss", c["id"] + ".png"))
    os.makedirs(os.path.join(out, "sprites", "lobby"), exist_ok=True)
    for c in LOBBY:
        strip(c).save(os.path.join(out, "sprites", "lobby", c["id"] + ".png"))
    sheet(LOBBY, "THE BAR", "YOUR OFFICE . BARTENDER AND RECEPTIONIST", (255, 126, 182),
          os.path.join(out, "team-bar.png"))
    os.makedirs(os.path.join(out, "sprites", "nfl"), exist_ok=True)
    for c in NFL_TEAM:
        strip(c).save(os.path.join(out, "sprites", "nfl", c["id"] + ".png"))
    sheet(NFL_TEAM, "NFL ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . SAINTS HOUSE", (201, 164, 76),
          os.path.join(out, "team-nfl.png"))
    os.makedirs(os.path.join(out, "sprites", "nba"), exist_ok=True)
    for c in NBA_TEAM:
        strip(c).save(os.path.join(out, "sprites", "nba", c["id"] + ".png"))
    sheet(NBA_TEAM, "NBA ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . WOLVES HOUSE", (120, 190, 32),
          os.path.join(out, "team-nba.png"))
    os.makedirs(os.path.join(out, "sprites", "tennis"), exist_ok=True)
    for c in TENNIS_TEAM:
        strip(c).save(os.path.join(out, "sprites", "tennis", c["id"] + ".png"))
    sheet(TENNIS_TEAM, "TENNIS ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . OLD MONEY HOUSE", (155, 209, 122),
          os.path.join(out, "team-tennis.png"))
    for folder, team, title, sub, acc, fn in [
        ("nrl", NRL_HIRED, "NRL ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . ROOSTERS HOUSE", (232, 60, 66), "team-nrl.png"),
        ("mlb", MLB_TEAM, "MLB ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . BANANA BALL WELCOME", (94, 200, 255), "team-mlb.png"),
        ("nhl", NHL_TEAM, "NHL ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . KNIGHTS HOUSE", (185, 151, 91), "team-nhl.png"),
        ("racing", RACING_TEAM, "RACING ROOM . TASH'S ROOM", "1 DIRECTOR + 4 ANALYSTS . PICKED BY THE HEAD BOSS", (231, 198, 107), "team-racing.png"),
        ("ufc", UFC_TEAM, "UFC ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . ARGUING ABOUT THE JUDGES", (255, 107, 26), "team-ufc.png"),
        ("soccer", SOCCER_TEAM, "SOCCER ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . ALL LEAGUES WELCOME", (239, 1, 7), "team-soccer.png"),
        ("cricket", CRICKET_TEAM, "CRICKET ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . THE PAVILION", (232, 222, 196), "team-cricket.png")]:
        os.makedirs(os.path.join(out, "sprites", folder), exist_ok=True)
        for c in team:
            strip(c).save(os.path.join(out, "sprites", folder, c["id"] + ".png"))
        sheet(team, title, sub, acc, os.path.join(out, fn))
    sheet(BOSS, "HEAD OFFICE", "THE HEAD BOSS AND THE BOOKS . REPORT TO THE OWNER", (231, 181, 60),
          os.path.join(out, "team-boss.png"))
    if False: sheet(NRL_TEAM, "NRL ROOM . THE TEAM", "1 DIRECTOR + 4 ANALYSTS . ROOSTERS HOUSE", (232, 60, 66),
          os.path.join(out, "team-nrl.png"))
    print("ok")
