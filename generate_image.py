#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up Saturday 5 December 2026.

Fully deterministic: fixed fonts, fixed geometry, no timestamps, no random
numbers, no network. Running it twice produces a byte-identical PNG.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (158, 27, 27)
DARK = (32, 32, 34)
GREY = (96, 92, 84)
RULE = (180, 172, 156)
ACCENT = (196, 132, 24)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading=None, bold_lead=None, bold_font=None):
    """Draw wrapped text; optional bold lead-in before the text."""
    if bold_lead:
        lead_w = draw.textlength(bold_lead + " ", font=bold_font)
        full = bold_lead + " " + text
    else:
        lead_w = 0
        full = text
    lines = wrap(draw, full, fnt, max_w)
    lh = leading or int(fnt.size * 1.32)
    cy = y
    for i, line in enumerate(lines):
        if bold_lead and i == 0:
            draw.text((x, cy), bold_lead + " ", font=bold_font, fill=fill)
            draw.text((x + lead_w, cy), line[len(bold_lead) + 1:], font=fnt, fill=fill)
        else:
            draw.text((x, cy), line, font=fnt, fill=fill)
        cy += lh
    return cy


def section(draw, x, y, col_w, title, items, body, body_b, max_y):
    """Draw one section: small-caps header with rule, then bulleted items."""
    head = font(SANS_B, 14)
    draw.text((x, y), title, font=head, fill=RED)
    tw = draw.textlength(title, font=head)
    draw.line([(x + tw + 8, y + 8), (x + col_w, y + 8)], fill=RULE, width=1)
    y += 24
    for lead, text in items:
        if y > max_y - 30:
            raise SystemExit("OVERFLOW in section %s" % title)
        y = draw_wrapped(draw, x, y, text, body, col_w, INK,
                         bold_lead=lead, bold_font=body_b, leading=14)
        y += 3
    return y + 4


def hero_panel(draw, x, y, w, h):
    """Drawn illustration: a highway tunnel at night, truck ablaze inside."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 24, 28))
    # tunnel mouth (arch)
    draw.pieslice([x + 8, y + 6, x + w - 8, y + h * 2 - 10], 180, 360, fill=(66, 64, 72))
    # road
    draw.polygon([(x + w * 0.28, y + h), (x + w * 0.72, y + h),
                  (x + w * 0.58, y + h * 0.62), (x + w * 0.42, y + h * 0.62)],
                 fill=(70, 68, 74))
    draw.line([(x + w * 0.5, y + h), (x + w * 0.5, y + h * 0.62)],
              fill=(220, 200, 120), width=3)
    # burning truck silhouette
    tx, ty, tw, th = x + w * 0.36, y + h * 0.40, w * 0.30, h * 0.22
    draw.rectangle([tx, ty, tx + tw, ty + th], outline=(150, 146, 140), width=2, fill=(16, 16, 18))
    draw.rectangle([tx + tw * 0.72, ty + th * 0.28, tx + tw, ty + th], outline=(150, 146, 140), width=2, fill=(16, 16, 18))
    # flames licking from the trailer
    flame = [(tx + tw * 0.05, ty + 2), (tx + tw * 0.18, ty - h * 0.22),
             (tx + tw * 0.30, ty + 2), (tx + tw * 0.44, ty - h * 0.27),
             (tx + tw * 0.58, ty + 2), (tx + tw * 0.70, ty - h * 0.17),
             (tx + tw * 0.82, ty + 2)]
    draw.polygon(flame, fill=(232, 116, 24))
    flame2 = [(tx + tw * 0.15, ty + 2), (tx + tw * 0.26, ty - h * 0.09),
              (tx + tw * 0.38, ty + 2), (tx + tw * 0.50, ty - h * 0.12),
              (tx + tw * 0.62, ty + 2)]
    draw.polygon(flame2, fill=(246, 196, 52))
    # smoke drifting out of the mouth
    for cx, cy, r in [(0.24, 0.30, 26), (0.32, 0.20, 32), (0.42, 0.13, 24),
                      (0.62, 0.16, 28), (0.72, 0.26, 22), (0.80, 0.34, 18)]:
        draw.ellipse([x + w * cx - r, y + h * cy - r * 0.7,
                      x + w * cx + r, y + h * cy + r * 0.7], fill=(128, 124, 118))
    # headlight glow of a trapped car behind
    draw.ellipse([x + w * 0.60, y + h * 0.78, x + w * 0.66, y + h * 0.84],
                 fill=(250, 240, 180))
    draw.ellipse([x + w * 0.70, y + h * 0.78, x + w * 0.76, y + h * 0.84],
                 fill=(250, 240, 180))
    # caption bar
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(0, 0, 0))
    cap = font(SANS_B, 11)
    draw.text((x + 8, y + h - 19), "THE JIKENG TUNNEL, FUJIAN  •  FRIDAY NIGHT",
              font=cap, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26  # margin
    inner = W - 2 * M

    # ---------- masthead ----------
    y = 18
    top = font(SANS_B, 12)
    d.text((M, y), "ONE DAY  •  ONE PAGE  •  29 STORIES", font=top, fill=GREY)
    right = "No. 339  •  SATURDAY EDITION"
    d.text((W - M - d.textlength(right, font=top), y), right, font=top, fill=GREY)
    y += 22
    mast = font(SERIF_B, 56)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=mast)) / 2, y), title, font=mast, fill=INK)
    y += 66
    d.line([(M, y), (W - M, y)], fill=INK, width=3)
    y += 6
    d.line([(M, y), (W - M, y)], fill=INK, width=1)
    y += 10
    date_f = font(SERIF_B, 28)
    date = "Saturday 5 December 2026"
    d.text(((W - d.textlength(date, font=date_f)) / 2, y), date,
           font=date_f, fill=RED)
    y += 38
    d.line([(M, y), (W - M, y)], fill=INK, width=1)
    y += 8

    # ---------- number strip ----------
    strip = [("26", "killed in a tunnel fire in China"),
             ("600,000+", "Russian troops killed, MI6 says"),
             ("-6,000", "US jobs lost in November"),
             ("$40,833", "Bitcoin's intraday low"),
             ("30", "hostages at a Pakistan mine"),
             ("$78bn", "Cognition's valuation")]
    strip_h = 42
    d.rectangle([M, y, W - M, y + strip_h], fill=DARK)
    cell = inner / len(strip)
    num_f, lab_f = font(SANS_B, 17), font(SANS, 10)
    for i, (num, lab) in enumerate(strip):
        cx = M + i * cell
        d.text((cx + 10, y + 5), num, font=num_f, fill=(255, 214, 110))
        d.text((cx + 10, y + 27), lab, font=lab_f, fill=(225, 220, 210))
        if i:
            d.line([(cx, y + 6), (cx, y + strip_h - 6)], fill=(90, 88, 84), width=1)
    y += strip_h + 10

    # ---------- hero ----------
    hero_h = 176
    panel_w = 400
    hero_panel(d, M, y, panel_w, hero_h)
    hx = M + panel_w + 16
    hw = W - M - hx
    hl = font(SERIF_B, 27)
    headline = "Tunnel fire kills 26 in China"
    for line in wrap(d, headline, hl, hw):
        d.text((hx, y), line, font=hl, fill=INK)
        y += 34
    y += 2
    sub = font(SANS, 13)
    hero_text = (
        "A semi-trailer caught fire in the Jikeng Tunnel on the Shenyang-Haikou "
        "expressway in Fujian late on Friday, trapping vehicles behind it. "
        "Twenty-two people died at the scene and four more in hospital, most "
        "from smoke; the driver was detained. It was the deadliest single "
        "incident of a grim day around the world.")
    y = draw_wrapped(d, hx, y, hero_text, sub, hw, INK, leading=18)
    # reset y to below the hero block (recomputed from the fixed geometry above)
    y = 18 + 22 + 66 + 5 + 1 + 8 + 38 + 1 + 6 + strip_h + 8 + hero_h + 10
    d.line([(M, y), (W - M, y)], fill=RULE, width=1)
    y += 10

    # ---------- sections, two columns ----------
    body, body_b = font(SANS, 12), font(SANS_B, 12)
    col_w = (inner - 24) // 2
    left_x, right_x = M, M + col_w + 24
    sections_top = y
    max_y = H - 40

    left = [
        ("EUROPE", [
            ("Kyiv hit again.", "Russian overnight strikes kill at least 4 across Ukraine; traffic over the Kaniv dam is halted after a strike."),
            ("MI6 toll.", "Spy chief Blaise Metreweli tells the Doha Forum 600,000+ Russian troops have been killed and 1.6m+ casualties suffered since 2022."),
            ("No NATO for Kyiv.", "Russia's foreign minister says Moscow will never accept Ukraine joining NATO, speaking at the Doha Forum."),
            ("Smuggling ring smashed.", "Police in France, Britain and the Netherlands arrest 11 in an Iraqi-Kurdish migrant-smuggling network."),
            ("G20 snub.", "Putin declines Trump's invitation to the G20 summit in the United States."),
        ]),
        ("MIDDLE EAST", [
            ("Jet down.", "A US F-16 goes down near the Strait of Hormuz; the pilot is rescued by an unmanned drone boat. The cause is under investigation."),
            ("Tanker hit.", "A projectile strikes the Indian tanker MT Desh Viraat near Fujairah; all 33 crew are safe and the fire is put out."),
            ("Mines claimed.", "Iran's Revolutionary Guards claim three tankers hit naval mines in the Strait of Hormuz; the claim is unverified."),
            ("Riyadh attacked.", "Saudi defences intercept a Houthi missile and drone aimed at Riyadh for a third straight night; the coalition hits back in Yemen."),
            ("Farasan port hit.", "Houthi missiles damage Saudi Arabia's Farasan port; the coalition calls its response \"decisive\"."),
        ]),
        ("ASIA & PACIFIC", [
            ("Mine siege.", "Separatists attack the Reko Diq copper-gold mine in Pakistan: 5 killed, about 30 hostages including Australians; some 950 people rescued."),
            ("Asteroid sampled.", "China's Tianwen-2 scoops material from asteroid Kamo'oalewa, the smallest body ever sampled; samples return in late 2027."),
            ("Nuclear blast.", "An explosion at Russia's Sarov nuclear research centre kills five people."),
            ("HIV drug lands.", "Twice-yearly lenacapavir, nearly 100% effective against HIV, reaches Zambia at about $40 a person a year."),
        ]),
    ]
    right = [
        ("THE AMERICAS", [
            ("Jobs shock.", "US employers cut 6,000 jobs in November against a forecast rise of 90,000; unemployment falls to 4.0%."),
            ("Bolton jailed.", "Ex-Trump adviser John Bolton is sentenced to six months in prison and a $2.25m fine over classified documents."),
            ("New voice.", "Trump names UN ambassador Mike Waltz as White House press secretary from 1 January."),
            ("Pardons & renames.", "Trump posthumously pardons jazz singer Billie Holiday and renames the San Bernardino National Forest after John Wayne."),
            ("Leaflets over Havana.", "A small plane drops leaflets over Cuba's capital calling for elections."),
            ("Fort Hood.", "The US Army is set to execute former major Nidal Hasan by firing squad for the 2009 shooting that killed 13."),
            ("Kennedy Center.", "A judge lets Trump close the Kennedy Center for two years of renovation, a win for its Trump-controlled board."),
        ]),
        ("AFRICA", [
            ("Boat sinks.", "At least 23 migrants, including four children, die when their boat sinks off Tunisia; 14 are rescued."),
        ]),
        ("MARKETS & TECH", [
            ("Stocks slide.", "Friday's sell-off: Dow 50,761 (-0.77%), S&P 7,297 (-1.47%), Nasdaq -2.37% as AI shares tumble."),
            ("Crypto crash.", "Bitcoin falls below $50,000 for the first time since August 2024, touching about $40,833; gold jumps to about $3,793."),
            ("Nvidia stumbles.", "Nvidia delays its quarterly filing and falls 7.8%; chief Jensen Huang told Congress he \"could not recall\" key facts 200+ times."),
            ("AI billions.", "Cognition, maker of the Devin coding agent, raises over $3bn at a $78bn valuation."),
            ("Open model.", "Alibaba releases the open Qwen4-35B model, with a native 1-million-token context window."),
            ("Data centres.", "Trump weighs subsidising AI data centres abroad, even as US chip stocks sell off."),
        ]),
    ]

    ly = sections_top
    for title, items in left:
        ly = section(d, left_x, ly, col_w, title, items, body, body_b, max_y)
    ry = sections_top
    for title, items in right:
        ry = section(d, right_x, ry, col_w, title, items, body, body_b, max_y)

    # ---------- footer ----------
    fy = H - 34
    d.line([(M, fy - 8), (W - M, fy - 8)], fill=RULE, width=1)
    foot = font(SANS, 10)
    d.text((M, fy), "Sources: Reuters, AP, BBC, Xinhua/CCTV, CNSA, US Bureau of Labor Statistics, "
                    "UKMTO, CENTCOM — all events of Saturday 5 December 2026.",
           font=foot, fill=GREY)
    d.text((M, fy + 14), "Drawn programmatically with Python/PIL. No photographs; the tunnel scene is an illustration.",
           font=foot, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
