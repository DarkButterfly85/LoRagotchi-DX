#pragma once

#ifndef LORAGOTCHI_WATER_EDITION
#define LORAGOTCHI_WATER_EDITION 0
#endif

#ifndef LORAGOTCHI_AIR_EDITION
#define LORAGOTCHI_AIR_EDITION 0
#endif
#ifndef LORAGOTCHI_LAND_EDITION
#define LORAGOTCHI_LAND_EDITION 0
#endif
#if (LORAGOTCHI_AIR_EDITION + LORAGOTCHI_WATER_EDITION + LORAGOTCHI_LAND_EDITION) > 1
#error Select one habitat edition
#endif
// DX-Pro: one firmware carrying the Water, Air and Land registries together; the owner picks the
// set, then the species, in the menu. It replaces the single-edition flags rather than adding to them.
#ifndef LORAGOTCHI_DXPRO
#define LORAGOTCHI_DXPRO 0
#endif
#if LORAGOTCHI_DXPRO && (LORAGOTCHI_AIR_EDITION || LORAGOTCHI_WATER_EDITION || LORAGOTCHI_LAND_EDITION)
#error LORAGOTCHI_DXPRO already includes every habitat set; do not combine it with an edition flag
#endif
#define LORAGOTCHI_SPECIES_EDITION (LORAGOTCHI_WATER_EDITION || LORAGOTCHI_AIR_EDITION || LORAGOTCHI_LAND_EDITION || LORAGOTCHI_DXPRO)
// Editions whose pets live on the ground or in the air: shared habitat motion model.
#define LORAGOTCHI_ANIMAL_EDITION (LORAGOTCHI_AIR_EDITION || LORAGOTCHI_LAND_EDITION || LORAGOTCHI_DXPRO)
// Builds that run the shared habitat motion (natural idle motion) for the home and visiting animal:
// Air, Land, DX-Pro and the standalone Water build. Plain DX (single legacy fish) keeps its patrol.
#define LORAGOTCHI_HABITAT_MOTION (LORAGOTCHI_ANIMAL_EDITION || LORAGOTCHI_WATER_EDITION)
// Which sprite sets and discovery markers a build carries (DX-Pro carries all of them).
#define LORAGOTCHI_HAS_AIR (LORAGOTCHI_AIR_EDITION || LORAGOTCHI_DXPRO)
#define LORAGOTCHI_HAS_LAND (LORAGOTCHI_LAND_EDITION || LORAGOTCHI_DXPRO)
// Sunflower (555) and Cactus (556): two rooted Land plants, offered by the boards that set
// LORAGOTCHI_PLANTS=1 (Mesh Pocket). They exist only in that board's Land build; with the flag
// unset, or in any other edition, the registry and every build stay exactly as before.
#ifndef LORAGOTCHI_PLANTS
#define LORAGOTCHI_PLANTS 0
#endif
#define LORAGOTCHI_HAS_PLANTS (LORAGOTCHI_PLANTS && LORAGOTCHI_LAND_EDITION)
// Pet Rock (557): a rooted Land creature for e-ink screens (googly eyes, a wobble now and then, a
// slow turn three times a day, eyes closed asleep), offered by the boards that set
// LORAGOTCHI_PET_ROCK=1 (Mesh Pocket). Its ID follows the plants, so it needs LORAGOTCHI_PLANTS too;
// with the flag unset the registry and every build stay exactly as before.
#ifndef LORAGOTCHI_PET_ROCK
#define LORAGOTCHI_PET_ROCK 0
#endif
#define LORAGOTCHI_HAS_PET_ROCK (LORAGOTCHI_PET_ROCK && LORAGOTCHI_HAS_PLANTS)
#if LORAGOTCHI_PET_ROCK && LORAGOTCHI_LAND_EDITION && !LORAGOTCHI_HAS_PLANTS
#error LORAGOTCHI_PET_ROCK needs LORAGOTCHI_PLANTS (the Pet Rock ID follows the plants)
#endif

// Product source candidate, separate from MeshCore FIRMWARE_VERSION.
// No GitHub release or hardware acceptance is implied.
#ifndef LORAGOTCHI_PRODUCT_VERSION
#define LORAGOTCHI_PRODUCT_VERSION "v1.2.0"
#endif

#if LORAGOTCHI_DXPRO
#define LORAGOTCHI_EDITION_NAME "DX-PRO"
#elif LORAGOTCHI_LAND_EDITION
#define LORAGOTCHI_EDITION_NAME "LAND"
#elif LORAGOTCHI_AIR_EDITION
#define LORAGOTCHI_EDITION_NAME "AIR"
#elif LORAGOTCHI_WATER_EDITION
#define LORAGOTCHI_EDITION_NAME "WATER"
#else
#define LORAGOTCHI_EDITION_NAME "DX"
#endif
