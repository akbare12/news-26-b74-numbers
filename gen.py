"""Render the 26 Nov 2026 world-news front page (1024x1024 PNG).

Layout V72: masthead, DATE CHECK, left column with a tall Macy's hero
(art on top, text below) plus two horizontal hero bands, right column
with a tall map, a pin index and a 2x5 card grid, then a full-width
ALSO section, a timeline strip and a footer. 50 stories in total:
3 heroes + 10 cards + 37 ALSO items. All facts from KANON-20261126.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
RED = (178, 34, 34)
GOLD = (198, 148, 28)
INK = (18, 18, 18)
GREY = (84, 84, 84)
LIGHT = (242, 240, 234)
CARD = (255, 255, 255)
LINE = (180, 175, 165)
OCEAN = (205, 225, 240)
LAND = (232, 226, 205)
TEAL = (14, 110, 110)


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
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


def text(draw, xy, s, fnt, fill=INK):
    draw.text(xy, s, font=fnt, fill=fill)


def box(draw, rect, fill, outline=None, width=1):
    draw.rectangle(rect, fill=fill, outline=outline, width=width)


def tag_chip(draw, x, y, tag):
    """Draw a [C]/[R]/[CL] chip; returns width used."""
    colors = {"C": (18, 110, 40), "R": (176, 92, 0), "CL": (122, 32, 120)}
    label = "[" + tag + "]"
    fnt = font(11, True)
    w = int(draw.textlength(label, font=fnt)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 19], radius=4,
                           fill=colors[tag])
    draw.text((x + 5, y + 3), label, font=fnt, fill=(255, 255, 255))
    return w


def draw_masthead(draw):
    box(draw, [0, 0, W, 56], NAVY)
    text(draw, (14, 8), "THE WORLD IN ONE PAGE", font(26, True),
         (255, 255, 255))
    text(draw, (14, 38), "WORLD NEWS  •  THURSDAY 26 NOVEMBER 2026",
         font(12, True), (255, 214, 90))
    text(draw, (880, 12), "50 STORIES", font(15, True), (255, 255, 255))
    text(draw, (880, 32), "10 REGIONS", font(12, True), (255, 214, 90))


def draw_datecheck(draw):
    box(draw, [0, 56, W, 92], (255, 243, 205), outline=LINE)
    text(draw, (14, 59), "DATE CHECK", font(13, True), RED)
    text(draw, (120, 59),
         "THURSDAY 26 NOVEMBER 2026  —  EVERY STORY HAPPENED OR WAS "
         "FIRST REPORTED ON 26 NOV UNLESS MARKED [CL] 25 NOV.",
         font(11, True), INK)
    text(draw, (14, 76),
         "[CL] ITEMS HAPPENED 25 NOV  -  ALL OTHERS 26 NOV",
         font(11, True), (122, 32, 120))


def draw_macy(draw):
    x, y, w = 8, 94, 500
    box(draw, [x, y, x + w, 338], CARD, outline=LINE, width=2)
    # art box: 140 px tall, balloons over a Manhattan skyline
    ax, ay, aw, ah = x + 6, y + 6, w - 12, 140
    draw.rectangle([ax, ay, ax + aw, ay + ah], fill=(135, 190, 230))
    for bx, by, bw, bh, col in [(60, 18, 74, 88, (214, 48, 49)),
                                (170, 30, 64, 76, (37, 99, 235)),
                                (270, 14, 80, 94, (245, 176, 65)),
                                (380, 32, 60, 70, (46, 160, 67))]:
        draw.ellipse([ax + bx, ay + by, ax + bx + bw, ay + by + bh],
                     fill=col, outline=(255, 255, 255), width=2)
        draw.line([ax + bx + bw // 2, ay + by + bh,
                   ax + bx + bw // 2, ay + ah - 34],
                  fill=(90, 90, 90), width=2)
    for sx in range(0, aw, 34):
        hh = 26 + (sx * 7) % 22
        draw.rectangle([ax + sx + 4, ay + ah - hh, ax + sx + 28,
                        ay + ah], fill=(52, 58, 74))
    lab = "MACY'S BALLOONS  —  NEW YORK"
    lf = font(11, True)
    lw = int(draw.textlength(lab, font=lf)) + 16
    draw.rectangle([ax + 12, ay + ah - 26, ax + 12 + lw, ay + ah - 6],
                   fill=(255, 255, 255))
    draw.text((ax + 20, ay + ah - 24), lab, font=lf, fill=NAVY)
    ty = y + 150
    tw = tag_chip(draw, x + 10, ty, "C")
    text(draw, (x + 16 + tw, ty + 1), "HERO 1  •  NEW YORK",
         font(11, True), RED)
    for i, ln in enumerate(wrap(draw, "MACY'S 100TH PARADE POSTPONED",
                                font(20, True), w - 20)):
        text(draw, (x + 10, ty + 22 + i * 23), ln, font(20, True), NAVY)
    deck = ("First weather postponement ever. The NYC storm grounds "
            "the giant balloons; the parade moves to Sat 28 Nov, "
            "08:30 ET.")
    dlines = wrap(draw, deck, font(12), w - 20)
    for i, ln in enumerate(dlines):
        text(draw, (x + 10, ty + 46 + i * 15), ln, font(12), INK)
    wy = ty + 46 + len(dlines) * 15 + 4
    text(draw, (x + 10, wy),
         "WHY IT MATTERS: America's iconic parade, halted by weather "
         "for the first time.",
         font(10, True), TEAL)


def draw_band(draw, y, tag, kicker, title, deck, why, art_kind):
    x, w, h = 8, 500, 172
    box(draw, [x, y, x + w, y + h], CARD, outline=LINE, width=2)
    ax, ay, aw, ah = x + 6, y + 6, 148, 160
    if art_kind == "tanker":
        draw.rectangle([ax, ay, ax + aw, ay + ah], fill=(58, 90, 110))
        draw.rectangle([ax, ay + 108, ax + aw, ay + ah],
                       fill=(30, 60, 90))
        draw.rectangle([ax + 18, ay + 62, ax + 130, ay + 108],
                       fill=(120, 40, 32))
        draw.rectangle([ax + 96, ay + 34, ax + 108, ay + 62],
                       fill=(200, 200, 200))
        for fx in (30, 62, 94, 122):
            draw.ellipse([ax + fx, ay + 40, ax + fx + 18, ay + 58],
                         fill=(245, 176, 65), outline=(255, 220, 120))
        lab = "TANKER  —  HORMUZ"
    else:
        draw.rectangle([ax, ay, ax + aw, ay + ah], fill=(16, 90, 70))
        pts = [(ax + 8, ay + 140), (ax + 40, ay + 96), (ax + 66, ay + 118),
               (ax + 96, ay + 66), (ax + 124, ay + 88), (ax + 140, ay + 46)]
        draw.line(pts, fill=(255, 214, 90), width=4, joint="curve")
        draw.line([(ax + 8, ay + 140), (ax + 140, ay + 140)],
                  fill=(255, 255, 255), width=2)
        lab = "MARKETS  —  REBOUND"
    lf = font(10, True)
    lw = int(draw.textlength(lab, font=lf)) + 12
    draw.rectangle([ax + 8, ay + ah - 22, ax + 8 + lw, ay + ah - 6],
                   fill=(255, 255, 255))
    draw.text((ax + 14, ay + ah - 20), lab, font=lf, fill=NAVY)
    tx = x + 164
    tw = tag_chip(draw, tx, y + 6, tag)
    text(draw, (tx + 6 + tw, y + 9), kicker, font(11, True), RED)
    lines = wrap(draw, title, font(17, True), w - 168)
    for i, ln in enumerate(lines):
        text(draw, (tx, y + 30 + i * 20), ln, font(17, True), NAVY)
    dy = y + 30 + len(lines) * 20 + 4
    for i, ln in enumerate(wrap(draw, deck, font(11), w - 168)):
        text(draw, (tx, dy + i * 15), ln, font(11), INK)
    wy = dy + 3 * 15 + 4
    for i, ln in enumerate(wrap(draw, why, font(10, True),
                                w - 168)):
        text(draw, (tx, wy + i * 14), ln, font(10, True), TEAL)


def draw_map(draw):
    x, y, w, h = 516, 94, 500, 236
    box(draw, [x, y, x + w, y + h], OCEAN, outline=LINE, width=2)
    text(draw, (x + 10, y + 6), "WHERE IT HAPPENED  —  12 PINS",
         font(12, True), NAVY)

    def px(lon, lat):
        mx = x + 8 + (lon + 180.0) / 360.0 * (w - 16)
        my = y + 26 + (80.0 - lat) / 140.0 * (h - 34)
        return mx, my

    continents = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 69), (-82, 66),
         (-76, 58), (-60, 47), (-70, 42), (-75, 32), (-80, 26),
         (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
         (-125, 49), (-145, 60), (-168, 66)],
        [(-80, 10), (-62, 8), (-52, 4), (-40, -5), (-35, -10),
         (-40, -22), (-50, -32), (-58, -38), (-68, -52), (-72, -40),
         (-80, -20), (-80, -5), (-80, 10)],
        [(-6, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
         (51, 11), (48, 2), (40, -8), (35, -18), (30, -28), (20, -35),
         (12, -18), (9, -2), (-8, 5), (-16, 15), (-17, 25), (-6, 36)],
        [(-10, 36), (-9, 43), (-2, 48), (3, 51), (8, 55), (18, 56),
         (21, 60), (28, 62), (30, 70), (40, 68), (42, 60), (30, 45),
         (28, 41), (19, 42), (12, 44), (3, 43), (-2, 37), (-10, 36)],
        [(40, 68), (60, 69), (75, 72), (100, 76), (130, 72), (160, 70),
         (178, 66), (162, 60), (142, 52), (140, 40), (128, 34),
         (122, 30), (110, 20), (105, 8), (100, 6), (92, 16), (88, 22),
         (80, 8), (77, 8), (72, 20), (66, 25), (58, 25), (50, 29),
         (44, 29), (40, 40), (40, 55), (40, 68)],
        [(114, -22), (124, -14), (132, -12), (142, -11), (146, -19),
         (150, -22), (153, -27), (150, -37), (140, -38), (130, -32),
         (124, -33), (115, -35), (114, -22)],
    ]
    for poly in continents:
        draw.polygon([px(lo, la) for lo, la in poly], fill=LAND,
                     outline=(160, 150, 125))
    pins = [("NEW YORK", -74.0, 40.7), ("KHASAB", 56.2, 26.2),
            ("DUBAI", 55.3, 25.2), ("KYIV", 30.5, 50.5),
            ("GAZA", 34.5, 31.4), ("MOSCOW", 37.6, 55.8),
            ("BOGOR", 106.8, -6.6), ("BANGKOK", 100.5, 13.8),
            ("COLOGNE", 7.0, 50.9), ("LONDON", -0.1, 51.5),
            ("OSLO", 10.8, 59.9), ("PYONGYANG", 125.8, 39.0)]
    # Display offsets (px) for pins whose true positions would
    # overlap: the Europe cluster (London/Cologne/Oslo/Kyiv/Moscow)
    # and the Gulf pair (Khasab/Dubai). True lon/lat above stay
    # exact; a leader line joins each displaced dot to its true
    # spot. Offsets were chosen so every pair of displayed centres
    # is >= 18 px apart (asserted below).
    offsets = {"KHASAB": (-12, 16), "DUBAI": (16, -6),
               "KYIV": (-5, 7), "MOSCOW": (19, -7),
               "COLOGNE": (-3, -12), "LONDON": (-18, 15),
               "OSLO": (12, -19)}
    centres = []
    for i, (name, lon, lat) in enumerate(pins, 1):
        cx, cy = px(lon, lat)
        ox, oy = offsets.get(name, (0, 0))
        dx, dy = cx + ox, cy + oy
        centres.append((dx, dy))
        if (ox, oy) != (0, 0):
            draw.line([cx, cy, dx, dy], fill=(90, 90, 90), width=1)
            draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2],
                         fill=(90, 90, 90))
        r = 9
        draw.ellipse([dx - r, dy - r, dx + r, dy + r], fill=RED,
                     outline=(255, 255, 255), width=2)
        nf = font(10, True)
        tw = draw.textlength(str(i), font=nf)
        draw.text((dx - tw / 2, dy - 7), str(i), font=nf,
                  fill=(255, 255, 255))
    for a in range(len(centres)):
        for b in range(a + 1, len(centres)):
            ddx = centres[a][0] - centres[b][0]
            ddy = centres[a][1] - centres[b][1]
            assert ddx * ddx + ddy * ddy >= 18 * 18, \
                "pins %d and %d closer than 18 px" % (a + 1, b + 1)
    return pins


def draw_pin_index(draw, pins):
    x, y, w, h = 516, 336, 500, 78
    box(draw, [x, y, x + w, y + h], CARD, outline=LINE, width=2)
    text(draw, (x + 10, y + 5), "PIN INDEX", font(11, True), NAVY)
    cols = [pins[0:4], pins[4:8], pins[8:12]]
    for ci, col in enumerate(cols):
        for ri, (name, lon, lat) in enumerate(col):
            num = ci * 4 + ri + 1
            yy = y + 24 + ri * 14
            xx = x + 10 + ci * 168
            draw.ellipse([xx, yy, xx + 12, yy + 12], fill=RED)
            nf = font(8, True)
            tw = draw.textlength(str(num), font=nf)
            draw.text((xx + 6 - tw / 2, yy + 2), str(num), font=nf,
                      fill=(255, 255, 255))
            draw.text((xx + 16, yy + 1), name, font=font(10, True),
                      fill=INK)


def draw_cards(draw):
    cards = [
        ("GAZA", "C", "Hamas education deputy killed",
         "Strike in Deir al-Balah kills Khaled Abu Nada and his wife; "
         "9 killed overnight."),
        ("KYIV", "C", "Missiles hit mall, 7 wounded",
         "Ballistic strike on Desnianskyi mall; 113 drones in the "
         "overnight attack."),
        ("BOGOR", "C", "Mine flood: 13 dead, 13 missing",
         "Illegal gold mine floods 100m underground after heavy rain."),
        ("NETANYAHU", "C", "Judge urges bribery charge dropped",
         "Court recommends prosecutors drop Case 4000, the sole "
         "bribery count."),
        ("N. KOREA", "C", "Kim tours nuclear plant",
         "Kim Jong Un urges wider use of tactical nuclear weapons."),
        ("STARMIND", "CL", "FCC clears 1m space data satellites",
         "SpaceX gets approval for orbital compute modules, 25 Nov; "
         "a first of its kind."),
        ("UK", "C", "Net migration falls to 77,000",
         "Lowest since 1997 outside the pandemic, ONS figures show."),
        ("MOSCOW", "C", "Record post-Soviet military budget",
         "Russia approves its biggest military budget since the "
         "Soviet era."),
        ("BANGKOK", "C", "Oil depot blast injures 7",
         "Explosion at Bangkok oil depot triggers evacuation alert; "
         "fire controlled."),
        ("GERMANY", "C", "2 held over synagogue plot",
         "Iraqi suspects arrested in Cologne and Heidelberg over a "
         "March plot."),
    ]
    x0, y0 = 516, 420
    cw, chh, gap = 246, 54, 8
    for idx, (region, tag, title, deck) in enumerate(cards):
        cx = x0 + (idx % 2) * (cw + gap)
        cy = y0 + (idx // 2) * (chh + 2)
        box(draw, [cx, cy, cx + cw, cy + chh], CARD, outline=LINE)
        tw = tag_chip(draw, cx + 5, cy + 4, tag)
        text(draw, (cx + 10 + tw, cy + 6), region, font(9, True), RED)
        text(draw, (cx + 5, cy + 22), title, font(10, True), NAVY)
        dlines = wrap(draw, deck, font(9), cw - 10)[:2]
        for i, ln in enumerate(dlines):
            text(draw, (cx + 5, cy + 34 + i * 10), ln, font(9), INK)
    return len(cards)


def draw_also(draw):
    x, y, w = 8, 700, 1008
    box(draw, [x, y, x + w, 880], (250, 248, 240), outline=LINE, width=2)
    text(draw, (x + 10, y + 5), "ALSO  —  37 MORE STORIES",
         font(13, True), NAVY)
    text(draw, (x + 330, y + 7),
         "Every item a different story. [CL] = claim / 25 Nov event.",
         font(10), GREY)
    items = [
        "[C] Eisenkot seals first Israel coalition deal",
        "[C] Merz: Russia ambitions go beyond Ukraine",
        "[R] UK on drone alert at airbases",
        "[C] Norse Atlantic halts all flights, warns bankruptcy",
        "[C] Poundland in administration; 11,000 jobs at risk",
        "[C] Malaysia sues Google for $146m",
        "[C] Kenya halts US-backed Ebola facility",
        "[C] Belarus offers to fly Zelensky to Moscow; he refuses",
        "[C] Kushner calls Putin a 'historic figure'",
        "[C] Estonia decides to shut its border",
        "[C] Copernicus: longest stretch above 2C warming",
        "[R] Nvidia halts AI server shipments to 4 nations",
        "[C] US Bitcoin funds hit record $4.94bn",
        "[CL] 25 Nov: Saudi downs 2 missiles aimed at Riyadh",
        "[CL] 25 Nov: UN rights chief Turk warns on Gaza",
        "[CL] 25 Nov: Myanmar rejects ICJ ruling",
        "[CL] 25 Nov: S&P, Nasdaq close lower on Wednesday",
        "[CL] 25 Nov: UKMTO 223-26 tanker hit east of Khasab",
        "[CL] 25 Nov: Jazan port suffers minor drone damage",
        "[CL] 25 Nov: Houthis claim Ras Tanura refinery hit",
        "[CL] 25 Nov: Eurostar services disrupted",
        "[CL] 25 Nov: Syria Captagon network hit",
        "[C] UKMTO 222-26: blast near tanker west of Dubai",
        "[C] Ukraine drones damage 5 jets at Savasleyka",
        "[C] Couple, 37 and 38, killed in Kharkiv strike",
        "[C] Kryvyi Rih strike wounds 18",
        "[C] Pump station burns in Bashkortostan",
        "[C] Philadelphia Thanksgiving parade cancelled",
        "[C] NYC mayor to miss rescheduled parade",
        "[C] Gold at $3,572 an ounce",
        "[C] OPEC+ to meet 29 Nov on 2027 output",
        "[C] US futures rise; Wall St shut for Thanksgiving",
        "[C] Russia claims Kyiv strike hit drone sites",
        "[C] Cargo vessel near Odesa claimed struck",
        "[C] NBC to replay 2025 parade on Thursday",
        "[C] East Coast storm brings heavy rain, high wind",
        "[C] Brent crude $93.8, up 0.9% on Thursday",
    ]
    cols = [items[0:13], items[13:25], items[25:37]]
    fnt = font(9)
    for ci, col in enumerate(cols):
        for ri, item in enumerate(col):
            yy = y + 26 + ri * 12
            xx = x + 10 + ci * 336
            s = item
            while draw.textlength(s, font=fnt) > 326 and len(s) > 10:
                s = s[:-1]
            draw.text((xx, yy), s, font=fnt, fill=INK)
    return len(items)


def draw_timeline(draw):
    x, y, w = 8, 886, 1008
    box(draw, [x, y, x + w, 946], NAVY2, outline=LINE, width=2)
    text(draw, (x + 10, y + 5), "TIMELINE  —  26 NOVEMBER 2026",
         font(12, True), (255, 214, 90))
    stops = [
        ("WED NIGHT", "Macy's postponement announced"),
        ("10:00 THU", "NYC high wind warning begins"),
        ("THU", "IRGC mine claim at Hormuz"),
        ("THU", "European markets rebound"),
        ("THU", "Kyiv mall strike; Gaza strike"),
        ("SAT 08:30 ET", "Macy's parade rescheduled"),
    ]
    for i, (when, what) in enumerate(stops):
        cx = x + 20 + i * 168
        draw.ellipse([cx, y + 30, cx + 10, y + 40], fill=(255, 214, 90))
        text(draw, (cx + 14, y + 28), when, font(10, True),
             (255, 255, 255))
        for j, ln in enumerate(wrap(draw, what, font(9), 150)):
            text(draw, (cx, y + 44 + j * 12), ln, font(9),
                 (220, 225, 235))


def draw_footer(draw):
    text(draw, (14, 958),
         "[C] CONFIRMED  ·  [R] REPORTED  ·  [CL] CLAIM / 25 NOV EVENT",
         font(12, True), INK)
    text(draw, (14, 978),
         "Sources: Reuters  ·  AP  ·  BBC  ·  CNN  ·  NPR  ·  UKMTO  ·  "
         "ONS  ·  KCNA",
         font(10), GREY)
    text(draw, (14, 994),
         "All stories 26 Nov 2026 unless marked [CL] 25 Nov. "
         "50 stories  ·  10 regions  ·  V72",
         font(10), GREY)


def main():
    img = Image.new("RGB", (W, H), LIGHT)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_datecheck(draw)
    draw_macy(draw)
    draw_band(draw, 344, "CL", "HERO 2  •  HORMUZ",
              "IRGC CLAIMS 2 TANKERS HIT MINES",
              "Supertanker carried 2M barrels off Khasab, Oman. "
              "The claim is unverified; no ship names given.",
              "WHY IT MATTERS: War at sea widens as oil climbs.",
              "tanker")
    draw_band(draw, 522, "C", "HERO 3  •  TRADE",
              "TRUMP TARIFFS: MARKETS REBOUND",
              "STOXX +1.6% as new levies look softer than feared. "
              "China faces 20%, the EU 15%.",
              "WHY IT MATTERS: Trade shock eases; impact seen modest.",
              "market")
    pins = draw_map(draw)
    draw_pin_index(draw, pins)
    n_cards = draw_cards(draw)
    n_also = draw_also(draw)
    draw_timeline(draw)
    draw_footer(draw)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, "heroes=3 cards=%d also=%d total=%d"
          % (n_cards, n_also, 3 + n_cards + n_also))


if __name__ == "__main__":
    main()
