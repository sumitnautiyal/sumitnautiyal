"""Draw a small animated pixel scene (crops growing, a cloud drifting) as an SVG.

The scene is original pixel art. Each sprite is written as a grid of
characters below, one character per pixel, so it is easy to read and edit
by hand. The SVG uses only CSS animations, which GitHub shows when the file
is used as an image in a README. The sky is transparent, so the scene works
on both GitHub's light and dark themes.

Run:  python3 make_pixel_farm.py   (writes pixel_farm.svg next to this file)
"""
from pathlib import Path

PX = 4            # size of one "pixel" in SVG units
COLS = 180        # scene width in pixels  (180 * 4 = 720)
ROWS = 18         # scene height in pixels (18 * 4 = 72)

# Colour for each sprite character. "." means transparent.
PALETTE = {
    "G": "#5FA641",  # leaf green
    "D": "#3E7D2C",  # dark green (stem, grass tufts)
    "B": "#7A4A26",  # soil mound
    "Y": "#F2C94C",  # petal yellow
    "O": "#E0862F",  # flower centre
    "W": "#E8EEF5",  # cloud
    "L": "#B8C7D9",  # cloud shadow
    "S": "#F6D55C",  # sun
}

# Three growth stages of one crop, bottom-aligned, 5 pixels wide.
SEED = [
    ".....",
    ".....",
    ".....",
    ".....",
    ".....",
    "..D..",
    ".BBB.",
]
SPROUT = [
    ".....",
    ".....",
    ".....",
    "G...G",
    ".G.G.",
    "..D..",
    ".BBB.",
]
FLOWER = [
    ".YYY.",
    "YYOYY",
    ".YYY.",
    "G.D.G",
    ".GDG.",
    "..D..",
    ".BBB.",
]
CLOUD = [
    "...WWW.....",
    ".WWWWWWW...",
    "WWWWWWWWWWW",
    ".LLLLLLLLL.",
]
SUN = [
    ".SSS.",
    "SSSSS",
    "SSSSS",
    ".SSS.",
]


def sprite_rects(sprite, left, top):
    """Turn a character grid into SVG <rect> elements at (left, top) in pixels."""
    rects = []
    for row_index, line in enumerate(sprite):
        for col_index, char in enumerate(line):
            if char == ".":
                continue
            x = (left + col_index) * PX
            y = (top + row_index) * PX
            rects.append(f'<rect x="{x}" y="{y}" width="{PX}" height="{PX}" fill="{PALETTE[char]}"/>')
    return "".join(rects)


parts = []

# Ground: one row of grass with a darker tuft every few pixels, then soil.
for col in range(COLS):
    grass = "#3E7D2C" if col % 7 in (0, 3) else "#5FA641"
    parts.append(f'<rect x="{col * PX}" y="{14 * PX}" width="{PX}" height="{PX}" fill="{grass}"/>')
parts.append(f'<rect x="0" y="{15 * PX}" width="{COLS * PX}" height="{3 * PX}" fill="#8B5A2B"/>')
for col in range(2, COLS, 9):  # a few darker specks in the soil
    parts.append(f'<rect x="{col * PX}" y="{16 * PX}" width="{PX}" height="{PX}" fill="#6B4226"/>')

# Sun in the top-right corner.
parts.append(sprite_rects(SUN, COLS - 12, 1))

# Cloud that drifts across the whole scene.
parts.append(f'<g class="cloud">{sprite_rects(CLOUD, 0, 2)}</g>')

# A row of crops. Each crop has three stages shown one after another.
# Each crop starts at a different point in the cycle (negative delay),
# so the row does not grow all at once.
crop_columns = range(14, COLS - 14, 16)
for index, col in enumerate(crop_columns):
    delay = -(index * 1.3)
    top = 14 - len(FLOWER)  # bottom of the sprite sits on the grass row
    parts.append(
        f'<g class="seed" style="animation-delay:{delay}s">{sprite_rects(SEED, col, top)}</g>'
        f'<g class="sprout" style="animation-delay:{delay}s">{sprite_rects(SPROUT, col, top)}</g>'
        f'<g class="flower" style="animation-delay:{delay}s">{sprite_rects(FLOWER, col, top)}</g>'
    )

# One growth cycle takes 9 s: seed for 3 s, sprout for 3 s, flower for 3 s.
# "step-end" makes each stage switch instantly, like a sprite frame.
style = """
.seed, .sprout, .flower { animation-duration: 9s; animation-iteration-count: infinite; animation-timing-function: step-end; }
.seed   { animation-name: seed; }
.sprout { animation-name: sprout; }
.flower { animation-name: flower; }
@keyframes seed   { 0% { opacity: 1 } 33.33% { opacity: 0 } 100% { opacity: 0 } }
@keyframes sprout { 0% { opacity: 0 } 33.33% { opacity: 1 } 66.66% { opacity: 0 } 100% { opacity: 0 } }
@keyframes flower { 0% { opacity: 0 } 66.66% { opacity: 1 } 100% { opacity: 1 } }
.cloud { animation: drift 40s linear infinite; }
@keyframes drift { from { transform: translateX(-60px) } to { transform: translateX(740px) } }
"""

width = COLS * PX
height = ROWS * PX
svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
    f'viewBox="0 0 {width} {height}" shape-rendering="crispEdges" role="img" '
    f'aria-label="A row of pixel crops growing under a drifting cloud">'
    f"<style>{style}</style>{''.join(parts)}</svg>\n"
)

out_path = Path(__file__).with_name("pixel_farm.svg")
out_path.write_text(svg, encoding="utf-8")
print(f"Wrote {out_path} ({len(svg):,} bytes)")
