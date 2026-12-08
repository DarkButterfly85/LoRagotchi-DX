#!/usr/bin/env python3
"""Check the generated T-Deck RGB565 aquarium asset and its isolated render hook."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
header = root / "examples/companion_radio/ui-new/LoRaFishTDeckAquariumArt.h"
source = root / "examples/companion_radio/ui-new/UITask.cpp"
text = header.read_text()
pixels = re.findall(r"0x[0-9A-F]{4}", text)
assert len(pixels) == 320 * 240, f"expected 76800 pixels, got {len(pixels)}"
ui = source.read_text()
assert '#include "LoRaFishTDeckAquariumArt.h"' in ui
assert "drawShimmeringAquarium(d);" in ui
assert "d.drawRGBBitmap(0,y,strip,320,8);" in ui
assert "patch[y*p.w+x]=aquariumShimmer(" in ui
assert "#if defined(LORAFISH_TDECK_PIXEL_ART) && defined(LILYGO_TDECK)" in ui
assert "virtual void drawRGBBitmap" in (root / "src/helpers/ui/DisplayDriver.h").read_text()
assert "ST7789LCDDisplay::drawRGBBitmap" in (root / "src/helpers/ui/ST7789LCDDisplay.cpp").read_text()
print("PASS T-Deck aquarium asset: 320x240 RGB565 and isolated ST7789 render path")
