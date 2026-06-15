"""
Slide 11 has two overlapping images:
  - Pipeline (full width 12.52, top=0.82, h=4.73): the React→Chat→Kafka horizontal flow
  - Sequence diagram (right 6.65,2.50, 6.26x4.46): UML sequence
They overlap because pipeline spans full width.
Rearrange:
  - Pipeline: keep top, shrink height
  - Bullets: bottom-left
  - Sequence: bottom-right, smaller, keep aspect ratio
"""
from pptx import Presentation
from pptx.util import Emu

SRC = "diploma_presentation_final_14_with_ui_20260506_143725.pptx"

def to_emu(v):
    return Emu(int(v * 914400))

p = Presentation(SRC)
slide = p.slides[10]  # slide 11

pipeline = slide.shapes[3]   # full-width pipeline
bullets  = slide.shapes[4]   # bullet text
sequence = slide.shapes[5]   # sequence diagram

# Pipeline: top of content area, height 3.00
pipeline.left = to_emu(0.39)
pipeline.top = to_emu(1.45)
pipeline.width = to_emu(12.52)
pipeline.height = to_emu(3.00)

# Bullets: bottom-left
bullets.left = to_emu(0.39)
bullets.top = to_emu(4.65)
bullets.width = to_emu(5.80)
bullets.height = to_emu(2.70)

# Sequence: bottom-right; original aspect 6.26/4.46 = 1.40 (w/h)
# Available bottom-right: x 6.40..12.93 (w=6.53), y 4.65..7.40 (h=2.75)
# Height-constrained: h=2.75, w=2.75*1.40=3.85
h_new = 2.75
w_new = h_new * (6.26 / 4.46)
sequence.left = to_emu(12.93 - w_new)  # right-aligned
sequence.top = to_emu(4.65)
sequence.width = to_emu(w_new)
sequence.height = to_emu(h_new)

# Verify
for name, sh in [("pipeline", pipeline), ("bullets", bullets), ("sequence", sequence)]:
    l = sh.left/914400; t = sh.top/914400; w = sh.width/914400; h = sh.height/914400
    print(f"{name}: pos=({l:.2f},{t:.2f}) size=({w:.2f}x{h:.2f}) end=({l+w:.2f},{t+h:.2f})")

p.save(SRC)
print(f"\nSaved: {SRC}")
