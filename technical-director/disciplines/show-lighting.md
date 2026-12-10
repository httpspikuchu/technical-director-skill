# Show and stage lighting (DMX)

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers lighting control for concerts, theater, events and installations: DMX, fixtures, consoles and network protocols.

## Key concepts
- **DMX512**: the standard control signal; one universe carries 512 channels. Each fixture uses a block of channels set by its mode and starts at its DMX address.
- **Fixture modes**: the same light can use different channel counts depending on mode; the console's patch must match the mode set on the fixture.
- **Network protocols**: Art-Net and sACN carry many DMX universes over Ethernet to nodes or fixtures.
- **Cabling**: daisy-chained runs, with a terminator at the end of long runs; split with proper DMX splitters, not Y-cables. Standard DMX cable is 5-pin XLR (3-pin is common on smaller fixtures); use DMX-rated cable, not microphone cable, for reliable runs.
- **Consoles and software**: grandMA3, ETC Eos family, ChamSys MagicQ, Obsidian Onyx, Avolites; free/low-cost options include QLC+ and the free software versions some console makers offer.
- **Programming**: patch, groups, palettes/presets, cues and cue lists, effects; timecode for synchronized shows.
- **Haze**: beams only show in the air with haze; check venue rules and fire detection.

## Standard workflow
1. Lighting plot: fixture positions, types, circuits, DMX universes and addresses.
2. Patch the console with the correct fixture profiles and modes.
3. Address fixtures to match the patch.
4. Focus and build palettes/presets.
5. Program cues; previsualize if possible (console visualizers, Capture, etc.).
6. Rehearse, update, and save show files in more than one place.

## Common problems and fixes
- **Fixture doesn't respond**: wrong address or mode, broken cable, chain interrupted by a dead fixture, wrong universe; check address/mode, swap cable, test with a DMX tester.
- **Fixtures flicker or act randomly**: missing terminator, poor or mic cable, run too long or too many devices on one line; terminate, use DMX cable, add a splitter.
- **Wrong channels move (pan does color)**: fixture mode doesn't match the console profile.
- **Art-Net/sACN nodes not seen**: IP addressing/subnet, wrong universe numbering (Art-Net and sACN count differently), network switch settings.
- **Show file won't load on another console/version**: console software versions must be compatible; export in a supported format and check release notes.

## Safety
- Rigging, overhead fixtures, electrical load and power distribution must be done by qualified people following local regulations; every hung fixture needs a safety cable. Never improvise rigging.
- Lasers, pyrotechnics and strobes have specific regulations and audience safety limits.

## Program gotchas (verify for the user's version)
- **Fixture profiles**: use the manufacturer's or console library's profile for the exact model and mode; a similar model is often wrong.
- **QLC+**: free and capable for small shows; needs a supported USB-DMX interface.
- **Universe numbering**: Art-Net starts at universe 0, sACN at 1; mismatches look like "nothing works".

## Always verify
- Fixture manuals for channel charts and modes.
- Console software version and release notes.
- Venue rules for haze, power and rigging.
