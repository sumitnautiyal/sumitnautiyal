"""Draw an animated pixel scene of a data pipeline as an SVG.

What it shows, left to right:
  1. A small server (the source) with a blinking light.
  2. Coloured records travelling along a pipe.
  3. A checkpoint with a check mark. A bad record (red) drops out here;
     good records leave it green.
  4. Green records flowing into a row of crops that grow from seed to flower.
A cloud drifts across, and a sun sits in the corner.

Every sprite is written as a grid of characters, one character per pixel,
so it is easy to read and change by hand. The SVG uses only CSS
animations, which GitHub shows when the file is used as an image. The sky
is transparent, so it works on GitHub's light and dark themes.

Run:  python3 make_pixel_pipeline.py   (writes pixel_pipeline.svg next to this file)
"""
from pathlib import Path

PX = 4            # size of one pixel in SVG units
COLS = 180        # scene width in pixels  (720 units)
ROWS = 24         # scene height in pixels (96 units)
GRASS_ROW = 20    # the grass line; everything stands on it

PALETTE = {
    # crops
    "G": "#5FA641", "D": "#3E7D2C", "B": "#7A4A26", "Y": "#F2C94C", "O": "#E0862F",
    # sky
    "W": "#E8EEF5", "L": "#B8C7D9", "S": "#F6D55C",
    # server
    "K": "#57606A", "k": "#8C959F", "s": "#2F363D",
    # checkpoint (a wooden crate)
    "C": "#A0703C", "c": "#7A4A26", "V": "#2DA44E",
}

SERVER = [
    "KKKKKKKKKK",
    "KkkkkkkkkK",
    "KsssssssKK",
    "KkkkkkkkkK",
    "KsssssssKK",
    "KkkkkkkkkK",
    "KsssssssKK",
    "KkkkkkkkkK",
    "KkkkkkkkkK",
    "KKKKKKKKKK",
]
CHECKPOINT = [
    "CCCCCCCCCCCC",
    "CccccccccccC",
    "Cc........cC",
    "Cc.......VcC",
    "Cc......V.cC",
    "Cc.V...V..cC",
    "Cc..V.V...cC",
    "Cc...V....cC",
    "CccccccccccC",
    "CCCCCCCCCCCC",
]
SEED = [".....", ".....", ".....", ".....", ".....", "..D..", ".BBB."]
SPROUT = [".....", ".....", ".....", "G...G", ".G.G.", "..D..", ".BBB."]
FLOWER = [".YYY.", "YYOYY", ".YYY.", "G.D.G", ".GDG.", "..D..", ".BBB."]
CLOUD = ["...WWW.....", ".WWWWWWW...", "WWWWWWWWWWW", ".LLLLLLLLL."]
SUN = [".SSS.", "SSSSS", "SSSSS", ".SSS."]


def sprite_rects(sprite, left, top):
    """Turn a character grid into SVG rects at (left, top), in pixels."""
    out = []
    for r, line in enumerate(sprite):
        for c, ch in enumerate(line):
            if ch != ".":
                out.append(f'<rect x="{(left + c) * PX}" y="{(top + r) * PX}" '
                           f'width="{PX}" height="{PX}" fill="{PALETTE[ch]}"/>')
    return "".join(out)


def block(col, row, width, height, color):
    """A solid rectangle measured in pixels."""
    return (f'<rect x="{col * PX}" y="{row * PX}" width="{width * PX}" '
            f'height="{height * PX}" fill="{color}"/>')


parts = []

# Ground: grass with a darker tuft every few pixels, then soil.
for col in range(COLS):
    parts.append(block(col, GRASS_ROW, 1, 1, "#3E7D2C" if col % 7 in (0, 3) else "#5FA641"))
parts.append(block(0, GRASS_ROW + 1, COLS, ROWS - GRASS_ROW - 1, "#8B5A2B"))
for col in range(2, COLS, 9):
    parts.append(block(col, GRASS_ROW + 2, 1, 1, "#6B4226"))

# Sky: sun and a drifting cloud.
parts.append(sprite_rects(SUN, COLS - 12, 1))
parts.append(f'<g class="cloud">{sprite_rects(CLOUD, 0, 2)}</g>')

# Source server, standing on the grass, with a blinking green light.
SERVER_LEFT = 4
server_top = GRASS_ROW - len(SERVER)
parts.append(sprite_rects(SERVER, SERVER_LEFT, server_top))
parts.append(f'<g class="led">{block(SERVER_LEFT + 8, server_top + 8, 1, 1, "#2DA44E")}</g>')

# Pipes. Records ride on the pipe's top row.
PIPE_ROW = GRASS_ROW - 5
PIPE1_START = SERVER_LEFT + len(SERVER[0])      # just right of the server
CHECK_LEFT = 60
PIPE1_END = CHECK_LEFT                          # stops at the checkpoint
CHECK_RIGHT = CHECK_LEFT + len(CHECKPOINT[0])
PIPE2_END = 96                                  # outlet into the field
for start, end in ((PIPE1_START, PIPE1_END), (CHECK_RIGHT, PIPE2_END)):
    parts.append(block(start, PIPE_ROW, end - start, 2, "#8C959F"))
    parts.append(block(start, PIPE_ROW + 2, end - start, 1, "#57606A"))

# Checkpoint crate.
parts.append(sprite_rects(CHECKPOINT, CHECK_LEFT, GRASS_ROW - len(CHECKPOINT)))

# Records. Each one is a 2x2 block that slides along a pipe and repeats.
# Pipe 1: raw records in mixed colours. Speed is about 11 pixels a second.
pipe1_len = (PIPE1_END - 2 - PIPE1_START) * PX
raw_colors = ["#E0862F", "#54AEFF", "#F2C94C", "#54AEFF"]
for i, color in enumerate(raw_colors):
    parts.append(f'<g class="raw" style="animation-delay:{-i}s">'
                 f'{block(PIPE1_START, PIPE_ROW - 2, 2, 2, color)}</g>')
# One bad record per cycle: reaches the checkpoint, then drops out and fades.
parts.append(f'<g class="bad" style="animation-delay:-2.5s">'
             f'{block(PIPE1_START, PIPE_ROW - 2, 2, 2, "#CF222E")}</g>')
# Pipe 2: clean records, all green, heading to the crops.
pipe2_len = (PIPE2_END - 2 - CHECK_RIGHT) * PX
for i in range(3):
    parts.append(f'<g class="clean" style="animation-delay:{-i * 0.7}s">'
                 f'{block(CHECK_RIGHT, PIPE_ROW - 2, 2, 2, "#2DA44E")}</g>')

# Crops: a row that grows seed -> sprout -> flower, each at a different point.
crop_top = GRASS_ROW - len(FLOWER)
for index, col in enumerate(range(100, COLS - 10, 12)):
    delay = -(index * 1.3)
    parts.append(
        f'<g class="seed" style="animation-delay:{delay}s">{sprite_rects(SEED, col, crop_top)}</g>'
        f'<g class="sprout" style="animation-delay:{delay}s">{sprite_rects(SPROUT, col, crop_top)}</g>'
        f'<g class="flower" style="animation-delay:{delay}s">{sprite_rects(FLOWER, col, crop_top)}</g>'
    )

style = f"""
.cloud {{ animation: drift 40s linear infinite; }}
@keyframes drift {{ from {{ transform: translateX(-60px) }} to {{ transform: translateX(740px) }} }}
.led {{ animation: blink 1.2s step-end infinite; }}
@keyframes blink {{ 0% {{ opacity: 1 }} 50% {{ opacity: 0.15 }} }}
.raw {{ animation: pipe1 4s linear infinite; }}
@keyframes pipe1 {{ from {{ transform: translateX(0) }} to {{ transform: translateX({pipe1_len}px) }} }}
.bad {{ animation: reject 8s linear infinite; }}
@keyframes reject {{
  0%   {{ transform: translate(0, 0); opacity: 1 }}
  50%  {{ transform: translate({pipe1_len}px, 0); opacity: 1 }}
  60%  {{ transform: translate({pipe1_len}px, 20px); opacity: 0 }}
  100% {{ transform: translate({pipe1_len}px, 20px); opacity: 0 }}
}}
.clean {{ animation: pipe2 2.1s linear infinite; }}
@keyframes pipe2 {{ from {{ transform: translateX(0) }} to {{ transform: translateX({pipe2_len}px) }} }}
.seed, .sprout, .flower {{ animation-duration: 9s; animation-iteration-count: infinite; animation-timing-function: step-end; }}
.seed   {{ animation-name: seed; }}
.sprout {{ animation-name: sprout; }}
.flower {{ animation-name: flower; }}
@keyframes seed   {{ 0% {{ opacity: 1 }} 33.33% {{ opacity: 0 }} 100% {{ opacity: 0 }} }}
@keyframes sprout {{ 0% {{ opacity: 0 }} 33.33% {{ opacity: 1 }} 66.66% {{ opacity: 0 }} 100% {{ opacity: 0 }} }}
@keyframes flower {{ 0% {{ opacity: 0 }} 66.66% {{ opacity: 1 }} 100% {{ opacity: 1 }} }}
"""

width, height = COLS * PX, ROWS * PX
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
       f'viewBox="0 0 {width} {height}" shape-rendering="crispEdges" role="img" '
       f'aria-label="Pixel data pipeline: records leave a server, a bad record is dropped at a checkpoint, '
       f'and clean records flow into a row of growing crops">'
       f"<style>{style}</style>{''.join(parts)}</svg>\n")

out = Path(__file__).with_name("pixel_pipeline.svg")
out.write_text(svg, encoding="utf-8")
print(f"Wrote {out} ({len(svg):,} bytes)")
