import os
import sys
from PIL import Image, ImageDraw, ImageFont

def get_excel_column_name(n):
    """Convert number to Excel column name: 0 -> A, 1 -> B ... 26 -> AA"""
    name = ""
    while n >= 0:
        name = chr(ord('A') + n % 26) + name
        n = n // 26 - 1
    return name

def get_input_with_default(prompt, default_value, cast_type=int):
    user_input = input(f"{prompt} [Default: {default_value}]: ").strip()
    if not user_input:
        return default_value
    try:
        return cast_type(user_input)
    except ValueError:
        return default_value

def create_projection_grid():
    print("=== ProMapGrid Generator v3.1 ===")
    print("Select the pattern type to generate:")
    print("1. Color Blocks (Depth Rings) - For overall alignment and color check")
    print("2. Line Grid (Crosshatch)     - Standard pattern for geometric correction (warping)")
    print("3. Checkerboard               - For focus and contrast check")
    print("4. Circle Grid                - For aspect ratio (distortion) check")
    print("5. Circle + Subdivisions      - For detailed distortion correction (circle + fine grid)")

    pattern_type = get_input_with_default("Selection", 1)

    print("\n--- Image Settings ---")
    width = get_input_with_default("Width (px)", 1920)
    height = get_input_with_default("Height (px)", 1080)
    rows = get_input_with_default("Rows (vertical cells)", 10)
    cols = get_input_with_default("Columns (horizontal cells)", 10)

    # Auto-generate filename
    pattern_names = {
        1: "blocks", 
        2: "lines", 
        3: "checker", 
        4: "circles", 
        5: "subdiv"
    }
    p_name = pattern_names.get(pattern_type, "custom")
    default_filename = f"grid_{width}x{height}_{rows}x{cols}_{p_name}.png"
    
    filename = input(f"Save filename [Default: {default_filename}]: ").strip()
    if not filename:
        filename = default_filename
    if not filename.lower().endswith(".png"):
        filename += ".png"

    # --- Initialize drawing ---
    bg_color = "white"
    if pattern_type in [2, 4, 5]:
        bg_color = "black"
    
    image = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(image)

    cell_w = width / cols
    cell_h = height / rows

    # Font settings
    font_size = int(min(cell_w, cell_h) * 0.25)
    font = None
    font_candidates = [
        "arial.ttf", "Arial.ttf", 
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "C:\\Windows\\Fonts\\arial.ttf"
    ]
    for font_path in font_candidates:
        try:
            font = ImageFont.truetype(font_path, font_size)
            break
        except:
            continue
    if font is None:
        font = ImageFont.load_default()

    # Color list for color blocks
    block_colors = [
        (255, 85, 85), (85, 130, 255), (85, 255, 85), 
        (255, 170, 50), (255, 130, 255)
    ]

    print("\nGenerating image...")

    for r in range(rows):
        for c in range(cols):
            x0 = c * cell_w
            y0 = r * cell_h
            x1 = x0 + cell_w
            y1 = y0 + cell_h
            
            text_color = "black"

            # === Pattern drawing ===
            if pattern_type == 1: # Color Blocks
                depth = min(r, c, rows - 1 - r, cols - 1 - c)
                fill_color = block_colors[depth % len(block_colors)]
                draw.rectangle([x0, y0, x1, y1], fill=fill_color, outline="black", width=2)
                text_color = "black"

            elif pattern_type == 2: # Line Grid
                draw.rectangle([x0, y0, x1, y1], outline="white", width=2)
                text_color = "white"

            elif pattern_type == 3: # Checkerboard
                is_black_cell = (r + c) % 2 == 1
                fill_color = "black" if is_black_cell else "white"
                draw.rectangle([x0, y0, x1, y1], fill=fill_color)
                text_color = "white" if is_black_cell else "black"

            elif pattern_type == 4: # Circle Grid
                draw.rectangle([x0, y0, x1, y1], outline=(50, 50, 50), width=1)
                padding = min(cell_w, cell_h) * 0.05
                draw.ellipse([x0 + padding, y0 + padding, x1 - padding, y1 - padding], 
                             outline="white", width=3)
                text_color = "white"

            elif pattern_type == 5: # Circle + Subdivisions
                draw.rectangle([x0, y0, x1, y1], outline="white", width=2)
                sub_divs = 4 
                step_x = cell_w / sub_divs
                step_y = cell_h / sub_divs
                sub_color = (80, 80, 80)
                for i in range(1, sub_divs):
                    sx = x0 + i * step_x
                    draw.line([(sx, y0), (sx, y1)], fill=sub_color, width=1)
                    sy = y0 + i * step_y
                    draw.line([(x0, sy), (x1, sy)], fill=sub_color, width=1)

                padding = min(cell_w, cell_h) * 0.05
                draw.ellipse([x0 + padding, y0 + padding, x1 - padding, y1 - padding], 
                             outline="white", width=2)

                center_x = x0 + cell_w / 2
                center_y = y0 + cell_h / 2
                cross_color = (255, 50, 50)
                draw.line([(center_x, y0 + padding), (center_x, y1 - padding)], fill=cross_color, width=1)
                draw.line([(x0 + padding, center_y), (x1 - padding, center_y)], fill=cross_color, width=1)
                text_color = "white"

            # === Label drawing ===
            text = f"{get_excel_column_name(r)}{c}"
            
            if hasattr(draw, "textbbox"):
                bbox = draw.textbbox((0, 0), text, font=font)
                text_w = bbox[2] - bbox[0]
                text_h = bbox[3] - bbox[1]
            else:
                text_w, text_h = draw.textsize(text, font=font)

            text_x = x0 + (cell_w - text_w) / 2
            text_y = y0 + (cell_h - text_h) / 2

            outline_range = 1
            if pattern_type in [2, 4, 5]:
                 for ox in range(-outline_range, outline_range+1):
                    for oy in range(-outline_range, outline_range+1):
                         draw.text((text_x+ox, text_y+oy), text, fill="black", font=font)

            draw.text((text_x, text_y), text, fill=text_color, font=font)

    image.save(filename)
    print(f"Done! File saved: {filename}")
    print(f"Pattern: {p_name.upper()}, Size: {width}x{height}")

if __name__ == "__main__":
    create_projection_grid()