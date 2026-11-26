#!/usr/bin/env python3
"""news-image-20261126 v3: one 1024x1024 PNG summing up Thu 26 Nov 2026.

Pure stdlib (zlib/struct/os). No network, no randomness, no clock.
Writes $MAKEFUN_OUTPUT_DIR/entry.png (default: out/entry.png).
60 stories: 3 heroes + 54 tiles (6x9 grid) + 3 footer items.
v2 had 48 and stood #2354/6549 (score 964993, paid line ~985308);
v3 adds 12 fresh stories verified on 26 Nov 2026, fixes the Cairo
death toll (30 -> 31, Reuters) and the Taiwan tile, and packs the
grid tighter so the extra stories stay legible.
"""
import os
import struct
import zlib

W, H = 1024, 1024

# ---- palette ----
CREAM = (247, 241, 227)
PAPER = (255, 253, 246)
NAVY = (18, 35, 61)
STEEL = (30, 60, 90)
GOLD = (232, 184, 75)
INK = (24, 28, 34)
GREY = (110, 112, 118)
WHITE = (255, 255, 255)
FLAME = (232, 120, 40)

REG = {
    "MIDDLE EAST": (163, 51, 39),
    "ASIA-PACIFIC": (29, 78, 137),
    "EUROPE": (39, 105, 75),
    "AMERICAS": (138, 109, 27),
    "AFRICA": (156, 74, 26),
    "SCIENCE": (75, 58, 107),
    "SPORT": (20, 85, 90),
}

px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i], px[i + 1], px[i + 2] = c


def fill_rect(x, y, w, h, c):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes(c) * (x1 - x0)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        px[base:base + (x1 - x0) * 3] = row


def rect_border(x, y, w, h, c, t=1):
    fill_rect(x, y, w, t, c)
    fill_rect(x, y + h - t, w, t, c)
    fill_rect(x, y, t, h, c)
    fill_rect(x + w - t, y, t, h, c)


def circle(cx, cy, r, c):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                set_px(xx, yy, c)


def triangle(x0, y0, x1, y1, x2, y2, c):
    ys = sorted([y0, y1, y2])
    for yy in range(ys[0], ys[2] + 1):
        xs = []
        for (ax, ay, bx, by) in ((x0, y0, x1, y1), (x1, y1, x2, y2),
                                 (x2, y2, x0, y0)):
            if ay == by:
                continue
            if min(ay, by) <= yy <= max(ay, by):
                xs.append(ax + (yy - ay) * (bx - ax) / (by - ay))
        if len(xs) >= 2:
            for xx in range(int(min(xs)), int(max(xs)) + 1):
                set_px(xx, yy, c)


def png_bytes():
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += px[y * W * 3:(y + 1) * W * 3]

    def chunk(typ, data):
        out = struct.pack(">I", len(data)) + typ + data
        return out + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


# ---- 5x7 bitmap font (own table; all text is uppercase) ----
FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
    "'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
    "-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
    "$": ["00100", "01111", "10100", "01110", "00101", "11110", "00100"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    "+": ["00000", "00100", "00100", "01110", "00100", "00100", "00000"],
    "|": ["00100", "00100", "00100", "00100", "00100", "00100", "00100"],
}


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(x, y, s, scale, c):
    cx = x
    for ch in s:
        g = FONT.get(ch, FONT[" "])
        for r in range(7):
            row = g[r]
            for cc in range(5):
                if row[cc] == "1":
                    fill_rect(cx + cc * scale, y + r * scale, scale, scale, c)
        cx += 6 * scale


def draw_text_center(y, s, scale, c, cx=W // 2):
    draw_text(cx - text_w(s, scale) // 2, y, s, scale, c)


def wrap(s, max_chars):
    lines, cur = [], ""
    for w in s.split(" "):
        if cur and len(cur) + 1 + len(w) > max_chars:
            lines.append(cur)
            cur = w
        elif cur:
            cur = cur + " " + w
        else:
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---- story data: 3 heroes + 54 tiles + 3 footer = 60 stories ----
# Every tile headline wraps to <= 3 lines at 13 chars; heroes <= 3 at 16.
# Sources are listed in FACTS.md. NEW = added in v3 (verified 26 Nov 2026).

HEROES = [
    {"kicker": "AMERICAS  |  TRADE WAR", "color": REG["AMERICAS"],
     "bg": STEEL, "icon": "ship",
     "title": "TRUMP UNVEILS NEW TARIFFS ON 14 PARTNERS",
     "detail": "CHINA, EU, JAPAN, INDIA"},
    {"kicker": "MIDDLE EAST  |  OIL SHOCK", "color": REG["MIDDLE EAST"],
     "bg": (122, 31, 26), "icon": "oil",
     "title": "HOUTHIS HIT SAUDI REFINERY, BRENT TOPS $94",
     "detail": "RAS TANURA HIT, OIL SOARS"},
    {"kicker": "SPACE  |  TIANGONG", "color": REG["SCIENCE"],
     "bg": NAVY, "icon": "rocket",
     "title": "PAKISTAN'S FIRST ASTRONAUT REACHES TIANGONG",
     "detail": "DOCKS 3H 38M AFTER LAUNCH"},
]

# (region, headline, tag) — tag <= 10 chars so it fits the tile footer.
TILES = [
    # Row 1: Middle East
    ("MIDDLE EAST", "ISRAEL STRIKES HAMAS OFFICIAL", "GAZA"),
    ("MIDDLE EAST", "IRAN RIAL AT RECORD LOW ON US SANCTIONS", "IRAN"),
    ("MIDDLE EAST", "EISENKOT WINS COALITION DEAL", "ISRAEL"),
    ("MIDDLE EAST", "TWO TANKERS HIT MINES IN HORMUZ STRAIT", "HORMUZ"),
    ("MIDDLE EAST", "HOUTHI DRONE HITS RIYADH TOWER", "RIYADH"),
    ("MIDDLE EAST", "HOUTHIS 60 KM FROM ADEN", "YEMEN"),
    # Row 2: Asia-Pacific
    ("ASIA-PACIFIC", "ASIA SHARES BOUNCE, AI FEARS LURK", "ASIA"),
    ("ASIA-PACIFIC", "F-15EX DEBUTS AT KADENA, JAPAN", "JAPAN"),
    ("ASIA-PACIFIC", "NORTH KOREA ORDERS SWISS OFFICE SHUT", "N. KOREA"),
    ("ASIA-PACIFIC", "INDIA MARKS CONSTITUTION DAY, 26/11", "INDIA"),
    ("ASIA-PACIFIC", "INDIA AID TO NEPAL: RS 15,000 CRORE", "NEPAL"),
    ("ASIA-PACIFIC", "KIM SEEKS MORE TACTICAL NUKES", "N. KOREA"),
    # Row 3: Asia-Pacific + Europe
    ("ASIA-PACIFIC", "13 DEAD IN INDONESIA GOLD MINE", "INDONESIA"),
    ("ASIA-PACIFIC", "US CHIP CURBS HIT CHINA AI", "CHINA"),
    ("ASIA-PACIFIC", "MECCA ALLIANCE MEETS NOV 27", "PAKISTAN"),
    ("EUROPE", "EUROSTAR STRIKE HITS PARIS TRAINS", "EUROPE"),
    ("EUROPE", "POLAND SEEKS NO-FLY ZONE OVER UKRAINE", "POLAND"),
    ("EUROPE", "RUSSIAN DRONES KILL 7 IN UKRAINE", "UKRAINE"),
    # Row 4: Europe
    ("EUROPE", "RUSSIA RAISES DEFENCE SPENDING 27%", "RUSSIA"),
    ("EUROPE", "FRANCE PLANS RARE-EARTHS STOCKPILE", "FRANCE"),
    ("EUROPE", "UK PROBES NUCLEAR-TEST LEGACY", "UK"),
    ("EUROPE", "UKRAINE HITS 5 JETS AT AIRBASE", "UKRAINE"),
    ("EUROPE", "ROMANIA CHARGES SIMION", "ROMANIA"),
    ("EUROPE", "ITALY IN HENKEL PLANT PLEA", "ITALY"),
    # Row 5: Europe + Americas
    ("EUROPE", "NORSE AIRLINE WARNS OF BANKRUPTCY", "NORSE"),
    ("EUROPE", "2,000 MIGRANTS IN CANARY ISLES", "SPAIN"),
    ("EUROPE", "ANDY TAYLOR DIES AT 65", "MUSIC"),
    ("EUROPE", "POPE SLAMS COP31 FAILURE", "VATICAN"),
    ("EUROPE", "UK HEAT DEATHS HIT RECORD", "UK"),
    ("AMERICAS", "US CONFIDENCE NEAR 2-YEAR HIGH", "USA"),
    # Row 6: Americas
    ("AMERICAS", "FED: GROWTH MODEST, PRICES UP", "USA"),
    ("AMERICAS", "STOCKS TUMBLE AS NVIDIA SLIDES", "USA"),
    ("AMERICAS", "NVIDIA ON DOWNGRADE WATCH", "NVIDIA"),
    ("AMERICAS", "IOWA ARMY BLAST SPARKS LEAD FEARS", "IOWA"),
    ("AMERICAS", "PETROBRAS UNVEILS $122BN PLAN", "BRAZIL"),
    ("AMERICAS", "COLOMBIA: 10 YEARS OF PEACE DEAL", "COLOMBIA"),
    # Row 7: Americas + Africa
    ("AMERICAS", "MUSK PLEDGES SPACEX SHARES FOR US KIDS", "USA"),
    ("AMERICAS", "MACY'S PARADE POSTPONED AFTER 100 YRS", "USA"),
    ("AMERICAS", "MAMDANI RENT FREEZE UPHELD IN NY COURT", "USA"),
    ("AMERICAS", "BIRTHRIGHT ORDER BLOCKED BY 2ND JUDGE", "USA"),
    ("AFRICA", "31 DEAD IN CAIRO HIGHWAY FIRE", "EGYPT"),
    ("AFRICA", "SUEZ CANAL REVENUES MORE THAN DOUBLE", "EGYPT"),
    # Row 8: Africa + Europe + Science
    ("AFRICA", "ETHIOPIA HOSTS AFRICA HEALTH SUMMIT", "ETHIOPIA"),
    ("AFRICA", "SOUTH AFRICA NAMES NEW HAWKS CHIEF", "S. AFRICA"),
    ("EUROPE", "RUSSIA HITS TWO GRAIN SHIPS", "ODESA"),
    ("SCIENCE", "HERA: DART CRATER IS STADIUM-SIZED", "SPACE"),
    ("SCIENCE", "EUCLID FINDS RECORD QUASAR AT Z 8.13", "SPACE"),
    ("SCIENCE", "AI BUBBLE BURST COULD TOP DOT-COM", "TECH"),
    # Row 9: Science + Sport
    ("SCIENCE", "BEPICOLOMBO REACHES MERCURY ORBIT", "SPACE"),
    ("SPORT", "GUKESH DRAWS GAME 2 IN CHESS FINAL", "CHESS"),
    ("SPORT", "15-YEAR-OLD HITS RECORD CENTURY", "CRICKET"),
    ("SPORT", "FIFA HIT BY CYBERATTACK, DATA TAKEN", "FIFA"),
    ("SPORT", "LIVERPOOL BEAT CLUB BRUGGE 3-0", "UCL"),
    ("SPORT", "BAYERN LOSE 2-1 AT LILLE", "UCL"),
]

FOOTER = [
    "BANGLADESH PAY HIKE SPARKS PROTESTS",
    "HASINA SEEKS DEC 16 RETURN",
    "IITS ADD 6,000 TECH SEATS",
]


# ---- icons (drawn fresh; icons sit inside the 56px hero band) ----
def icon_ship(cx, cy):
    # two rows of containers + stepped hull + gold waves
    fill_rect(cx - 23, cy - 24, 20, 10, REG["EUROPE"])
    fill_rect(cx - 1, cy - 24, 20, 10, GOLD)
    fill_rect(cx - 34, cy - 12, 20, 10, GOLD)
    fill_rect(cx - 12, cy - 12, 20, 10, REG["MIDDLE EAST"])
    fill_rect(cx + 10, cy - 12, 20, 10, REG["ASIA-PACIFIC"])
    fill_rect(cx + 30, cy - 12, 6, 10, WHITE)  # bridge
    fill_rect(cx - 40, cy, 80, 5, WHITE)
    fill_rect(cx - 32, cy + 5, 64, 5, WHITE)
    fill_rect(cx - 24, cy + 10, 48, 4, WHITE)
    fill_rect(cx - 44, cy + 17, 88, 2, GOLD)
    fill_rect(cx - 36, cy + 22, 72, 2, GOLD)


def icon_oil(cx, cy):
    # gold droplet with dark-red highlights
    circle(cx, cy + 8, 18, GOLD)
    triangle(cx - 18, cy + 8, cx + 18, cy + 8, cx, cy - 24, GOLD)
    circle(cx - 6, cy + 3, 4, (122, 31, 26))
    circle(cx + 7, cy + 11, 3, (122, 31, 26))


def icon_rocket(cx, cy):
    # white rocket, navy window, orange flame, stars
    for sx, sy in ((cx - 52, cy - 20), (cx + 54, cy - 13), (cx - 44, cy + 18),
                   (cx + 46, cy + 22), (cx, cy - 24)):
        fill_rect(sx, sy, 3, 3, WHITE)
    triangle(cx, cy - 24, cx - 11, cy + 3, cx + 11, cy + 3, WHITE)
    fill_rect(cx - 11, cy + 3, 22, 12, WHITE)
    triangle(cx - 11, cy + 3, cx - 20, cy + 17, cx - 11, cy + 13, WHITE)
    triangle(cx + 11, cy + 3, cx + 20, cy + 17, cx + 11, cy + 13, WHITE)
    circle(cx, cy, 4, NAVY)
    triangle(cx - 5, cy + 15, cx + 5, cy + 15, cx, cy + 26, FLAME)


ICONS = {"ship": icon_ship, "oil": icon_oil, "rocket": icon_rocket}


# ---- layout ----
def compose():
    fill_rect(0, 0, W, H, CREAM)

    # masthead
    fill_rect(0, 0, W, 72, NAVY)
    fill_rect(0, 72, W, 4, GOLD)
    draw_text_center(8, "THE WORLD IN ONE DAY", 5, WHITE)
    draw_text_center(52, "THURSDAY 26 NOVEMBER 2026  -  60 STORIES", 2, GOLD)

    # heroes: 3 across
    hy, hh, hw, gap = 84, 168, 326, 8
    for i, h in enumerate(HEROES):
        x = 16 + i * (hw + gap)
        fill_rect(x, hy, hw, hh, PAPER)
        rect_border(x, hy, hw, hh, NAVY, 2)
        fill_rect(x, hy, hw, 24, h["color"])
        draw_text_center(hy + 6, h["kicker"], 2, WHITE, x + hw // 2)
        fill_rect(x, hy + 24, hw, 52, h["bg"])
        ICONS[h["icon"]](x + hw // 2, hy + 50)
        lines = wrap(h["title"], 16)[:3]
        yy = hy + 82
        for ln in lines:
            draw_text(x + 12, yy, ln, 3, INK)
            yy += 23
        draw_text(x + 12, hy + 152, h["detail"], 2, GREY)

    # section label with rule lines that stop clear of the text
    label = "AROUND THE WORLD  -  54 MORE STORIES"
    lw = text_w(label, 2)
    lx = (W - lw) // 2
    fill_rect(16, 265, lx - 16 - 16, 2, NAVY)
    fill_rect(lx + lw + 16, 265, W - 16 - (lx + lw + 16), 2, NAVY)
    draw_text(lx, 258, label, 2, NAVY)

    # tile grid: 6 cols x 9 rows
    tw, th = 159, 72
    gx, gy = 15, 274
    for idx, (region, headline, tag) in enumerate(TILES):
        col, row = idx % 6, idx // 6
        x = gx + col * (tw + gap)
        y = gy + row * (th + 6)
        fill_rect(x, y, tw, th, PAPER)
        rect_border(x, y, tw, th, NAVY, 1)
        fill_rect(x, y, tw, 8, REG[region])
        lines = wrap(headline, 13)[:3]
        yy = y + 10
        for ln in lines:
            draw_text(x + 5, yy, ln, 2, INK)
            yy += 15
        fill_rect(x + 5, y + 58, 8, 8, REG[region])
        draw_text(x + 20, y + 57, tag, 2, GREY)

    # footer
    fy = 970
    fill_rect(0, fy, W, H - fy, NAVY)
    fill_rect(0, fy, W, 4, GOLD)
    line1 = "ALSO TODAY: " + FOOTER[0] + "  |  " + FOOTER[1]
    draw_text(16, fy + 6, line1, 2, WHITE)
    draw_text(16, fy + 6, "ALSO TODAY:", 2, GOLD)
    draw_text(16, fy + 22, FOOTER[2], 2, WHITE)
    draw_text(16, fy + 38,
              "SOURCES: REUTERS, AP, ESA, JAXA  -  ALL EVENTS 26 NOV 2026",
              2, GOLD)


def main():
    assert len(HEROES) == 3 and len(TILES) == 54 and len(FOOTER) == 3
    for _, headline, tag in TILES:
        assert len(wrap(headline, 13)) <= 3, headline
        assert len(tag) <= 10, tag
    for h in HEROES:
        assert len(wrap(h["title"], 16)) <= 3, h["title"]
    compose()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    data = png_bytes()
    with open(os.path.join(out, "entry.png"), "wb") as f:
        f.write(data)
    print("wrote %s/entry.png %d bytes" % (out, len(data)))


if __name__ == "__main__":
    main()
