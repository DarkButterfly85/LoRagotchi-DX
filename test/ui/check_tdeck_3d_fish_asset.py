from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
header = root / "examples/companion_radio/ui-new/LoRaFishTDeckFish3D.h"
text = header.read_text()
assert "WIDTH=48, HEIGHT=40, FRAME_COUNT=4, MASK_STRIDE=6" in text
for name, count in (("shade0", 48*40), ("shade1", 48*40), ("shade2", 48*40), ("shade3", 48*40),
                    ("mask0", 40*6), ("mask1", 40*6), ("mask2", 40*6), ("mask3", 40*6)):
    match = re.search(rf"{name}\[\] PROGMEM = \{{(.*?)\}};", text, re.S)
    assert match, f"missing {name}"
    values = re.findall(r"0x[0-9A-Fa-f]{2}", match.group(1))
    assert len(values) == count, f"{name}: expected {count}, got {len(values)}"

ui = (root / "examples/companion_radio/ui-new/UITask.cpp").read_text()
assert '#include "LoRaFishTDeckFish3D.h"' in ui
assert "drawRGBBitmapMasked" in ui
assert "cosf(phase*6.2831853f)" in ui
assert "drawWreckPlants(d)" in ui
assert "drawTDeckForegroundKelp" not in ui
assert "wreckSceneDepthAt(x-outW/2+dx,y-outH/2+dy)" in ui
print("PASS T-Deck 3D fish assets, four animation frames, masks and depth hooks")
