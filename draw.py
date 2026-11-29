"""Draw the one-image summary of Sunday 29 November 2026 world news.

Flat vector-style illustration, drawn from scratch with Pillow:
a navy header naming the day, then five story rows, each with its own
small original illustration, a headline and one line of explanation,
and a footer that states every story's first-report date and source.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)
NAVY = (20, 36, 62)
GOLD = (232, 184, 75)
INK = (28, 32, 40)
GREY = (92, 96, 104)
CARD = (255, 255, 255)
SKY = (214, 232, 242)
SEA = (64, 128, 178)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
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


def pill(draw, x, y, text, fill):
    fnt = font(BOLD, 15)
    w = draw.textlength(text, font=fnt) + 18
    draw.rounded_rectangle([x, y, x + w, y + 22], radius=11, fill=fill)
    draw.text((x + 9, y + 3), text, font=fnt, fill=(255, 255, 255))
    return w


def globe(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(96, 165, 210),
                 outline=(255, 255, 255), width=3)
    draw.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r],
                 outline=(255, 255, 255), width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=(255, 255, 255), width=2)
    draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
             start=200, end=340, fill=(255, 255, 255), width=2)
    draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
             start=20, end=160, fill=(255, 255, 255), width=2)


def ballot_box(draw, ox, oy):
    # Spanish flag stripes across the box front, ballot paper on top.
    draw.rounded_rectangle([ox + 30, oy + 52, ox + 160, oy + 122],
                           radius=6, fill=(178, 34, 34))
    draw.rectangle([ox + 30, oy + 74, ox + 160, oy + 100], fill=(244, 194, 44))
    draw.rectangle([ox + 30, oy + 52, ox + 160, oy + 60], fill=(178, 34, 34))
    draw.polygon([(ox + 78, oy + 8), (ox + 118, oy + 8),
                  (ox + 112, oy + 56), (ox + 84, oy + 56)], fill=(255, 255, 255),
                 outline=(120, 120, 120))
    draw.line([(ox + 88, oy + 34), (ox + 96, oy + 44), (ox + 110, oy + 20)],
              fill=(34, 139, 34), width=5)
    draw.rectangle([ox + 30, oy + 46, ox + 160, oy + 54], fill=(120, 20, 20))


def strait(draw, ox, oy):
    # Blue strait between two shores; a small red flag on the left shore.
    draw.rounded_rectangle([ox, oy, ox + 190, oy + 130], radius=10, fill=SEA)
    draw.polygon([(ox, oy + 130), (ox, oy + 30), (ox + 62, oy + 52),
                  (ox + 74, oy + 130)], fill=(96, 160, 110))
    draw.polygon([(ox + 190, oy + 130), (ox + 190, oy + 44),
                  (ox + 128, oy + 62), (ox + 118, oy + 130)],
                 fill=(70, 130, 84))
    for i, yy in enumerate((34, 52, 70, 88, 106)):
        x0 = ox + 82 + (i % 2) * 8
        draw.line([x0, oy + yy, x0 + 26, oy + yy], fill=(255, 255, 255),
                  width=3)
    draw.line([ox + 40, oy + 18, ox + 40, oy + 58], fill=(240, 240, 240),
              width=3)
    draw.polygon([(ox + 40, oy + 18), (ox + 74, oy + 27), (ox + 40, oy + 37)],
                 fill=(204, 0, 0))


def talks(draw, ox, oy):
    # Two figures seated across a table, a document between them.
    draw.rounded_rectangle([ox, oy, ox + 190, oy + 130], radius=10,
                           fill=(232, 222, 196))
    draw.ellipse([ox + 34, oy + 26, ox + 62, oy + 54], fill=(40, 90, 160))
    draw.polygon([(ox + 26, oy + 58), (ox + 70, oy + 58),
                  (ox + 76, oy + 96), (ox + 20, oy + 96)], fill=(40, 90, 160))
    draw.ellipse([ox + 128, oy + 26, ox + 156, oy + 54], fill=(240, 240, 240),
                 outline=(90, 90, 90))
    draw.polygon([(ox + 120, oy + 58), (ox + 164, oy + 58),
                  (ox + 170, oy + 96), (ox + 114, oy + 96)],
                 fill=(240, 240, 240), outline=(90, 90, 90))
    draw.ellipse([ox + 66, oy + 92, ox + 124, oy + 104], fill=(120, 72, 32))
    draw.rectangle([ox + 88, oy + 104, ox + 102, oy + 122], fill=(120, 72, 32))
    draw.rectangle([ox + 80, oy + 82, ox + 110, oy + 96], fill=(255, 255, 255),
                   outline=(150, 150, 150))
    draw.line([ox + 84, oy + 87, ox + 106, oy + 87], fill=(90, 90, 90), width=2)
    draw.line([ox + 84, oy + 92, ox + 102, oy + 92], fill=(90, 90, 90), width=2)


def race_car(draw, ox, oy):
    # Flat Formula 1 car in profile, checkered flag behind it.
    draw.rounded_rectangle([ox, oy, ox + 190, oy + 130], radius=10, fill=SKY)
    # Speed lines trailing behind the car.
    for lx, ly, ln in ((8, 44, 22), (4, 58, 30), (10, 72, 18)):
        draw.line([ox + lx, oy + ly, ox + lx + ln, oy + ly],
                  fill=(255, 255, 255), width=3)
    # Checkered flag on its pole, gold ball on top.
    draw.line([ox + 158, oy + 18, ox + 158, oy + 78], fill=(60, 60, 60), width=4)
    draw.ellipse([ox + 154, oy + 12, ox + 162, oy + 20], fill=(232, 184, 75))
    for r in range(2):
        for c in range(3):
            x0 = ox + 158 + c * 11
            y0 = oy + 16 + r * 11
            if (r + c) % 2 == 0:
                draw.rectangle([x0, y0, x0 + 11, y0 + 11], fill=(30, 30, 30))
            else:
                draw.rectangle([x0, y0, x0 + 11, y0 + 11], fill=(255, 255, 255))
    # Soft ground shadow under the car.
    draw.ellipse([ox + 22, oy + 116, ox + 172, oy + 126], fill=(160, 190, 205))
    draw.line([ox + 8, oy + 122, ox + 182, oy + 122], fill=(90, 90, 90), width=3)
    draw.polygon([(ox + 20, oy + 96), (ox + 34, oy + 66), (ox + 96, oy + 58),
                  (ox + 128, oy + 70), (ox + 166, oy + 78), (ox + 172, oy + 96)],
                 fill=(200, 30, 30))
    draw.polygon([(ox + 96, oy + 58), (ox + 108, oy + 40), (ox + 128, oy + 44),
                  (ox + 128, oy + 70)], fill=(160, 20, 20))
    # Front wing with a lower flap.
    draw.polygon([(ox + 166, oy + 78), (ox + 172, oy + 60), (ox + 182, oy + 60),
                  (ox + 182, oy + 78)], fill=(30, 30, 30))
    draw.rectangle([ox + 168, oy + 84, ox + 186, oy + 90], fill=(30, 30, 30))
    # Driver helmet in the cockpit, dark visor.
    draw.ellipse([ox + 100, oy + 42, ox + 122, oy + 62], fill=(255, 255, 255),
                 outline=(40, 40, 40), width=2)
    draw.rectangle([ox + 108, oy + 50, ox + 122, oy + 56], fill=(20, 36, 62))
    # Gold number roundel "63" (pole-sitter Russell) on the sidepod.
    draw.ellipse([ox + 70, oy + 70, ox + 94, oy + 94], fill=(232, 184, 75),
                 outline=(255, 255, 255), width=2)
    draw.text((ox + 76, oy + 74), "63", font=font(BOLD, 13), fill=(20, 36, 62))
    draw.ellipse([ox + 34, oy + 88, ox + 66, oy + 120], fill=(25, 25, 25))
    draw.ellipse([ox + 44, oy + 98, ox + 56, oy + 110], fill=(190, 190, 190))
    draw.ellipse([ox + 128, oy + 88, ox + 160, oy + 120], fill=(25, 25, 25))
    draw.ellipse([ox + 138, oy + 98, ox + 150, oy + 110], fill=(190, 190, 190))


def baseball(draw, ox, oy):
    # Green diamond, bases, a ball with red stitching and a bat.
    draw.rounded_rectangle([ox, oy, ox + 190, oy + 130], radius=10,
                           fill=(126, 178, 96))
    draw.polygon([(ox + 95, oy + 22), (ox + 168, oy + 78), (ox + 95, oy + 122),
                  (ox + 22, oy + 78)], fill=(196, 164, 110))
    draw.polygon([(ox + 95, oy + 34), (ox + 152, oy + 78), (ox + 95, oy + 110),
                  (ox + 38, oy + 78)], fill=(232, 214, 170))
    for bx, by in ((95, 30), (150, 78), (95, 108), (40, 78)):
        draw.rectangle([ox + bx - 5, oy + by - 5, ox + bx + 5, oy + by + 5],
                       fill=(255, 255, 255))
    draw.line([ox + 30, oy + 18, ox + 74, oy + 62], fill=(150, 105, 60),
              width=9)
    draw.ellipse([ox + 118, oy + 14, ox + 168, oy + 64], fill=(255, 255, 255),
                 outline=(200, 60, 60), width=2)
    draw.arc([ox + 126, oy + 22, ox + 150, oy + 56], start=300, end=120,
             fill=(200, 60, 60), width=3)
    draw.arc([ox + 136, oy + 22, ox + 160, oy + 56], start=240, end=60,
             fill=(200, 60, 60), width=3)


STORIES = [
    {
        "tag": "SPAIN", "color": (178, 34, 34),
        "head": "Spain votes in a snap election",
        "body": "Voters pick a new parliament; polls point to a PP-Vox majority "
                "that could end eight years of Socialist rule.",
        "art": ballot_box,
    },
    {
        "tag": "TAIWAN", "color": (204, 0, 0),
        "head": "Beijing: reunification \u201ccannot be stopped\u201d",
        "body": "China answers Taiwan\u2019s local elections, in which the DPP "
                "doubled its counties but lost the Taipei mayoral race.",
        "art": strait,
    },
    {
        "tag": "ISRAEL", "color": (40, 90, 160),
        "head": "Netanyahu and Eisenkot meet today",
        "body": "Israel\u2019s PM offers his rival the first turn as premier in a "
                "unity government to break the post-election deadlock.",
        "art": talks,
    },
    {
        "tag": "FORMULA 1", "color": (200, 30, 30),
        "head": "Race day at the Qatar Grand Prix",
        "body": "Russell starts on pole ahead of champion Antonelli in Formula 1\u2019s "
                "penultimate race of the season at Lusail.",
        "art": race_car,
    },
    {
        "tag": "BASEBALL", "color": (34, 120, 60),
        "head": "Mets lock up Benge for $130m",
        "body": "New York agrees an eight-year, $130 million extension with young "
                "outfielder Carson Benge.",
        "art": baseball,
    },
]

FOOTER = [
    "Sources, first reported 29 Nov 2026 unless noted: Reuters \u2014 Spain election; Beijing on Taiwan; "
    "Netanyahu\u2013Eisenkot meeting (offer 28 Nov); Qatar GP race (pole 28 Nov). Mets deal: Archynetys live wire, 29 Nov.",
    "All five stories are events of Sunday 29 November 2026. Original flat illustrations drawn for this entry.",
]


def build(path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 128], fill=NAVY)
    globe(d, 66, 64, 40)
    d.text((128, 18), "THE WORLD TODAY", font=font(BOLD, 54), fill=(255, 255, 255))
    d.text((128, 82), "Sunday 29 November 2026", font=font(BOLD, 30),
           fill=GOLD)
    d.rectangle([0, 128, W, 134], fill=GOLD)

    head_f = font(BOLD, 26)
    body_f = font(REG, 20)
    y = 146
    for story in STORIES:
        d.rounded_rectangle([12, y, W - 12, y + 142], radius=12, fill=CARD)
        story["art"](d, 24, y + 6)
        tx = 232
        pill(d, tx, y + 10, story["tag"], story["color"])
        d.text((tx, y + 38), story["head"], font=head_f, fill=NAVY)
        lines = wrap(d, story["body"], body_f, W - tx - 24)
        ly = y + 76
        for line in lines[:2]:
            d.text((tx, ly), line, font=body_f, fill=INK)
            ly += 28
        y += 150

    foot_f = font(REG, 14)
    d.line([16, 898, W - 16, 898], fill=GOLD, width=2)
    fy = 908
    for line in FOOTER:
        for part in wrap(d, line, foot_f, W - 32):
            d.text((16, fy), part, font=foot_f, fill=(70, 74, 82))
            fy += 20

    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
