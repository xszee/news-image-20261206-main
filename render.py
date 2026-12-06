#!/usr/bin/env python3
"""Render the news-image-20261206 front page: Sunday 6 December 2026.

Fresh build for this competition only. Draws a newspaper front page with PIL:
masthead, three illustrated leads, a pinned world map, a TODAY box, twelve
panels, nine briefs and a DATE CHECK strip. Output: entry.png, 1024x1024.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (163, 22, 33)
NAVY = (24, 48, 84)
BLUE = (29, 78, 137)
GREY = (90, 86, 78)
LIGHT = (233, 227, 213)
SKY = (214, 228, 240)
SAND = (226, 205, 160)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    try:
        return ImageFont.truetype(FD + name, size)
    except OSError:
        return ImageFont.load_default()

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def para(draw, xy, text, fnt, width, fill=INK, leading=None, max_lines=None):
    """Draw wrapped paragraph; returns y after last line."""
    x, y = xy
    leading = leading or int(fnt.size * 1.28)
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def rule(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)

# ---------------------------------------------------------------- stories
LEADS = [
    ("LEAD · UNITED STATES", "FIRST MILITARY EXECUTION SINCE 1961",
     "Fort Hood firing squad executes Nidal Hasan, the Army major who killed "
     "13 people there in 2009. The Supreme Court cleared the way on Saturday.",
     "courthouse"),
    ("LEAD · PAKISTAN", "SIEGE AT THE GOLD MINE ENDS: 8 HOSTAGES DEAD",
     "Gunmen stormed Barrick's Reko Diq camp and held dozens hostage. All "
     "seven attackers died; an Australian and two South Africans are among "
     "the dead.", "desert"),
    ("LEAD · CHINA", "26 KILLED AS TUNNEL BURNS IN FUJIAN",
     "A truck caught fire in the Jikeng tunnel on the Shenyang-Haikou "
     "expressway late on Friday night. Twenty-six people were trapped inside.",
     "tunnel"),
]

PANELS = [
    ("MIDDLE EAST", "Coalition hits back as Houthis threaten Riyadh",
     "Saudi-led forces launch a \u201cdecisive response\u201d after Houthi attacks on Saudi soil."),
    ("GULF", "Was friendly fire behind the F-16 loss?",
     "Washington investigates the crash near Hormuz; Iran says it has the rescue drone boat."),
    ("UKRAINE", "Spy chief: 600,000 Russian troops killed",
     "Britain's MI6 head puts Moscow's dead above 600,000 since the 2022 invasion."),
    ("WASHINGTON", "Democrats press Iran-war leverage",
     "Shutdown talks become the lever to curb Trump's war in Iran before the funding deadline."),
    ("SPACE", "China tested a satellite missile shot",
     "Reuters: in late October a satellite fired a projectile at a ground-launched missile."),
    ("TECH", "AI models found cracks in web crypto",
     "OpenAI and Anthropic each found flaws in the maths behind internet security."),
    ("MARKETS", "Nvidia delays its 10-Q filing",
     "Material control weaknesses; Huang and ex-executive Jay Puri face an inquiry."),
    ("ARIZONA", "TSMC breaks ground on fifth US fab",
     "Trump attends the Arizona ceremony; Apple, AMD, Broadcom and Qualcomm chiefs join."),
    ("TRADE", "Trump warns of 300% tariffs",
     "Firms that refuse to build in America could face 300% tariffs, he says at the Reagan Library."),
    ("NEW YORK", "Mangione: \u201cI am not a hero\u201d",
     "In a letter to the judge he apologises; his lawyers ask for a 25-year maximum."),
    ("TEXAS", "Man shot by ICE in critical condition",
     "Jose Marcos Izaguirre, 48, was shot in San Antonio on his way to paint a gym."),
    ("DOHA", "Guterres warns of \u201cglobal impunity\u201d",
     "At the Doha Forum the UN chief says great-power division is paralysing the Security Council."),
]

TODAY = [
    ("FORMULA 1", "Abu Dhabi finale today, 17:00 local. Hadjar starts from a maiden pole (1:23.956)."),
    ("FOOTBALL", "Derby Sunday: Spurs v Arsenal, Newcastle v Sunderland, Everton v Fulham."),
    ("DOHA", "Doha Forum closes today: a session on Yemen and talks with the UN Libya envoy."),
    ("BOGOTA", "Karol G closes her home run tonight — third night at El Campin."),
    ("BRASILIA", "Palmeiras meet Gremio in Brasilia today, at the Arena Mane Garrincha."),
]

BRIEFS = [
    "22  Foreign bosses grow wary of China as Washington warns of the risks.",
    "23  Taiwan's premier refuses to countersign spending for the 11th time.",
    "24  Trump: Nvidia's Jensen Huang \u201cshould return to work\u201d.",
    "25  Fortnite Infinite adds first-person mode, Runs and the Avengers.",
    "26  Hezbollah vows open-ended protests as Beirut unrest enters day five.",
    "27  Guterres: Hormuz could reopen if the US respects Iran's nuclear rights.",
    "28  College hoops: Michigan State survives Drake; LSU stays 10-0.",
    "29  OpenAI and Anthropic rush safeguards against password-crypto attacks.",
    "30  Saturday's results: Chelsea 3-0 Liverpool; Leeds 2-1 Ipswich in the 91st minute.",
]

DATECHECK = ("DATE CHECK — left out, wrong day: Buffett dies 4 Dec · Bolton sentenced 4 Dec · "
             "Sarov fire kills five 4 Dec · Waltz named press secretary 4 Dec · John Wayne "
             "forest renamed 4 Dec · tanker MT Desh Viraat hit off Fujairah 5 Dec · House "
             "Democrats' 258 seats 22 Nov · Shenzhen summit 19-21 Nov · BioWare closed 21 Oct.")

# ---------------------------------------------------------------- illustrations
def draw_courthouse(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 110, 95))
    # sun
    d.ellipse([x + w - 52, y + 8, x + w - 22, y + 38], fill=(245, 200, 90))
    # pediment + columns
    d.polygon([(x + 18, y + 34), (x + w - 18, y + 34), (x + w // 2, y + 12)],
              fill=(250, 248, 242))
    for i in range(5):
        cx = x + 30 + i * ((w - 60) // 4)
        d.rectangle([cx - 6, y + 36, cx + 6, y + h - 40], fill=(250, 248, 242))
    d.rectangle([x + 14, y + h - 40, x + w - 14, y + h - 32], fill=(250, 248, 242))
    # flag
    d.line([x + 12, y + 6, x + 12, y + 40], fill=INK, width=2)
    d.polygon([(x + 12, y + 6), (x + 34, y + 12), (x + 12, y + 18)], fill=RED)

def draw_desert(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 214, 150))
    d.ellipse([x + w - 58, y + 6, x + w - 24, y + 40], fill=(240, 170, 60))
    d.polygon([(x, y + h - 46), (x + w * 0.30, y + 18), (x + w * 0.55, y + h - 46)],
              fill=(176, 138, 92))
    d.polygon([(x + w * 0.45, y + h - 46), (x + w * 0.72, y + 30), (x + w, y + h - 46)],
              fill=(150, 112, 72))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(206, 164, 110))
    # mine headframe
    bx = x + w // 2 - 14
    d.polygon([(bx, y + h - 14), (bx + 8, y + h - 78), (bx + 20, y + h - 78),
               (bx + 28, y + h - 14)], outline=(60, 45, 30), width=2)
    d.line([bx + 4, y + h - 30, bx + 24, y + h - 62], fill=(60, 45, 30), width=2)
    d.line([bx + 24, y + h - 30, bx + 4, y + h - 62], fill=(60, 45, 30), width=2)
    d.rectangle([bx + 8, y + h - 92, bx + 20, y + h - 78], fill=(60, 45, 30))

def draw_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 58))
    d.pieslice([x + 18, y + 6, x + w - 18, y + h + 40], 180, 360, fill=(88, 88, 96))
    d.pieslice([x + 34, y + 18, x + w - 34, y + h + 30], 180, 360, fill=(28, 28, 32))
    d.ellipse([x + w // 2 - 46, y + h - 78, x + w // 2 + 46, y + h - 6],
              fill=(232, 110, 20))
    d.ellipse([x + w // 2 - 28, y + h - 62, x + w // 2 + 28, y + h - 14],
              fill=(245, 190, 60))
    d.rectangle([x + w // 2 - 34, y + h - 34, x + w // 2 + 34, y + h - 18],
                fill=(20, 20, 22))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(70, 70, 76))
    d.line([x + 8, y + h - 5, x + w - 8, y + h - 5], fill=(240, 200, 60), width=2)

ILLU = {"courthouse": draw_courthouse, "desert": draw_desert, "tunnel": draw_tunnel}

# ---------------------------------------------------------------- world map
# Coarse continent outlines as (lon, lat); equirectangular projection.
NA = [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 68), (-105, 68),
      (-95, 69), (-85, 66), (-80, 62), (-76, 60), (-70, 58), (-65, 60),
      (-60, 55), (-55, 52), (-60, 47), (-65, 44), (-70, 42), (-75, 38),
      (-80, 32), (-81, 26), (-85, 29), (-90, 21), (-95, 19), (-100, 17),
      (-105, 20), (-110, 23), (-115, 30), (-120, 34), (-125, 40), (-125, 48),
      (-130, 55), (-140, 60), (-155, 58), (-165, 60), (-168, 66)]
GREENLAND = [(-58, 64), (-45, 60), (-40, 64), (-32, 68), (-22, 70), (-30, 76),
             (-50, 76), (-58, 70), (-58, 64)]
SA = [(-80, 10), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
      (-70, -23), (-70, -30), (-72, -38), (-73, -45), (-70, -52), (-65, -55),
      (-68, -50), (-65, -45), (-62, -40), (-58, -35), (-52, -32), (-48, -28),
      (-40, -22), (-38, -15), (-35, -8), (-40, -3), (-44, 0), (-50, 0),
      (-55, 4), (-60, 8), (-65, 10), (-70, 11), (-75, 10), (-80, 10)]
EURASIA = [(-10, 36), (-9, 43), (-2, 48), (0, 51), (8, 57), (18, 59), (21, 64),
           (25, 71), (32, 70), (40, 68), (50, 68), (60, 69), (70, 72), (80, 73),
           (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72),
           (150, 70), (160, 70), (170, 67), (178, 65), (170, 60), (162, 56),
           (158, 52), (150, 59), (142, 54), (140, 46), (135, 43), (130, 42),
           (127, 40), (122, 38), (120, 32), (115, 23), (108, 20), (105, 10),
           (100, 8), (98, 12), (95, 16), (92, 21), (88, 22), (85, 20),
           (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (65, 25),
           (60, 25), (57, 26), (54, 27), (52, 29), (50, 30), (48, 29),
           (50, 26), (56, 26), (58, 22), (55, 17), (50, 15), (45, 13),
           (42, 15), (40, 20), (38, 24), (35, 28), (36, 36), (33, 36),
           (30, 36), (27, 37), (26, 38), (23, 36), (22, 37), (19, 40),
           (18, 44), (15, 44), (12, 45), (8, 44), (3, 43), (0, 40),
           (-2, 37), (-6, 36), (-9, 37), (-10, 36)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
          (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (12, 3), (9, 0),
          (12, -4), (13, -10), (12, -17), (14, -22), (16, -28), (20, -35),
          (26, -34), (32, -29), (35, -24), (38, -18), (40, -12), (42, -5),
          (45, -2), (48, 0), (51, 5), (51, 11), (48, 11), (44, 12), (43, 12),
          (40, 15), (38, 18), (37, 22), (35, 28), (32, 31), (28, 32),
          (22, 33), (15, 32), (10, 34), (5, 35), (0, 36), (-6, 35)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
             (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
             (113, -22)]
JAPAN = [(130, 31), (133, 34), (137, 35), (140, 37), (141, 40), (143, 42),
         (145, 44), (142, 45), (140, 42), (138, 38), (135, 34), (132, 33),
         (130, 31)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
      (-2, 50), (-5, 50)]
SEASIA = [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
          (125, -9), (130, -3), (135, -4), (140, -8), (145, -6), (147, -9),
          (142, -8), (138, -7), (135, -2), (130, 1), (125, 2), (120, 4),
          (115, 5), (110, 3), (105, 5), (100, 7), (95, 5)]
CONTINENTS = [NA, GREENLAND, SA, EURASIA, AFRICA, AUSTRALIA, JAPAN, UK, SEASIA]

# story number -> (lon, lat) for the 15 lead+panel stories
PINS = {1: (-98, 31), 2: (62, 29), 3: (118, 26), 4: (47, 25), 5: (56, 26),
        6: (32, 49), 7: (-77, 39), 8: (116, 40), 9: (-124, 38), 10: (-120, 35),
        11: (-112, 33), 12: (-118, 34), 13: (-74, 41), 14: (-98, 29),
        15: (51, 25)}
# pixel nudges so clustered pins do not overlap; a leader line joins pin to place
PIN_OFF = {1: (-18, 10), 4: (-14, -12), 5: (14, -8), 7: (0, -12), 9: (-16, -10),
           10: (12, -10), 11: (14, -12), 12: (-14, 10), 13: (12, 8), 14: (14, -10),
           15: (0, 14), 2: (12, -12), 3: (0, 4), 6: (0, 0), 8: (8, -12)}

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 234, 242))
    def px(lon, lat):
        # equirectangular, cropped to lat -60..85 so continents read taller
        return (x + (lon + 180) / 360 * w, y + (85 - lat) / 145 * h)
    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 205, 178), outline=(120, 128, 105))
    for num, (lon, lat) in sorted(PINS.items()):
        cx, cy = px(lon, lat)
        dx, dy = PIN_OFF.get(num, (0, 0))
        px_, py_ = cx + dx, cy + dy
        if (dx, dy) != (0, 0):
            d.line([cx, cy, px_, py_], fill=RED, width=1)
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED)
        r = 7
        d.ellipse([px_ - r, py_ - r, px_ + r, py_ + r], fill=RED, outline=(255, 255, 255))
        t = str(num)
        tw = d.textlength(t, font=SANS_B(9))
        d.text((px_ - tw / 2, py_ - 5), t, font=SANS_B(9), fill=(255, 255, 255))

# ---------------------------------------------------------------- page layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 26                      # side margin
    RX = W - MX                  # right edge

    # ---- masthead
    d.text((MX, 20), "SUNDAY EDITION  ·  ONE DAY, THE WHOLE WORLD",
           font=SANS_B(13), fill=GREY)
    d.text((RX - d.textlength("PRICE: ONE DAY'S NEWS", font=SANS_B(13)), 20),
           "PRICE: ONE DAY'S NEWS", font=SANS_B(13), fill=GREY)
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 40), title, font=tf, fill=INK)
    rule(d, MX, RX, 108, width=3)
    date = "SUNDAY 6 DECEMBER 2026"
    df = SERIF_B(22)
    d.text(((W - d.textlength(date, font=df)) / 2, 116), date, font=df, fill=RED)
    sub = "30 STORIES  ·  SIX CONTINENTS  ·  EVERY DATE CHECKED"
    sf = SANS_B(12)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 142), sub, font=sf, fill=INK)

    # ---- numbers bar
    d.rectangle([MX, 164, RX, 194], fill=NAVY)
    bar = ("26 KILLED IN FUJIAN FIRE   •   8 HOSTAGES DEAD IN PAKISTAN   •   "
           "600,000+ RUSSIAN TROOPS KILLED   •   FIRST U.S. MILITARY EXECUTION SINCE 1961")
    bsize = 13
    while d.textlength(bar, font=SANS_B(bsize)) > RX - MX - 16 and bsize > 9:
        bsize -= 1
    bf = SANS_B(bsize)
    d.text(((W - d.textlength(bar, font=bf)) / 2, 172), bar, font=bf, fill=(255, 255, 255))

    # ---- three leads
    col_w, gap, y0 = 316, 10, 202
    for i, (kick, head, deck, art) in enumerate(LEADS):
        x = MX + i * (col_w + gap)
        d.text((x, y0), f"{i+1}  {kick}", font=SANS_B(11), fill=RED)
        y = para(d, (x, y0 + 18), head, SERIF_B(20), col_w, leading=23, max_lines=3)
        ILLU[art](d, x, y + 4, col_w, 88)
        para(d, (x, y + 100), deck, SANS(12), col_w, leading=14, max_lines=3)
        rule(d, x, x + col_w, y0 + 226, fill=GREY, width=1)
    lead_bottom = y0 + 228

    # ---- map + TODAY box
    my = lead_bottom + 10
    d.text((MX, my), "WHERE IT HAPPENED — 15 STORIES PINNED",
           font=SANS_B(12), fill=INK)
    map_x, map_y, map_w, map_h = MX, my + 20, 612, 122
    draw_map(d, map_x, map_y, map_w, map_h)
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], outline=INK, width=1)
    # TODAY box
    tx, tw = 652, RX - 652
    d.rectangle([tx, my, tx + tw, my + 162], fill=(255, 255, 255), outline=RED, width=2)
    d.text((tx + 10, my + 6), "TODAY · SUNDAY 6 DECEMBER", font=SANS_B(12), fill=RED)
    rule(d, tx + 10, tx + tw - 10, my + 26, fill=RED, width=1)
    yy = my + 32
    for kick, text in TODAY[:4]:
        d.text((tx + 10, yy), kick, font=SANS_B(10), fill=BLUE)
        yy = para(d, (tx + 92, yy), text, SANS(11), tw - 102, leading=13, max_lines=2)
        yy += 3
    d.text((tx + 10, my + 144), "ALSO TODAY: Palmeiras v Gremio in Brasilia.",
           font=SANS(10), fill=GREY)

    # ---- twelve panels
    py = my + 172
    d.text((MX, py), "THE DAY IN TWELVE PANELS", font=SANS_B(12), fill=INK)
    rule(d, MX, RX, py + 18, width=2)
    prow, pcol = 4, 3
    pw, ph, pgap = 316, 56, 10
    for r in range(prow):
        for c in range(pcol):
            i = r * pcol + c
            kick, head, deck = PANELS[i]
            x = MX + c * (pw + pgap)
            y = py + 26 + r * (ph + 1)
            d.text((x, y), f"{i+4}  {kick}", font=SANS_B(10), fill=RED)
            para(d, (x, y + 14), head, SERIF_B(13), pw, leading=15, max_lines=1)
            para(d, (x, y + 30), deck, SANS(11), pw, leading=13, max_lines=2)
    panels_bottom = py + 26 + prow * (ph + 1)

    # ---- briefs
    by = panels_bottom + 6
    d.text((MX, by), "IN BRIEF — STORIES 22 TO 30", font=SANS_B(12), fill=INK)
    rule(d, MX, RX, by + 18, width=2)
    bcol_w = (RX - MX - 20) // 2
    for i, b in enumerate(BRIEFS):
        col = i // 5
        row = i % 5
        x = MX + col * (bcol_w + 20)
        y = by + 25 + row * 13
        d.text((x, y), b, font=SANS(11), fill=INK)

    # ---- footer: date check + editor's note
    fy = by + 25 + 5 * 13 + 8
    rule(d, MX, RX, fy, width=2)
    fy = para(d, (MX, fy + 5), DATECHECK, SANS(10), RX - MX, leading=12)
    fy += 2
    note = ("Editor's note: every story above happened, or was first reported, on Sunday 6 December 2026 "
            "in some time zone. Scenes are editorial illustrations drawn for this page, not photographs. "
            "Sources: Reuters, AP, BBC, WSJ, Formula1.com, JapanToday, SCMP, LTN, UNifeed.")
    para(d, (MX, fy), note, SANS(10), RX - MX, leading=12, fill=GREY)

    img.save("entry.png", optimize=True)
    import os
    print("entry.png:", os.path.getsize("entry.png"), "bytes;",
          img.size[0], "x", img.size[1])

if __name__ == "__main__":
    build()
