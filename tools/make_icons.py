"""Makes the icon files of the CoLearning Wiki site from the two logo drawings.

Run it only after changing tools/site/logo.svg or tools/site/logo-xmas.svg:
    python3 tools/make_icons.py
It needs the program rsvg-convert (turns an SVG drawing into a PNG picture) and the Python package Pillow.
The site build (tools/build_site.py) does not run this; it only copies the finished files.
"""
import io, os, subprocess
from PIL import Image

# ---------------------------------------------------------------- 1. Settings
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
LOGOS = {"logo.svg": ("favicon.ico", "icon-180.png"),            # drawing -> (browser tab icon, phone home-screen icon)
         "logo-xmas.svg": ("favicon-xmas.ico", "icon-xmas-180.png")}
TAB_SIZES = (16, 32, 48)        # picture sizes, in pixels, stored inside each .ico file
PHONE_SIZE = 180                # size of the phone home-screen icon
PHONE_SAMPLE = (0.5, 0.03)      # where the tile colour is read from the logo: half-way across, 3% down from the top

# ---------------------------------------------------------------- 2. Drawing to picture
def picture(svg_path, size):
    """Returns the drawing as a picture of size x size pixels with a see-through background."""
    png = subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), svg_path], check=True, capture_output=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGBA")

# ---------------------------------------------------------------- 3. Icon files
def main():
    for svg, (tab_icon, phone_icon) in LOGOS.items():
        src = os.path.join(SITE, svg)
        sizes = [picture(src, s) for s in TAB_SIZES]
        sizes[-1].save(os.path.join(SITE, tab_icon), format="ICO", sizes=[(s, s) for s in TAB_SIZES], append_images=sizes[:-1])
        logo = picture(src, PHONE_SIZE)
        tile_colour = logo.getpixel((int(PHONE_SIZE * PHONE_SAMPLE[0]), int(PHONE_SIZE * PHONE_SAMPLE[1])))
        card = Image.new("RGBA", (PHONE_SIZE, PHONE_SIZE), tile_colour)   # phones show no transparency and round the corners themselves,
        card.paste(logo, (0, 0), logo)                                    # so the tile colour fills the whole square
        card.convert("RGB").save(os.path.join(SITE, phone_icon))
        print(f"{svg} -> {tab_icon} {TAB_SIZES}, {phone_icon} {PHONE_SIZE}x{PHONE_SIZE}, tile colour read: {tile_colour}")

if __name__ == "__main__":
    main()
