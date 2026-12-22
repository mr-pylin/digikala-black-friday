"""
Generates a stylized "DIGIKALA" banner image.

The banner consists of:
    * A black background.
    * Bold white text rendered as a binary mask.
    * Segmented horizontal red strips clipped to the text.
    * Segmented vertical grey strips clipped to the background.
    * Randomly placed arc symbols.

Note on the arc symbols:
    These are intentionally drawn in WHITE (not black) and
    inverted (drawn as an upside-down arc, i.e. a "frown" rather than a
    "smile").
"""

import random

from PIL import Image, ImageChops, ImageDraw, ImageFont


# --------------------------------------------------
# Configuration
# --------------------------------------------------

RANDOM_SEED = 42

HEIGHT = 480
TEXT = "DIGIKALA"

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 37, 69)          # #C82545
GREY = (128, 128, 128)

STRIP_WIDTH = 4
FONT_SIZE = 390
PADDING_X = 35

FONT_PATH = "C:/Windows/Fonts/arialbd.ttf"
OUTPUT_PATH = "./assets/banner2.png"

# Strip segment configuration
SEGMENT_PROBABILITY = 0.6
SEGMENT_LENGTH_RANGE = (3, 12)
SEGMENT_GAP_RANGE = (2, 5)

# Smile symbol configuration
SYMBOL_WIDTH = 36
SYMBOL_HEIGHT = 24
SYMBOL_COUNT = 26
SYMBOL_LINE_WIDTH = 7


# --------------------------------------------------
# Helpers
# --------------------------------------------------

def binary_threshold(value: int, threshold: int = 128) -> int:
    """Convert a grayscale pixel value to a strict binary (0 or 255) value."""
    return 255 if value >= threshold else 0


def draw_segmented_strips(mask, width, height, horizontal=True):
    """
    Populate ``mask`` with randomly sized, randomly spaced strip segments.

    When ``horizontal`` is True, strips run horizontally and advance along
    the Y axis; otherwise they run vertically and advance along the X axis.
    All coordinates are aligned to a grid of ``STRIP_WIDTH`` units.
    """
    draw = ImageDraw.Draw(mask)
    grid_step = STRIP_WIDTH * 2

    primary_end = height if horizontal else width
    secondary_end = width if horizontal else height

    for primary in range(0, primary_end, grid_step):
        secondary = 0

        while secondary < secondary_end:
            if random.random() < SEGMENT_PROBABILITY:
                segment_length = (
                    random.randint(*SEGMENT_LENGTH_RANGE) * STRIP_WIDTH
                )

                if horizontal:
                    start = (secondary, primary)
                    end = (
                        min(secondary + segment_length - 1, width - 1),
                        primary + STRIP_WIDTH - 1,
                    )
                else:
                    start = (primary, secondary)
                    end = (
                        primary + STRIP_WIDTH - 1,
                        min(secondary + segment_length - 1, height - 1),
                    )

                draw.rectangle((*start, *end), fill=255)

            secondary += random.randint(*SEGMENT_GAP_RANGE) * STRIP_WIDTH


# --------------------------------------------------
# 1. Initialise dimensions
# --------------------------------------------------

random.seed(RANDOM_SEED)

font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

bbox = font.getbbox(TEXT)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]

WIDTH = text_width + 2 * PADDING_X

image = Image.new("RGB", (WIDTH, HEIGHT), BLACK)


# --------------------------------------------------
# 2. Build a binary mask for the text
# --------------------------------------------------

text_mask = Image.new("L", (WIDTH, HEIGHT), 0)
text_draw = ImageDraw.Draw(text_mask)

text_position = (
    PADDING_X - bbox[0],
    (HEIGHT - text_height) // 2 - bbox[1],
)

text_draw.text(
    text_position,
    TEXT,
    font=font,
    fill=255,
)

text_mask = text_mask.point(binary_threshold)
background_mask = ImageChops.invert(text_mask)


# --------------------------------------------------
# 3. Build segmented horizontal red strips (text only)
# --------------------------------------------------

horizontal_mask = Image.new("L", (WIDTH, HEIGHT), 0)
draw_segmented_strips(horizontal_mask, WIDTH, HEIGHT, horizontal=True)

red_mask = ImageChops.multiply(horizontal_mask, text_mask)


# --------------------------------------------------
# 4. Build segmented vertical grey strips (background only)
# --------------------------------------------------

vertical_mask = Image.new("L", (WIDTH, HEIGHT), 0)
draw_segmented_strips(vertical_mask, WIDTH, HEIGHT, horizontal=False)

grey_mask = ImageChops.multiply(vertical_mask, background_mask)


# --------------------------------------------------
# 5. Composite the strips onto the image
# --------------------------------------------------

canvas_box = (0, 0, WIDTH, HEIGHT)

image.paste(GREY, canvas_box, grey_mask)
image.paste(RED, canvas_box, red_mask)


# --------------------------------------------------
# 6. Scatter random smile symbols
# --------------------------------------------------

symbol_draw = ImageDraw.Draw(image)

for _ in range(SYMBOL_COUNT):
    x = random.randint(0, WIDTH - SYMBOL_WIDTH)
    y = random.randint(0, HEIGHT - SYMBOL_HEIGHT)

    symbol_draw.arc(
        (x, y, x + SYMBOL_WIDTH, y + SYMBOL_HEIGHT),
        start=180,
        end=0,
        fill=WHITE,
        width=SYMBOL_LINE_WIDTH,
    )


# --------------------------------------------------
# 7. Save output
# --------------------------------------------------

image.save(OUTPUT_PATH, format="PNG", optimize=True)

print(f"Saved:      {OUTPUT_PATH}")
print(f"Dimensions: {WIDTH} x {HEIGHT}")
print(f"Colors:     {len(image.getcolors(WIDTH * HEIGHT))}")
