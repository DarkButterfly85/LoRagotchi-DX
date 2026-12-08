# T-Deck 3D-style aquarium backdrop

The T-Deck colour build uses a 320x240 RGB565 background image to create the
underwater environment: deep teal water, surface light, distant reef, rocks,
seaweed, a sunken wooden ship and a treasure chest. The live LoRaFish pet,
visiting pets, bubbles, header and status UI are still drawn by the existing
runtime; the artwork is only the static scenery layer.

The original artwork is `assets/tdeck/aquarium_background_source.png`. The
firmware asset is `examples/companion_radio/ui-new/LoRaFishTDeckAquariumArt.h`.
To regenerate it after changing the source image, run:

```sh
python tools/tdeck/generate_aquarium_background.py
```

The generator centre-crops to 4:3, resizes to the native 320x240 T-Deck panel,
and converts to RGB565. The ST7789 display driver blits the bitmap directly to
the active canvas or panel. Other display targets retain their existing scenery.

The image is embedded in firmware flash (about 150 KiB of pixel data). It does
not allocate another framebuffer or change NVS, radio, touch or pet-save data.
