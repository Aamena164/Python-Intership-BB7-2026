
from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageFont


# --------------------------------
# FONT SETTINGS
# --------------------------------

NAME_FONT = "C:/Windows/Fonts/ITCBLKAD.TTF"
COURSE_FONT = "C:/Windows/Fonts/ITCBLKAD.TTF"
DATE_FONT = "C:/Windows/Fonts/arial.ttf"


# --------------------------------
# FONT SIZES
# --------------------------------

NAME_SIZE = 45
COURSE_SIZE = 45
DATE_SIZE = 30

MIN_COURSE_SIZE = 18


# --------------------------------
# ART TEMPLATE COLOURS
# --------------------------------

NAME_COLOR = "#75405F"
COURSE_COLOR = "#76536D"
DATE_COLOR = "#A05C78"


# Other templates
DEFAULT_COLOR = "#26382F"


# --------------------------------
# TEMPLATE POSITIONS
# --------------------------------

TEMPLATE_POSITIONS = {

    "elegant.png": {
        "name": (0.50, 0.43),
        "course": (0.56, 0.54),
        "date": (0.59, 0.61)
    },

    "art.png": {
        "name": (0.46, 0.52),
        "course": (0.56, 0.65),
        "date": (0.30, 0.80)
    },

    "design.png": {
        "name": (0.52, 0.39),
        "course": (0.62, 0.59),
        "date": (0.28, 0.79)
    },

    "sport.png": {
        "name": (0.50, 0.40),
        "course": (0.58, 0.58),
        "date": (0.28, 0.78)
    }
}


# --------------------------------
# COURSE START POSITIONS
# --------------------------------
# These are temporary horizontal positions.
# Adjust each X value to place the course text
# exactly 2 pixels after its printed label.

COURSE_START_POSITIONS = {

    "elegant.png": 0.37,
    "art.png": 0.37,
    "design.png": 0.41,
    "sport.png": 0.41
}


# --------------------------------
# LOAD FONT
# --------------------------------

def get_font(font_path, size):

    if Path(font_path).exists():
        return ImageFont.truetype(font_path, size)

    return ImageFont.load_default()


# --------------------------------
# FIT COURSE TEXT
# --------------------------------

def get_fitted_course_font(draw, course, max_width):

    size = COURSE_SIZE

    while size > MIN_COURSE_SIZE:

        font = get_font(COURSE_FONT, size)

        text_width = draw.textlength(
            course,
            font=font
        )

        if text_width <= max_width:
            return font

        size -= 1

    return get_font(
        COURSE_FONT,
        MIN_COURSE_SIZE
    )


# --------------------------------
# CREATE CERTIFICATE IMAGE
# --------------------------------

def create_certificate_image(
    template_path,
    name,
    course,
    date
):

    image = Image.open(template_path).convert("RGB")

    draw = ImageDraw.Draw(image)

    width, height = image.size

    filename = Path(template_path).name.lower()

    positions = TEMPLATE_POSITIONS.get(
        filename,
        TEMPLATE_POSITIONS["elegant.png"]
    )

    # Choose colours according to template
    if filename == "art.png":

        name_color = NAME_COLOR
        course_color = COURSE_COLOR
        date_color = DATE_COLOR

    else:

        name_color = DEFAULT_COLOR
        course_color = DEFAULT_COLOR
        date_color = DEFAULT_COLOR

    # --------------------------------
    # NAME
    # --------------------------------

    if name:

        name_font = get_font(
            NAME_FONT,
            NAME_SIZE
        )

        x = int(width * positions["name"][0])
        y = int(height * positions["name"][1])

        draw.text(
            (x, y),
            name,
            font=name_font,
            fill=name_color,
            anchor="mm"
        )

    # --------------------------------
    # COURSE / ACTIVITY
    # --------------------------------

    if course:

        # Separate horizontal starting position
        # for every template
        start_x = int(
            width * COURSE_START_POSITIONS.get(
                filename,
                positions["course"][0]
            )
        )

        # Keep the original vertical position
        y = int(height * positions["course"][1])

        # Available space up to the right edge
        max_width = width - start_x - 30

        # Automatically reduce font size for long text
        course_font = get_fitted_course_font(
            draw,
            course,
            max_width
        )

        # Draw from left to right
        draw.text(
            (start_x, y),
            course,
            font=course_font,
            fill=course_color,
            anchor="lm"
        )

    # --------------------------------
    # DATE
    # --------------------------------

    if date:

        date_font = get_font(
            DATE_FONT,
            DATE_SIZE
        )

        x = int(width * positions["date"][0])
        y = int(height * positions["date"][1])

        draw.text(
            (x, y),
            date,
            font=date_font,
            fill=date_color,
            anchor="mm"
        )

        # Underline only Elegant and Sport
        if filename in ["elegant.png", "sport.png"]:

            text_width = draw.textlength(
                date,
                font=date_font
            )

            line_y = y + 15

            draw.line(
                (
                    x - text_width / 2,
                    line_y,
                    x + text_width / 2,
                    line_y
                ),
                fill=date_color,
                width=1
            )

    return image


# --------------------------------
# SAVE CERTIFICATE
# --------------------------------

def create_certificate(
    template_path,
    name,
    course,
    date,
    output_folder
):

    image = create_certificate_image(
        template_path,
        name,
        course,
        date
    )

    output_folder = Path(output_folder)

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    # Clean participant name
    safe_name = re.sub(
        r'[\\/:*?"<>|]',
        "",
        name
    ).strip()

    if not safe_name:
        safe_name = "Participant"

    # Clean course or competition name
    safe_course = re.sub(
        r'[\\/:*?"<>|]',
        "",
        course
    ).strip()

    if not safe_course:
        safe_course = "Course"

    template_name = Path(template_path).stem

    # Filename with participant and competition name
    filename = (
        f"{safe_name}_{safe_course}_"
        f"{template_name}_certificate.png"
    )

    output_path = output_folder / filename

    # Prevent overwriting duplicate files
    counter = 1

    while output_path.exists():

        filename = (
            f"{safe_name}_{safe_course}_"
            f"{template_name}_certificate_{counter}.png"
        )

        output_path = output_folder / filename

        counter += 1

    image.save(output_path)

    return output_path


