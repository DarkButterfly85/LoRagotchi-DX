# T-Deck aquarium depth and 3D fish update

This update extends the T-Deck aquarium renderer only (`LILYGO_TDECK` + `LORAFISH_TDECK_PIXEL_ART`).

## Fish rendering

- Adds a four-frame, semi-realistic 3D fish sprite with a transparent 1-bit mask.
- Stores the fish as a greyscale shading map and applies the existing body and scale colour genes at render time.
- Uses the same 3D fish art at different sizes for fry, juvenile, adult and elder stages.
- Mirrors the sprite in the render buffer when the fish swims left.
- Uses a short frame interval for tail-fin animation; horizontal travel remains clock-based.

## Depth and motion

- Replaces the sharp triangular left/right turn with a cosine-eased path, retaining the existing full swim cycle period.
- Adds a gentle vertical drift through the open water column.
- Scales the fish with its vertical depth: smaller in the distance, larger nearer the viewer.
- Keeps the distant shoal behind the pet, the home/visitor fish in the middle layer, and animated kelp in the foreground.
- When home and visiting fish overlap, the farther visitor is drawn first so the home fish occludes it.

## Display support

- Adds a masked RGB565 bitmap method to `DisplayDriver` and a native ST7789 implementation.
- Keeps the existing 25 FPS T-Deck refresh target to avoid overloading the 40 MHz SPI panel transfer.
- Uses static working buffers; no per-frame heap allocation.

The update has passed the aquarium asset check and source-level checks. A full PlatformIO build and on-device test are still required before treating it as hardware-verified.
