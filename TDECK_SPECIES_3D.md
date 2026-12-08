T-Deck species renderer update
- Water registry IDs and save/protocol formats unchanged.
- TropicalFish selects clownfish, goldfish or angelfish artwork by scales allele modulo 3; Blowfish uses puffer artwork. These are visual variants, not new selectable species.
- Other 13 water animals use shaded versions of their existing semantic silhouettes (two poses), not newly modeled 3D artwork.
- Existing stage/depth sizing, 25 FPS target and foreground effects retained. Tail frame clock no longer depends on x position. Hover animation clock respected.
- Generated assets occupy 161280 bytes of flash, no new framebuffer.
- Air, Land and other boards retain their existing renderer.
- Regenerate with Python/Pillow/NumPy/SciPy: python tools/water/generate_tdeck_species.py path/to/atlas.png
- Asset and touch regression scripts passed; PlatformIO/hardware build not performed.
