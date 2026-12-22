# LoRagotchi Land — early scaffold (draft art)

A habitat edition mirroring Water and Air. **Not a released or hardware-tested
firmware; sprite art is first-pass procedural placeholder art.** Only land_* /
LORAGOTCHI_LAND_EDITION=1 select Land. Defining more than one habitat flag is a
build error. Breeding stays same-species-only.

## Registry

Land owns **512..554**, permanently, in the owner's list order (Water 0..14 and
Air 256..273 are unchanged; everything else stays reserved/opaque). The
owner's brief said 34 animals, but its list contains 39 (28 land, 5
amphibious, 6 mythic); all 39 were registered, and Wolf, Fox, Bear and Kitsune were appended as 551..554 (43 in total). Unshipped IDs can be trimmed
before any release.

Two Land plants follow the animals: **555 Sunflower** and **556 Cactus**. They exist
only in Land builds that set `LORAGOTCHI_PLANTS=1` (today the Mesh Pocket Land build,
`land_heltec_mesh_pocket_ble`); every other build leaves 555 and 556 unknown, as before.

After the plants comes **557 Pet Rock**, a creature for e-ink screens. It exists only in
Land builds that set `LORAGOTCHI_PET_ROCK=1` as well as the plants (the Mesh Pocket
Land build again); every other build leaves 557 unknown.

| IDs | Species |
|---|---|
| 512-539 | Dog, Cat, Horse, Cow, Elephant, Pig, Ram, Sheep, Goat, Giraffe, Kangaroo, Llama, Deer, Mouse, Hamster, Rabbit, Hedgehog, Koala, Panda, Sloth, Otter, Skunk, Badger, Hippo, Rhino, Camel, Bactrian camel, Bison |
| 540-544 | Frog, Crocodile, Lizard, Turtle, Snake |
| 545-550 | Unicorn, Dragon, Griffin, Phoenix, Sauropod, T-Rex |
| 551-554 | Wolf, Fox, Bear, Kitsune (added later, appended; no ID was renumbered) |
| 555-556 | Sunflower, Cactus (Land plants; `LORAGOTCHI_PLANTS` builds only) |
| 557 | Pet Rock (e-ink; `LORAGOTCHI_PET_ROCK` builds only) |

(IDs are consecutive in the order shown: Dog=512 ... TRex=550, Wolf=551 ... Kitsune=554.) The
docs/number_allocations.md table covers MeshCore group data types, not species IDs.

## Behaviour

- **Gate:** editionKnown accepts Land IDs only in Land builds; Water/Air builds
  are unchanged and never draw a Land ID.
- **Wire:** the species extension is unchanged. A Land build answers a visit
  request with ACK "...|S1|L1"; a Land pet is only sent with its real ID to a
  peer that advertised L1, otherwise it visits as the legacy fish (same
  fallback as Air without A1). Water/Air peers still parse the ACK as an S1 ACK.
- **Motion:** shares the Air habitat model; most species walk, reptiles/amphibians
  crawl, Dragon/Griffin/Phoenix fly. The plants are rooted: they stand in one place
  (a visiting plant stands to the right of the home pet), are fed and sleep where they
  stand, and their two frames swap on the clock (the sunflower sways, the cactus wiggles
  its arms). Plant stage names: SEEDLING, then BUD (Sunflower) or JUVENILE (Cactus),
  ADULT, ELDER. The Pet Rock is rooted the same way. Its googly pupils hang to the
  bottom; about every 100 seconds it wobbles (leans one way and back while the pupils
  swing), and the home rock turns slowly round once at a quarter, half and three
  quarters of the way from its Wake hour to its Sleep hour (a turn missed while it is
  off screen plays the next time it is shown awake). Asleep, its eyes are closed. Stage
  names: PEBBLE, STONE, ADULT, ELDER.
- **Sniff (pilot):** 33 Land walkers (all Walk animals except Koala and Sloth, including Wolf, Fox, Bear and Kitsune) sometimes slow to
  30% speed with the nose down for 1.2-2.4 s during a walk, then walk on. The head-down picture is
  drawn by shearing the head columns of the normal frame (table `sniffTable` in LoRaFishSpecies.h),
  so it adds **no** art bytes. It is also shown on e-ink (different frames, not more frames; no
  sparkle). Presentation only: no save-file or radio change.
- **Art:** tools/land/generate_sprites.py writes ui-new/LoRaFishLandArt.h
  (2 frames x 192 bytes per species; no fixed size cap, a static_assert only checks one mask per roster entry). All sprites are draft.
  The plants have their own art, ui-new/LoRaFishPlantArt.h: a separate picture for each
  stage at that stage's size (20x15, 26x19, then 32x24), two frames each.
  The Pet Rock's body is ui-new/LoRaFishRockArt.h (each stage at 24 turn angles, one
  4-bit part code per pixel); its lean, eyes, lids and the elder's moss blades are
  worked out at draw time (ui-new/LoRaFishRock.h).
- **Discovery:** the Land animal emoji (except Phoenix, which has no single
  emoji) are discovery hints in Land builds only; shown as [L] on small displays.
  Exact accepted Land markers (41, as in `isLandMarker` in ui-new/LoRaFishText.h):
  **🐕 🐈 🐎 🐄 🐘 🐖 🐏 🐑 🐐 🦒 🦘 🦙 🦌 🐁 🐹 🐇 🦔 🐨 🐼 🦥 🦦 🦨 🦡 🦛 🦏 🐪 🐫 🦬
  🐸 🐊 🦎 🐢 🐍 🦄 🐉 🐲 🦕 🦖 🐺 🦊 🐻**. Both camels and both dragon emoji count;
  Kitsune shares the fox. Builds with the plants also count **🌻** (sunflower) and
  **🌵** (cactus), and builds with the Pet Rock count **🪨** (rock). The fish and Water markers (see WATER-EDITION.md) count in Land
  builds as well.
- **Plants on the wire:** like the animals, a plant is sent with its own ID only to a
  peer that answered L1; a Land peer without the plants shows it as the legacy fish.
  The same holds for the Pet Rock on a Land peer without it.

## Targets

land_* aliases cover the same 16 boards as water_*/air_* and live in
variants/loragotchi_land/platformio.ini (picker); see BUILDING.md. The Mesh Pocket
(land_heltec_mesh_pocket_ble, variants/mesh_pocket/platformio.ini) carries the plants and
the Pet Rock, and starts a new pet on Sunflower (`LORAGOTCHI_SETUP_SPECIES=555`).
Checks: test/ui/check_land_registry.py, test/boards/check_edition_targets.py.
