#!/usr/bin/env python3
"""Build the make.fun news-image bounty entry for Friday 27 November 2026.

Renders a dense, well-labelled newspaper broadsheet (1024x1024 PNG) that sums
up the day's world news: 40 stories, 11 sections, a UTC timeline and a date
check. All text is drawn with PIL from the story data below, so every
headline is spelled exactly as written here (no AI-image text garbling).

Run:  python3 build_image.py   -> writes entry.png next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 245, 238)
INK = (25, 25, 25)
GREY = (90, 90, 90)
FAINT = (150, 148, 140)
RED = (180, 35, 24)
NAVY = (31, 58, 95)
RULE = (200, 192, 175)
CARD = (255, 255, 255)

F_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# time: UTC first-reported time where verified, else "27 NOV" (date only).
LEADS = [
    dict(region="MIDDLE EAST", kicker="KUWAIT  •  IRAN WAR", time="00:00",
         headline="Drone strike kills two Italians in Kuwait as Iran denies any role",
         summary="Syria and Saudi Arabia blame Tehran; Trump says US victory is \u2018at hand\u2019."),
    dict(region="NORTH AMERICA", kicker="UNITED STATES", time="04:34",
         headline="Thanksgiving storms leave a million without power; Macy\u2019s parade postponed",
         summary="2,000+ flights delayed and 400 cancelled; emergencies declared in New York and New Jersey."),
    dict(region="EUROPE", kicker="UKRAINE  •  RUSSIA", time="02:14",
         headline="Zelenskyy warns of a new Russian mass strike as Trump presses Putin to pull back",
         summary="Overnight ballistic strikes wound seven in Kyiv; EU leaders split over a \u20ac45bn loan."),
]

# (region, time, headline)
STORIES = [
    ("NORTH AMERICA", "27 NOV", "FCC clears SpaceX plan for up to a million orbital data-centre satellites"),
    ("NORTH AMERICA", "27 NOV", "US approves fresh $621.9m military aid package for Ukraine"),
    ("NORTH AMERICA", "27 NOV", "Trump to visit Arizona for major TSMC chip-plant expansion"),
    ("NORTH AMERICA", "27 NOV", "World stocks slide as Trump tariffs rattle markets"),
    ("LATIN AMERICA", "00:11", "Argentina bars its central bank from printing money to fund spending"),
    ("LATIN AMERICA", "27 NOV", "Argentina senate advances bill to suspend primary elections"),
    ("LATIN AMERICA", "27 NOV", "Mexico presses Madrid over actress deported from Spain"),
    ("EUROPE", "27 NOV", "ECB picks Hern\u00e1ndez de Cos as next president, succeeding Lagarde"),
    ("EUROPE", "27 NOV", "Serbia sets presidential election for 27 December"),
    ("EUROPE", "27 NOV", "Putin seeks update to Russia\u2019s AI strategy, running to 2036"),
    ("EUROPE", "01:07", "AFP takes content platform offline after cyberattack"),
    ("UNITED KINGDOM", "27 NOV", "UK net migration falls to 77,000, lowest in three decades"),
    ("UNITED KINGDOM", "27 NOV", "Britain contacts 100,000 veterans over military readiness"),
    ("UNITED KINGDOM", "27 NOV", "Man guilty of attempted murder of 14, including train stabbing"),
    ("UNITED KINGDOM", "27 NOV", "Two held over burglary at William and Kate\u2019s country home"),
    ("MIDDLE EAST", "27 NOV", "Saudi jets hit 50 Houthi targets in Yemen airstrikes"),
    ("MIDDLE EAST", "27 NOV", "T\u00fcrkiye condemns Houthi assault on Riyadh financial district"),
    ("MIDDLE EAST", "27 NOV", "Two oil tankers hit by mines near Oman\u2019s Khasab port"),
    ("MIDDLE EAST", "01:08", "Israeli forces demolish farming village in the West Bank"),
    ("AFRICA", "04:06", "Thirteen Niger soldiers killed in Sanam attack near Mali border"),
    ("AFRICA", "27 NOV", "Gunmen kill 30 and burn homes in Nigeria\u2019s Niger State"),
    ("AFRICA", "27 NOV", "DR Congo Ebola cases pass 12,000 as fighting disrupts aid"),
    ("SOUTH ASIA", "00:47", "Death-sentenced Hasina sets 16 December return to Bangladesh"),
    ("SOUTH ASIA", "27 NOV", "BNP faction clash kills one in Bangladesh"),
    ("SOUTH ASIA", "27 NOV", "ICJ: Myanmar committed genocide against the Rohingya"),
    ("SOUTH ASIA", "27 NOV", "Pakistan court defers Imran Khan\u2019s sister verdict again"),
    ("EAST ASIA", "27 NOV", "North Korea \u2018suspends military aid to Russia\u2019"),
    ("EAST ASIA", "27 NOV", "Kim vows to expand nuclear arsenal, spurns Trump offer"),
    ("EAST ASIA", "27 NOV", "South Korea chief justice faces impeachment"),
    ("EAST ASIA", "27 NOV", "Taiwan plans drone link to Central and Eastern Europe"),
    ("SE ASIA & PACIFIC", "27 NOV", "Blast at Bangkok oil facility injures nine"),
    ("SE ASIA & PACIFIC", "27 NOV", "Gold-mine flood kills thirteen in Indonesia"),
    ("SE ASIA & PACIFIC", "27 NOV", "Philippine ombudsman suspends official over Christmas drive"),
    ("OCEANIA", "01:41", "New Zealand coalition falls one seat short of a majority"),
    ("OCEANIA", "27 NOV", "Australia pressed to free advocate held in Vietnam"),
    ("GLOBAL", "27 NOV", "UN forecasts zero growth in global maritime trade"),
    ("GLOBAL", "27 NOV", "Drone sets world speed record of 727 km/h in Germany"),
]

TIMELINE = [
    ("00:00", "Kuwait"),
    ("00:11", "Argentina"),
    ("00:47", "Hasina"),
    ("01:07", "AFP / W. Bank"),
    ("01:41", "N. Zealand"),
    ("02:14", "Kyiv"),
    ("04:06", "Niger"),
    ("04:34", "U.S. storms"),
]

REGION_ORDER = ["NORTH AMERICA", "LATIN AMERICA", "EUROPE", "UNITED KINGDOM",
                "MIDDLE EAST", "AFRICA", "SOUTH ASIA", "EAST ASIA",
                "SE ASIA & PACIFIC", "OCEANIA", "GLOBAL"]
REGION_COUNT = {"NORTH AMERICA": 5, "LATIN AMERICA": 3, "EUROPE": 5,
                "UNITED KINGDOM": 4, "MIDDLE EAST": 5, "AFRICA": 3,
                "SOUTH ASIA": 4, "EAST ASIA": 4, "SE ASIA & PACIFIC": 3,
                "OCEANIA": 2, "GLOBAL": 2}


# ---------------------------------------------------------------- helpers
def wrap_runs(runs, max_width):
    """Greedy word wrap over (text, font, colour) runs.

    Returns a list of lines; each line is a list of (word, font, colour).
    Words keep a trailing space except the last word of a run.
    """
    words = []
    for text, fnt, col in runs:
        parts = text.split(" ")
        for i, p in enumerate(parts):
            if p == "":
                continue
            words.append((p + (" " if i < len(parts) - 1 else ""), fnt, col))
    lines, cur, cur_w = [], [], 0.0
    for word, fnt, col in words:
        w = fnt.getlength(word)
        if cur and cur_w + w > max_width:
            lines.append(cur)
            cur, cur_w = [], 0.0
            word = word.lstrip()
            w = fnt.getlength(word)
        cur.append((word, fnt, col))
        cur_w += w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, leading):
    for line in lines:
        cx = x
        for word, fnt, col in line:
            draw.text((cx, y), word, font=fnt, fill=col)
            cx += fnt.getlength(word)
        y += leading
    return y


def text_w(fnt, s):
    return fnt.getlength(s)


# ---------------------------------------------------------------- render
def render(story_size=13):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin

    f_title = font(F_SERIF_B, 50)
    f_sub = font(F_SANS_B, 16)
    f_label = font(F_SANS_B, 13)
    f_kick = font(F_SANS_B, 12)
    f_lead_h = font(F_SERIF_B, 18)
    f_lead_s = font(F_SANS, 13)
    f_lead_t = font(F_SANS_B, 11)
    f_head = font(F_SANS_B, 14)
    f_story = font(F_SANS_B, story_size)
    f_time = font(F_SANS_B, story_size)
    f_tl_time = font(F_SANS_B, 11)
    f_tl_tag = font(F_SANS, 10)
    f_foot = font(F_SANS, 11)

    y = 18
    # masthead
    d.line([(mx, y), (W - mx, y)], fill=RED, width=3)
    y += 8
    title = "THE WORLD IN ONE IMAGE"
    d.text(((W - text_w(f_title, title)) / 2, y), title, font=f_title, fill=INK)
    y += 60
    sub = "FRIDAY, 27 NOVEMBER 2026   \u2022   40 STORIES   \u2022   11 SECTIONS   \u2022   ALL TIMES UTC"
    d.text(((W - text_w(f_sub, sub)) / 2, y), sub, font=f_sub, fill=NAVY)
    y += 24
    d.line([(mx, y), (W - mx, y)], fill=INK, width=2)
    y += 10

    # ---- lead band
    d.text((mx, y), "TOP OF THE DAY", font=f_label, fill=RED)
    y += 20
    col_w = 310
    col_x = [mx, mx + col_w + 18, mx + 2 * (col_w + 18)]
    lead_top = y
    lead_h = 0
    for i, lead in enumerate(LEADS):
        x = col_x[i]
        yy = lead_top
        d.text((x, yy), lead["kicker"], font=f_kick, fill=RED)
        yy += 17
        runs = [(lead["headline"], f_lead_h, INK)]
        lines = wrap_runs(runs, col_w)
        yy = draw_lines(d, x, yy, lines, 22)
        yy += 4
        runs = [(lead["summary"], f_lead_s, GREY)]
        lines = wrap_runs(runs, col_w)
        yy = draw_lines(d, x, yy, lines, 15)
        yy += 4
        d.text((x, yy), "FIRST REPORTED " + lead["time"] + " UTC", font=f_lead_t, fill=GREY)
        lead_h = max(lead_h, yy + 14 - lead_top)
    y = lead_top + lead_h + 8
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 10

    # ---- UTC timeline (event labels alternate above / below the line)
    d.text((mx, y), "UTC TIMELINE  \u2014  FRIDAY 27 NOVEMBER 2026  (AS OF 08:30 UTC)",
           font=f_label, fill=NAVY)
    y += 18
    tl_y = y + 26
    tl_x0, tl_x1 = mx + 30, W - mx - 30
    # 00:00 .. 05:00 scale
    def tl_x(hhmm):
        h, m = int(hhmm[:2]), int(hhmm[3:5])
        return tl_x0 + (tl_x1 - tl_x0) * (h * 60 + m) / 300.0
    d.line([(tl_x0, tl_y), (tl_x1, tl_y)], fill=NAVY, width=2)
    for j, (t, tag) in enumerate(TIMELINE):
        xx = tl_x(t)
        d.ellipse([xx - 5, tl_y - 5, xx + 5, tl_y + 5], fill=RED, outline=(255, 255, 255))
        if j % 2 == 0:
            ty = tl_y - 26
        else:
            ty = tl_y + 8
        d.text((xx - text_w(f_tl_time, t) / 2, ty), t, font=f_tl_time, fill=RED)
        d.text((xx - text_w(f_tl_tag, tag) / 2, ty + 12), tag, font=f_tl_tag, fill=INK)
    y = tl_y + 34
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8

    # ---- region grid
    grid_top = y
    grid_bottom = H - 58
    avail = grid_bottom - grid_top
    gap_block = 8
    lead_story = 15.5

    # group stories by region (grid only; leads live in the lead band)
    by_region = {r: [] for r in REGION_ORDER}
    for region, t, head in STORIES:
        by_region[region].append((t, head))

    def measure():
        blocks = []
        for region in REGION_ORDER:
            items = by_region[region]
            rows = []
            h = 24 + 4
            for t, head in items:
                runs = [("[" + t + "] ", f_time, RED if t != "27 NOV" else GREY),
                        (head, f_story, INK)]
                lines = wrap_runs(runs, col_w)
                rows.append(lines)
                h += len(lines) * lead_story + 3
            blocks.append((region, items, rows, h))
        return blocks

    blocks = measure()
    total = sum(b[3] for b in blocks) + gap_block * (len(blocks) - 3)
    # greedy balance into 3 columns (tallest block first)
    cols = [[], [], []]
    col_h = [0, 0, 0]
    for b in sorted(blocks, key=lambda b: -b[3]):
        k = col_h.index(min(col_h))
        cols[k].append(b)
        col_h[k] += b[3] + gap_block
    # restore region order inside each column
    for c in cols:
        c.sort(key=lambda b: REGION_ORDER.index(b[0]))
    need = max(col_h) - gap_block
    print("grid need %d avail %d story_size %s" % (need, avail, story_size))
    if need > avail:
        raise SystemExit("grid overflow: need %d px, have %d px (story_size=%s)"
                         % (need, avail, story_size))

    for ci, col_blocks in enumerate(cols):
        x = col_x[ci]
        yy = grid_top
        for region, items, rows, bh in col_blocks:
            d.rectangle([x, yy, x + col_w, yy + 24], fill=NAVY)
            d.text((x + 8, yy + 4), "%s  \u2014  %d" % (region, REGION_COUNT[region]),
                   font=f_head, fill=(255, 255, 255))
            yy += 24 + 4
            for lines in rows:
                yy = draw_lines(d, x, yy, lines, lead_story)
                yy += 3
            yy += gap_block - 3
    y = grid_top + need

    # ---- footer
    fy = H - 48
    d.line([(mx, fy), (W - mx, fy)], fill=INK, width=2)
    fy += 8
    d.text((mx, fy), "DATE CHECK \u2014 Every story above was first reported on Friday 27 November 2026 (UTC).",
           font=f_foot, fill=INK)
    fy += 15
    d.text((mx, fy), "Compiled 08:30 UTC from today\u2019s wire and digest reports  •  Entry for the make.fun "
                     "\u2018Sum up 27 November\u2019s world news in one image\u2019 bounty  •  1024 \u00d7 1024",
           font=f_foot, fill=GREY)
    return img


if __name__ == "__main__":
    import base64
    for size in (13, 12, 11):
        try:
            img = render(size)
            break
        except SystemExit as e:
            print("size", size, "->", e)
    else:
        raise SystemExit("could not fit grid")
    img.save(OUT, "PNG")
    n = os.path.getsize(OUT)
    print("wrote", OUT, img.size, "%d bytes (%.2f MiB)" % (n, n / 1048576.0))
    # also emit the base64 text the repository holds (the entry program
    # decodes it back to the PNG; see main.py)
    with open(OUT, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    with open(os.path.join(HERE, "assets", "entry.png.b64"), "w") as f:
        f.write(b64)
    print("wrote", os.path.join(HERE, "assets", "entry.png.b64"),
          len(b64), "chars")
