#!/usr/bin/env python3
# World news infographic 1024x1024, dark editorial theme, 29 November 2026.
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = FD + "DejaVuSans-Bold.ttf"
F_REG = FD + "DejaVuSans.ttf"

BG = (18, 20, 26)
PANEL = (30, 33, 42)
PANEL2 = (36, 40, 50)
RED = (198, 40, 40)
RED_BRIGHT = (227, 60, 55)
WHITE = (240, 242, 246)
GREY = (150, 155, 165)
LGREY = (190, 194, 202)
AMBER = (230, 170, 60)
TEAL = (70, 170, 170)
GREEN = (90, 180, 110)
BLUE = (90, 150, 220)
PURPLE = (170, 120, 210)

TAG_COLORS = [RED_BRIGHT, AMBER, TEAL, BLUE]

def font(sz, bold=False):
    return ImageFont.truetype(F_BOLD if bold else F_REG, sz)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, f, maxw, maxlines):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
            if len(lines) == maxlines:
                break
    if cur and len(lines) < maxlines:
        lines.append(cur)
    return lines[:maxlines]

def ellipsize(text, f, maxw):
    if d.textlength(text, font=f) <= maxw:
        return text
    while text and d.textlength(text + "…", font=f) > maxw:
        text = text[:-1]
    return text + "…"

MARGIN = 46
INNER = W - 2 * MARGIN

# ---- Masthead ----
d.rectangle([0, 0, W, 14], fill=RED)
d.text((MARGIN, 34), "THE GLOBAL WIRE", font=font(58, True), fill=WHITE)
d.text((MARGIN + 4, 104), "WORLD NEWS  ·  SUNDAY  EDITION", font=font(19, True), fill=GREY)
d.text((MARGIN + 4, 138), "29 NOVEMBER 2026", font=font(26, True), fill=RED_BRIGHT)
# right masthead block
d.text((W - MARGIN, 42), "NO. 1", font=font(18, True), fill=GREY, anchor="ra")
d.text((W - MARGIN, 74), "SPECIAL REPORT", font=font(16, True), fill=GREY, anchor="ra")
d.text((W - MARGIN, 104), "DAILY BRIEFING", font=font(16, True), fill=GREY, anchor="ra")
# divider
d.rectangle([MARGIN, 178, W - MARGIN, 182], fill=RED)

# ---- 2x2 cards ----
CARD_Y0 = 200
GAP = 18
CARD_W = (INNER - GAP) // 2
CARD_H = 300
cards = [
    {
        "tag": "SPAIN  ·  ELECTION SHOCK",
        "color": RED_BRIGHT,
        "head": "Spain lurches right: PP wins snap election with absolute majority",
        "body": ("PP takes ~133 seats (32.5%); with Vox and UPN the right bloc "
                 "reaches ~186-187 seats, past the 176 needed for absolute "
                 "majority. Vox surges 33 to 52; PSOE falls to ~115. Turnout "
                 "hits a record ~79.5%. Sanchez concedes, calling it 'a sad "
                 "night'."),
        "take": "TAKEAWAY: First far-right in government since the Franco era; end of 8 years of sanchismo.",
    },
    {
        "tag": "ECUADOR  ·  VOTE  +  PERU  ·  CRASH",
        "color": AMBER,
        "head": "Ecuador votes nationwide as Peru loses 8 in helicopter crash",
        "body": ("Ecuador picks 222 mayors, 23 prefects and the CPCCS with "
                 ">80% turnout. Noboa's ADN makes its first local run; main "
                 "opposition Revolucion Ciudadana is suspended. In Peru, a "
                 "military helicopter crashes in VRAEM (Ayacucho): 8 dead, "
                 "pilot the sole survivor. El Nino red alert extended."),
        "take": "TAKEAWAY: 34 polling centers relocated amid El Nino floods (34 dead since August).",
    },
    {
        "tag": "IRAN-GULF  ·  CONFLICT",
        "color": TEAL,
        "head": "Saudi-led coalition strikes Houthis; missiles intercepted",
        "body": ("The coalition opens operations against the Houthis Sunday, "
                 "intercepting 3+ ballistic missiles over the Eastern "
                 "Province and Riyadh, and hitting Ras Isa port with 3 "
                 "airstrikes. Houthis claim 5 attacks on Saudi gas facilities "
                 "and a Red Sea port; Aden declares a 'red line'."),
        "take": "TAKEAWAY: OPEC+ seven producers warn attacks on energy and shipping threaten supply.",
    },
    {
        "tag": "MIDEAST  +  ASIA  ·  ROUND-UP",
        "color": BLUE,
        "head": "Gaza force approved; Beijing reacts to Taiwan vote",
        "body": ("Israel's cabinet approves a pilot deployment of an "
                 "international force to disarm Hamas in Gaza under the "
                 "Trump plan. Beijing's Zhang Han says the 'reunification "
                 "trend cannot be stopped' after Taiwan's election (DPP 10 / "
                 "KMT 11); a referendum abolishes the nuclear-free policy."),
        "take": "TAKEAWAY: Sudan: 14 civilians killed in two drone attacks in West Kordofan.",
    },
]

for i, c in enumerate(cards):
    x = MARGIN + (i % 2) * (CARD_W + GAP)
    y = CARD_Y0 + (i // 2) * (CARD_H + GAP)
    d.rounded_rectangle([x, y, x + CARD_W, y + CARD_H], radius=10, fill=PANEL)
    d.rectangle([x, y + 4, x + 4, y + CARD_H - 4], fill=c["color"])
    # tag chip
    f_tag = font(14, True)
    tag_txt = ellipsize(c["tag"], f_tag, CARD_W - 40)
    tw = d.textlength(tag_txt, font=f_tag)
    d.rounded_rectangle([x + 20, y + 16, x + 20 + tw + 20, y + 44], radius=6, fill=c["color"])
    d.text((x + 30, y + 30), tag_txt, font=f_tag, fill=(15, 16, 20), anchor="lm")
    # headline (2 lines max, 23px bold)
    f_head = font(23, True)
    yh = y + 56
    for ln in wrap(c["head"], f_head, CARD_W - 40, 2):
        d.text((x + 20, yh), ln, font=f_head, fill=WHITE)
        yh += 30
    # body (5 lines max, 14px)
    f_body = font(14)
    yb = yh + 12
    for ln in wrap(c["body"], f_body, CARD_W - 40, 5):
        d.text((x + 20, yb), ln, font=f_body, fill=LGREY)
        yb += 21
    # takeaway strip
    f_take = font(13, True)
    sy = y + CARD_H - 52
    d.rectangle([x + 10, sy, x + CARD_W - 10, y + CARD_H - 12], fill=PANEL2)
    ty = sy + 8
    for ln in wrap(c["take"], f_take, CARD_W - 36, 2):
        d.text((x + 24, ty), ln, font=f_take, fill=AMBER)
        ty += 18

# ---- Footer: ALSO ON THE WIRE ----
FY = CARD_Y0 + 2 * CARD_H + 2 * GAP + 6
d.text((MARGIN, FY), "ALSO ON THE WIRE", font=font(20, True), fill=WHITE)
d.text((W - MARGIN, FY + 6), "THE GLOBAL WIRE  ·  29 NOVEMBER 2026", font=font(13, True), fill=GREY, anchor="ra")
d.rectangle([MARGIN, FY + 30, W - MARGIN, FY + 33], fill=RED)

bullets = [
    ("N. KOREA", "Tests new ICBM; China 'seriously concerned'"),
    ("RUSSIA", "M6.2 earthquake strikes Kamchatka"),
    ("PAKISTAN", "Balochistan mine workers ambush: 11 dead"),
    ("IRAN", "Tanker hits mine in Strait of Hormuz"),
    ("ALBANIA", "Protests leave 35 injured on Saturday"),
    ("EUROSTAR", "Fatality halts service in Belgium"),
]
BY = FY + 44
col_w = (INNER - GAP) // 2
f_b1 = font(13, True)
f_b2 = font(13)
for i, (k, v) in enumerate(bullets):
    x = MARGIN + (i % 2) * (col_w + GAP)
    y = BY + (i // 2) * 24
    d.ellipse([x, y + 6, x + 6, y + 12], fill=RED_BRIGHT)
    d.text((x + 14, y), k, font=f_b1, fill=WHITE)
    d.text((x + 14 + d.textlength(k, font=f_b1) + 10, y), v, font=f_b2, fill=LGREY)

# credit line
d.text((W - MARGIN, H - 26), "THE GLOBAL WIRE · compiled 29 Nov 2026", font=font(12), fill=GREY, anchor="rs")

out = os.environ.get("NI_OUT", "/output/entry.png")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
img.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out))
