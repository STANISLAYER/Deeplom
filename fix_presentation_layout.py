"""
Fix layout issues in the existing presentation in-place.
Issues:
  - Slide 2: title text box off-screen top (y=-0.23)
  - Slide 3: bullet text overflows bottom (ends y=8.43)
  - Slide 7: architecture image overflows top+bottom (-0.95 to 8.18), caption off right edge
  - Slide 11: secondary image overflows bottom (ends y=8.04)
"""
from pptx import Presentation
from pptx.util import Inches, Emu

SRC = "diploma_presentation_final_14_with_ui_20260506_143725.pptx"

def inches_to_emu(v):
    return Emu(int(v * 914400))

p = Presentation(SRC)
sw_in = p.slide_width / 914400
sh_in = p.slide_height / 914400
print(f"Slide size: {sw_in:.2f} x {sh_in:.2f} in")

# --- Slide 2 (index 1): move title down ---
slide2 = p.slides[1]
title = slide2.shapes[0]
print(f"Slide 2 title before: top={title.top/914400:.2f}, height={title.height/914400:.2f}")
title.top = inches_to_emu(0.40)
title.left = inches_to_emu(0.47)
title.width = inches_to_emu(11.81)
title.height = inches_to_emu(0.90)
print(f"Slide 2 title after:  top={title.top/914400:.2f}, height={title.height/914400:.2f}")

# Body text on slide 2: starts at y=2.40 — move up a bit closer to title
body2 = slide2.shapes[1]
body2.top = inches_to_emu(1.50)
body2.height = inches_to_emu(5.70)
# Image on slide 2 is fine: (7.56, 1.26, 5.77x5.77) ends at (13.33, 7.03)

# --- Slide 3 (index 2): shrink image, move bullets up ---
slide3 = p.slides[2]
img3 = slide3.shapes[4]  # the PIC
bullets3 = slide3.shapes[5]  # the bullet text
print(f"Slide 3 image before: top={img3.top/914400:.2f}, height={img3.height/914400:.2f}")
# Image: keep top=1.57, shrink height to 4.10 → ends at 5.67
img3.height = inches_to_emu(4.10)
# Maintain aspect roughly: width was 12.52 for height 5.16 → new width = 12.52 * 4.10/5.16 = 9.95
new_w = 12.52 * 4.10 / 5.16
img3.width = inches_to_emu(new_w)
img3.left = inches_to_emu((sw_in - new_w) / 2)
print(f"Slide 3 image after:  top={img3.top/914400:.2f}, w={img3.width/914400:.2f}, h={img3.height/914400:.2f}")
# Bullets: move up so they fit
bullets3.top = inches_to_emu(5.80)
bullets3.height = inches_to_emu(1.60)
print(f"Slide 3 bullets after: top={bullets3.top/914400:.2f}, h={bullets3.height/914400:.2f}")

# --- Slide 7 (index 6): fit huge architecture image ---
slide7 = p.slides[6]
img7 = slide7.shapes[3]
cap7 = slide7.shapes[4]
print(f"Slide 7 image before: pos=({img7.left/914400:.2f},{img7.top/914400:.2f}) size=({img7.width/914400:.2f}x{img7.height/914400:.2f})")
# Image aspect: 12.68/9.12 = 1.39 (wider than tall)
# Available area below title (~1.4) to before caption: y from 1.45 to 6.95 → height 5.50
# Height-constrained: h=5.40, w=5.40*1.39=7.51
h7 = 5.40
w7 = h7 * (12.68 / 9.12)
img7.height = inches_to_emu(h7)
img7.width = inches_to_emu(w7)
img7.top = inches_to_emu(1.45)
img7.left = inches_to_emu((sw_in - w7) / 2)
print(f"Slide 7 image after:  pos=({img7.left/914400:.2f},{img7.top/914400:.2f}) size=({img7.width/914400:.2f}x{img7.height/914400:.2f})")
# Caption: place below image, fit width
cap7.left = inches_to_emu(0.47)
cap7.top = inches_to_emu(6.95)
cap7.width = inches_to_emu(12.40)
cap7.height = inches_to_emu(0.50)
print(f"Slide 7 caption after: pos=({cap7.left/914400:.2f},{cap7.top/914400:.2f}) size=({cap7.width/914400:.2f}x{cap7.height/914400:.2f})")

# --- Slide 11 (index 10): move image up so it fits ---
slide11 = p.slides[10]
img11 = slide11.shapes[5]
print(f"Slide 11 img before: pos=({img11.left/914400:.2f},{img11.top/914400:.2f}) size=({img11.width/914400:.2f}x{img11.height/914400:.2f})")
# Keep size 6.26x4.46. Move top up to 2.50 → ends at 6.96
img11.top = inches_to_emu(2.50)
# Keep left=6.65 (next to text on the left)
print(f"Slide 11 img after:  pos=({img11.left/914400:.2f},{img11.top/914400:.2f}) size=({img11.width/914400:.2f}x{img11.height/914400:.2f})")

# Save in place
p.save(SRC)
print(f"\nSaved: {SRC}")
