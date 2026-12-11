# heart.py — Terminal me dhadakta hua ASCII Heart
# Ye code website par milta hai — copy karke koi bhi chala sakta hai.
#
# FILE KA NAAM:  heart.py   (isi naam se save karo, naam mat badalna)
# Chalane ka tarika:
#   python heart.py
# Band karne ke liye:  Ctrl + C
# (Kuch install nahi karna — sirf Python chahiye)

import math
import os
import time

RAMP = " .·:;+x?%$#@"        # halka -> ghana akshar
WORDS = ["T'estimo", "Ti amo", "Je t'aime", "Te amo",
         "Ich liebe dich", "Aishiteru", "Saranghae",
         "Mujhe tumse mohabbat hai", "I love you"]
BPM = 72                      # dil ki dhadkan (beats per minute)

def heart_row(y, scale, t):
    line = []
    x = -1.45
    while x <= 1.45:
        v = (x*x + y*y - 1) ** 3 - x*x * y**3   # dil wala formula
        if v <= 0:
            r = math.hypot(x, y - 0.12)
            b = 1.08 - r * 0.62 + 0.10 * math.sin(t * 2.6 + x * 7 + y * 5)
            b = max(0.04, min(1.0, b))
            line.append(RAMP[min(len(RAMP) - 1, int(b * len(RAMP)))])
        else:
            line.append(" ")
        x += 0.045 / scale
    return "".join(line)

def main():
    start = time.time()
    try:
        while True:
            t = time.time() - start
            period = 60 / BPM
            p = (t % period) / period
            pulse = (1 + 0.05 * math.exp(-((p - 0.10) ** 2) / 0.0035)
                     + 0.03 * math.exp(-((p - 0.30) ** 2) / 0.005))
            os.system("cls" if os.name == "nt" else "clear")
            y = 1.35
            while y >= -1.25:
                print(heart_row(y / pulse, pulse, t))
                y -= 0.085 / pulse
            shown = min(len(WORDS), int(t // 2.1) + 1)
            print()
            print("   " + "   ·   ".join(WORDS[:shown]))
            print("   t %.2fs    bpm %d    scene love" % (t, BPM))
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("\nDil ruk gaya. Phir milenge!")

if __name__ == "__main__":
    main()
