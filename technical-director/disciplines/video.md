# Video

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

## Key concepts
- **Frame rate**: 24 (cinema look), 25 and 50 (PAL regions), 30 and 60 (NTSC regions; often 23.976/29.97/59.94 in practice). Decide it before shooting and keep it consistent; mixing rates causes stutter.
- **Shutter speed**: around double the frame rate (the 180° rule, e.g. 1/50 s at 25 fps) gives natural motion blur. Faster looks choppy, slower looks smeared.
- **Resolution and aspect ratio**: shoot at or above the delivery resolution; plan for vertical crops if needed.
- **Codecs**: capture codecs (heavy, high quality, sometimes RAW or log), editing codecs (intra-frame, easy to decode, e.g. ProRes or DNxHR) and delivery codecs (long-GOP, efficient, e.g. H.264/H.265). Long-GOP footage is harder to edit smoothly; that's why proxies exist.
- **Bit depth and chroma subsampling**: 10-bit and 4:2:2 hold up better in grading than 8-bit 4:2:0.
- **Log and LUTs**: log profiles keep more dynamic range but look flat; a conversion LUT or color transform brings them to a display standard (e.g. Rec.709). A LUT is a conversion, not a grade.
- **Color spaces**: Rec.709 for HD/SDR delivery; Rec.2020 with PQ or HLG for HDR. Know which one the project is in.
- **Timecode and sync**: for multi-camera and separate audio.

## Standard workflow
1. Plan settings (frame rate, resolution, codec, color profile) for the delivery.
2. Ingest with backup and verification; keep camera originals untouched.
3. Create proxies if footage is heavy.
4. Sync audio, organize bins, edit (offline).
5. Lock picture.
6. Conform to originals (online), VFX and graphics.
7. Color correction, then grade.
8. Sound mix (see [audio.md](audio.md)).
9. Export master + delivery versions; QC.

## Common problems and fixes
- **Choppy playback in the editor**: long-GOP or high-resolution footage, slow storage or not enough GPU/RAM. Use proxies or optimized media, lower playback resolution, check storage speed.
- **Stutter in the export**: frame rate mismatch between footage, sequence and export, or a frame rate conversion. Match them.
- **Washed-out or shifted colors after export**: color management or player differences (some players display Rec.709 gamma differently), wrong color space tags, or full vs limited range mismatch. Compare in several players before changing the export.
- **Media offline**: moved or renamed files; relink, and use one project folder.
- **Audio out of sync**: variable frame rate footage (common from phones and screen recordings); convert to constant frame rate before editing.
- **Flicker under artificial light**: shutter speed vs the light's frequency (often related to the local mains frequency, 50 or 60 Hz); adjust shutter speed.
- **Banding in gradients after export**: low bitrate or 8-bit; increase bitrate, add slight grain.

## Performance
- Proxies or optimized media, fast storage (SSD) for media and cache, enough RAM, a GPU supported by the software, and cleaning render caches when they grow too big (after saving).

## Delivery
- See [../delivery-specs.md](../delivery-specs.md). Keep a high-quality master; make compressed versions from it.

## Program gotchas (verify for the user's version)
- **DaVinci Resolve free vs Studio**: some features are Studio-only (for example certain hardware encoding options, 10-bit hardware encoding, some GPU acceleration, higher resolutions and some effects). Before telling a free user how to enable something, check Blackmagic's current feature comparison and release notes. If it's Studio-only, say so plainly and give the free alternative (for example, software encoding). Some formats, such as Sony H.264 10-bit 4:2:2 Intra, may decode on the CPU even in Studio; separate "supported" from "hardware-accelerated" and suggest optimized media or proxies.
- **Resolve free output limit**: the free version limits project mastering and output to Ultra HD (3840×2160) or lower, per Blackmagic's readme; for unusual sizes (vertical UHD, DCI 4K) check the current readme and the exported file.
- **Resolve Film Look Creator** (Studio only): it has a Presets list and a separate Film Look list; don't mix their names. Switching an existing project to DaVinci YRGB Color Managed changes how current clips and grades look, so back up the project first.
- **Premiere Pro "Media Offline"**: relink with Link Media (Adobe's Spanish help uses *Vincular medios*, but it also mixes English labels, so give English names with the localized one in brackets as "per Adobe's help"). Ask whether they renamed/re-lettered the same drive or copied the media to a new one: the relink is the same, but a copy may be incomplete. Camera files often reuse names (C0001, GX010001…) across cards and days, so check the path, duration or timecode when relinking. Never rely on the name alone.
- **"Washed-out" exports on macOS**: some macOS players display Rec.709 video differently from editing software. Compare in several players before changing the export, and check the viewer and display color management settings in the user's version.
- **Phone and screen-recording footage drifting out of sync**: variable frame rate. Convert to constant frame rate before editing.

## Always verify
- Editing software menu names, export presets and hardware acceleration support for the user's version and OS.
- Camera settings menus (brand, model, firmware).
- Platform and broadcaster specs.
