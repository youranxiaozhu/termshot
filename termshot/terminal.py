"""Terminal window decoration rendering."""

from PIL import Image, ImageDraw, ImageFont
from .themes import Theme


def hex_to_rgb(hex_color: str) -> tuple:
    """Convert hex color to RGB tuple."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def draw_rounded_rect(draw: ImageDraw.Draw, xy: tuple, radius: int, fill: str):
    """Draw a rounded rectangle."""
    x1, y1, x2, y2 = xy
    draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
    draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
    draw.pieslice([x1, y1, x1 + 2 * radius, y1 + 2 * radius], 180, 270, fill=fill)
    draw.pieslice([x2 - 2 * radius, y1, x2, y1 + 2 * radius], 270, 360, fill=fill)
    draw.pieslice([x1, y2 - 2 * radius, x1 + 2 * radius, y2], 90, 180, fill=fill)
    draw.pieslice([x2 - 2 * radius, y2 - 2 * radius, x2, y2], 0, 90, fill=fill)


def render_terminal_frame(
    content_width: int,
    content_height: int,
    theme: Theme,
    title: str = "Terminal",
    padding: int = 20,
    corner_radius: int = 12,
    button_radius: int = 6,
) -> Image.Image:
    """Create a terminal window frame with title bar and buttons."""
    title_bar_height = 40
    total_width = content_width + padding * 2
    total_height = content_height + padding * 2 + title_bar_height

    img = Image.new('RGB', (total_width, total_height), hex_to_rgb(theme.background))
    draw = ImageDraw.Draw(img)

    # Draw window background with rounded corners
    draw_rounded_rect(
        draw,
        (0, 0, total_width - 1, total_height - 1),
        corner_radius,
        theme.background,
    )

    # Draw title bar
    title_bar_color = hex_to_rgb(theme.title_bar)
    draw.rectangle(
        [0, 0, total_width, title_bar_height],
        fill=title_bar_color,
    )

    # Draw traffic light buttons
    button_y = title_bar_height // 2
    button_colors = [
        (20, theme.button_close),
        (40, theme.button_minimize),
        (60, theme.button_maximize),
    ]

    for x_offset, color in button_colors:
        rgb = hex_to_rgb(color)
        draw.ellipse(
            [x_offset - button_radius, button_y - button_radius,
             x_offset + button_radius, button_y + button_radius],
            fill=rgb,
        )

    # Draw title text
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
    except (OSError, IOError):
        font = ImageFont.load_default()

    title_rgb = hex_to_rgb(theme.title_text)
    draw.text(
        (total_width // 2, button_y),
        title,
        fill=title_rgb,
        font=font,
        anchor="mm",
    )

    return img


def render_content_area(
    frame: Image.Image,
    lines: list,
    theme: Theme,
    padding: int = 20,
    title_bar_height: int = 40,
    font_size: int = 14,
    line_height: int = 20,
) -> Image.Image:
    """Render text content into the terminal frame."""
    draw = ImageDraw.Draw(frame)

    try:
        font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", font_size)
    except (OSError, IOError):
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Courier.ttc", font_size)
        except (OSError, IOError):
            font = ImageFont.load_default()

    y_offset = title_bar_height + padding
    x_offset = padding

    for line_text, color_name in lines:
        if color_name == "foreground":
            rgb = hex_to_rgb(theme.foreground)
        elif hasattr(theme, color_name):
            rgb = hex_to_rgb(getattr(theme, color_name))
        else:
            rgb = hex_to_rgb(theme.foreground)

        # Handle newlines
        parts = line_text.split('\n')
        for i, part in enumerate(parts):
            if i > 0:
                y_offset += line_height
            draw.text((x_offset, y_offset), part, fill=rgb, font=font)

        y_offset += line_height

    return frame


def add_shadow(
    image: Image.Image,
    offset: tuple = (4, 4),
    color: tuple = (0, 0, 0),
    opacity: int = 80,
) -> Image.Image:
    """Add a drop shadow effect to the image."""
    shadow = Image.new('RGBA', image.size, (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow)

    shadow_color = color + (opacity,)
    shadow_draw.rectangle(
        [offset[0], offset[1], image.width + offset[0], image.height + offset[1]],
        fill=shadow_color,
    )

    result = Image.new('RGBA', image.size, (0, 0, 0, 0))
    result.paste(shadow, (0, 0))
    result.paste(image, (0, 0), image.convert('RGBA'))

    return result
