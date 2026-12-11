# ascii_portrait.py — Photo se ASCII Portrait banane wala code
# Ye code website par khud-ba-khud banta hai — copy karke koi bhi chala sakta hai.
#
# FILE KE NAAM:
#   - Is code ko isi naam se save karo:  ascii_portrait.py
#   - Photo ki file ka naam kuch bhi chalega (jaise meri-photo.jpg),
#     bas photo aur ye code EK HI FOLDER me hone chahiye.
#   - Taiyaar hone wali file ka naam hoga:  ascii_portrait.png
#
# Chalane ka tarika:
#   pip install pillow
#   python ascii_portrait.py meri-photo.jpg

import sys
from PIL import Image, ImageDraw, ImageFont

RAMP = " .·:;+*x%#@"          # andhera -> roshni (website wala hi tarika)
CELL = 7                        # akshar ka size (website ki Detail setting)
COLOR = False            # True = photo ke rang, False = safed-kaala
NAAM = "AJEET"                # neeche chhapa naam

def load_font(size):
    for name in ("DejaVuSansMono-Bold.ttf", "consola.ttf", "Courier New"):
        try:
            return ImageFont.truetype(name, size)
        except Exception:
            pass
    return ImageFont.load_default()

def main():
    if len(sys.argv) < 2:
        print("Pehle photo ka naam do:  python ascii_portrait.py photo.jpg")
        return
    img = Image.open(sys.argv[1]).convert("RGB")
    gw = 110
    gh = int(gw * img.height / img.width * (CELL / (CELL * 1.9)))
    small = img.resize((gw, max(2, gh)))
    px = small.load()
    W, H = gw * CELL, int(gh * CELL * 1.9) + (90 if NAAM else 20)
    out = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(out)
    font = load_font(int(CELL * 1.55))
    for gy in range(gh):
        for gx in range(gw):
            r, g, b = px[gx, gy]
            bright = (0.299 * r + 0.587 * g + 0.114 * b) / 255
            ch = RAMP[min(len(RAMP) - 1, int(bright * len(RAMP)))]
            if ch == " ":
                continue
            if COLOR:
                d.text((gx * CELL, gy * CELL * 1.9), ch, font=font, fill=(r, g, b))
            else:
                v = int(120 + bright * 135)
                d.text((gx * CELL, gy * CELL * 1.9), ch, font=font, fill=(v, v, v))
    if NAAM:
        nf = load_font(44)
        d.text((W // 2, H - 48), NAAM, font=nf, fill=(255, 255, 255), anchor="mm")
    out.save("ascii_portrait.png")
    print("Taiyaar!  ascii_portrait.png ban gayi.")

if __name__ == "__main__":
    main()
