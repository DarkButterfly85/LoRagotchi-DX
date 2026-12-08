# T-Deck aquarium visual effects

This update adds three lightweight animated layers to the T-Deck pixel-art aquarium:

- A four-fish distant shoal, moving at staggered speeds behind the pet and visiting fish.
- Sparse suspended particles drifting through the open water.
- Two small foreground kelp clusters with independently swaying stems, drawn over the fish to add depth.

The effects use existing RGB565 rectangle primitives and `millis()`-based motion. They allocate no heap memory, add no sprite assets, and are compiled only when both `LILYGO_TDECK` and `LORAFISH_TDECK_PIXEL_ART` are enabled. Other hardware targets and aquarium editions are unchanged.

The full aquarium background is still drawn by the existing renderer each frame; this change does not yet introduce dirty-rectangle rendering or alter the T-Deck refresh interval.
