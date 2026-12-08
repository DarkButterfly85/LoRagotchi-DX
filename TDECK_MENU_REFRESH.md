# T-Deck menu refresh
Based on Shimmer HUD. T-Deck-only menu cards, 24px list pitch, selected accent, larger text on primary lists, footer and value picker. Existing navigation retained (no new direct row hit-testing).
Explicit MeshCore node-name changes (BLE command and CLI) now write and verify a dedicated NVS key lfgmesh/name before reporting success. Boot loads it after SPIFFS preferences. Set the name once again after flashing; existing names without the key still load from SPIFFS. Factory erase clears the NVS key. Pet name is separate.
Host menu/navigation and T-Deck touch/asset checks passed; firmware compilation and NVS power-cycle verification require hardware.
