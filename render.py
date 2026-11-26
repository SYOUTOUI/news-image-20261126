"""Render the 2026-11-26 world-news poster as a 1024x1024 PNG.

Fresh implementation for the make.fun news-image-20261126 entry.
Six real news stories from 26 November 2026, drawn with Pillow on a
dark ink background: a masthead, a 2x3 grid of story cards, and a
sources footer. No external assets, no network.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

INK = (14, 21, 34)
CARD = (26, 36, 54)
CARD_EDGE = (58, 74, 100)
GOLD = (201, 162, 75)
PAPER = (235, 232, 222)
MUTED = (168, 178, 192)
FAINT = (118, 128, 146)

SERIF_BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

STORIES = [
    ("01", "贸易", "美国拟对 14 经济体加税，中国至高 20%",
     "美方拟对 14 个经济体加征关税，其中对中国税率最高达 20%。"),
    ("02", "冲突", "科威特无人机袭击，2 名意大利人死亡",
     "科威特遭遇无人机袭击，两名意大利人丧生。"),
    ("03", "金融", "西班牙央行行长接任欧洲央行行长",
     "西班牙央行行长 Hernández de Cos 将接任欧洲央行行长。"),
    ("04", "灾难", "开罗油罐车爆炸，31 死",
     "开罗一辆油罐车爆炸，造成 31 人死亡。"),
    ("05", "冲突", "俄导弹袭基辅购物中心，7 伤",
     "俄罗斯导弹袭击基辅一座购物中心，7 人受伤。"),
    ("06", "社会", "梅西感恩节游行因暴风雨延期",
     "梅西感恩节大游行因暴风雨天气延期举行。"),
]

SOURCES = "Reuters · AP · Al Jazeera · Euronews · The Korea Times"

MARGIN = 44
GAP = 20


def font(path, size):
    return ImageFont.truetype(path, size, index=0)


def wrap(draw, text, fnt, max_width):
    """Greedy character wrap that never exceeds max_width."""
    lines = []
    line = ""
    for ch in text:
        trial = line + ch
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = ch
    if line:
        lines.append(line)
    if len(lines) >= 2 and len(lines[-1]) <= 2:
        while len(lines[-1]) < 3 and len(lines[-2]) > 1:
            lines[-1] = lines[-2][-1] + lines[-1]
            lines[-2] = lines[-2][:-1]
    return lines


def draw_card(draw, x, y, w, h, number, tag, headline, summary):
    pad = 22
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14,
                           fill=CARD, outline=CARD_EDGE, width=1)
    badge = 34
    cx, cy = x + pad + badge // 2, y + pad + badge // 2
    draw.ellipse([cx - badge // 2, cy - badge // 2,
                  cx + badge // 2, cy + badge // 2],
                 outline=GOLD, width=2)
    num_font = font(SANS, 19)
    draw.text((cx, cy), number, font=num_font, fill=GOLD, anchor="mm")
    tag_font = font(SANS, 20)
    draw.text((x + pad + badge + 12, cy), tag, font=tag_font,
              fill=MUTED, anchor="lm")
    head_font = font(SERIF_BOLD, 28)
    inner = w - 2 * pad
    head_lines = wrap(draw, headline, head_font, inner)[:2]
    hy = y + pad + badge + 16
    for line in head_lines:
        draw.text((x + pad, hy), line, font=head_font, fill=PAPER,
                  anchor="la")
        hy += 38
    sum_font = font(SANS, 21)
    sum_lines = wrap(draw, summary, sum_font, inner)[:2]
    sy = hy + 10
    for line in sum_lines:
        draw.text((x + pad, sy), line, font=sum_font, fill=MUTED,
                  anchor="la")
        sy += 30


def build():
    image = Image.new("RGB", (W, H), INK)
    draw = ImageDraw.Draw(image)
    date_font = font(SANS, 24)
    draw.text((MARGIN, 46), "2026年11月26日", font=date_font,
              fill=GOLD, anchor="la")
    title_font = font(SERIF_BOLD, 66)
    draw.text((MARGIN, 76), "世界新闻", font=title_font, fill=PAPER,
              anchor="la")
    draw.line([(MARGIN, 158), (W - MARGIN, 158)], fill=GOLD, width=2)
    grid_top = 182
    grid_bottom = 948
    cols, rows = 2, 3
    card_w = (W - 2 * MARGIN - (cols - 1) * GAP) // cols
    card_h = (grid_bottom - grid_top - (rows - 1) * GAP) // rows
    for i, (number, tag, headline, summary) in enumerate(STORIES):
        col, row = i % cols, i // cols
        x = MARGIN + col * (card_w + GAP)
        y = grid_top + row * (card_h + GAP)
        draw_card(draw, x, y, card_w, card_h, number, tag, headline,
                  summary)
    foot_font = font(SANS, 18)
    draw.text((W // 2, 972), "来源：" + SOURCES, font=foot_font,
              fill=FAINT, anchor="ma")
    return image
