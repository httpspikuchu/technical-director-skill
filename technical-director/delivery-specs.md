# Export and delivery specs

Delivery is where technical mistakes become visible to clients. Get the spec right, explain each setting, and verify.

## The golden rule

**The spec comes from the destination.** The client's delivery document, the printer, the platform, the festival or the broadcaster always wins over general advice. Ask for it first. If there isn't one, recommend the safest standard for that destination and **verify current platform requirements**: they change often.

## What to define for any delivery

- **Destination** (print, web, social platform, broadcast, cinema, festival, game platform, event screen).
- **Dimensions / resolution and aspect ratio.**
- **Color space and profile.**
- **Format / codec / container**, and compression or quality settings.
- **Frame rate** (video and animation) and whether it matches the source.
- **Audio** (channels, sample rate, loudness target) for video.
- **Naming** and **packaging** (zip, folder structure, checksums for large deliveries).
- **Versions** (cutdowns, languages, aspect ratios, with/without subtitles).

## Print

- Ask the printer for their spec: color profile, bleed, safe area, resolution, accepted file type, spot colors, maximum ink coverage.
- Common practice: images at around 300 ppi at final size, bleed (often 3 mm, but verify), text and key elements inside the safe area, fonts embedded or outlined, a PDF standard for print (such as a PDF/X variant) when the printer accepts it.
- Convert to the printer's CMYK profile deliberately and check the result; bright RGB colors may shift.
- Check with a preflight tool and a printed proof for critical jobs.

## Screen and web

- sRGB for web images and most screens unless told otherwise.
- Export at the size it will be displayed (and at 2x for high-density screens when appropriate), in a modern efficient format when supported, with sensible compression.
- For UI assets, vector formats (SVG) where possible.

## Video for platforms and social

- Verify each platform's current recommended specs (aspect ratio, resolution, maximum duration and file size, codec).
- Common safe choice: H.264 or H.265 in an MP4 container, Rec.709, matching the source frame rate, AAC audio.
- Keep text and key elements inside the platform's safe zones (interfaces cover parts of the frame).
- Platforms normalize loudness; check their target or a common online target, and avoid clipping.

## Broadcast, cinema and festivals

- Always follow the broadcaster's or festival's technical delivery document.
- Broadcast often requires specific codecs, frame rates per region, legal levels and loudness standards (for example, EBU R128 in Europe, at −23 LUFS integrated; other regions use other standards: verify).
- Cinema typically uses DCP (Digital Cinema Package); recommend a specialist tool or provider if the user has never made one.
- Deliver a high-quality master (for example, a mezzanine codec such as ProRes or DNxHR) in addition to compressed versions, when the client accepts it.

## 3D, games and real-time

- Confirm the target engine or platform's requirements: file format (for example FBX, glTF or USD), units and scale, axis orientation, polygon and texture budgets, texture formats and sizes, naming conventions.
- Test the asset in the target engine before delivering.

## Before sending: the delivery checklist

1. Play or open the **exported file**, not the project, from start to end.
2. Check **specs** with a media inspector (resolution, frame rate, codec, color space, duration, loudness).
3. Check on the **target device** when possible (phone, TV, print proof).
4. Check **names, versions and packaging**.
5. Keep a **copy of exactly what was delivered**, with the date.

If you can run code, step 2 can be done with `scripts/inspect_file.py` (see [file-checks.md](file-checks.md)).

## Checklists by destination

Use the one that matches, check each line against the destination's own spec (values below are typical, not universal), and tell the user which lines pass, which fail, and which they must check themselves. Lines marked 🔍 can be checked with the inspection script.

**Print (flyer, poster, book, packaging)**
- [ ] Final trim size matches the order; bleed added on all sides (often 3 mm) 🔍
- [ ] Important content inside the safe margin (often 3–5 mm from trim)
- [ ] Color mode and profile the printer asked for; no RGB images left if they want CMYK
- [ ] Images at sufficient resolution at their placed size (often ≥ 300 ppi effective)
- [ ] Fonts embedded or outlined 🔍; no missing links
- [ ] Rich black for large areas, 100% K for small text; overprint checked in Output Preview
- [ ] Total ink within the printer's limit
- [ ] Exported with the PDF standard they asked for (often PDF/X-1a or PDF/X-4) 🔍

**Video for a client, festival or broadcast**
- [ ] Resolution, frame rate, scan and aspect ratio as specified 🔍
- [ ] Codec and container as specified (mezzanine such as ProRes/DNxHR, or the delivery codec) 🔍
- [ ] Color space and tags correct for the target (for example Rec.709) 🔍
- [ ] Audio: sample rate, channel layout, loudness and true peak to spec 🔍
- [ ] Head/tail (slate, black, bars/tone) and duration as specified
- [ ] Subtitles/captions in the requested format; legal and broadcast safe if required
- [ ] Watched the exported file start to end

**Social and streaming platforms**
- [ ] Aspect ratio and resolution for the placement (vertical, square, horizontal) 🔍
- [ ] Constant frame rate, standard rate 🔍
- [ ] Text and key action inside the platform's safe zones (UI covers edges)
- [ ] H.264/H.265 at a high bitrate in MP4 (platforms re-encode anyway) 🔍
- [ ] Loudness reasonable for mobile (platforms normalize differently) 🔍
- [ ] Upload quality options (such as "high quality upload") turned on in the app

**Podcast and audio**
- [ ] Integrated loudness and true peak for the main platforms (about −16 LUFS / −1 dBTP for Apple Podcasts; Spotify normalizes to about −14 LUFS) 🔍
- [ ] Sample rate and format the host accepts (often 44.1 or 48 kHz; MP3 or AAC for distribution) 🔍
- [ ] Mono or stereo as intended 🔍
- [ ] ID3 tags/artwork if the host uses them
- [ ] Listened on headphones and a phone speaker

**Web images and UI assets**
- [ ] Pixel sizes for 1× and 2× (or SVG for icons and logos) 🔍
- [ ] sRGB with profile embedded or converted 🔍
- [ ] Format: JPEG/WebP/AVIF for photos, PNG/WebP for transparency, SVG for vector 🔍
- [ ] File size within the site's budget 🔍
- [ ] Names follow the team's convention

**Game build**
- [ ] Built from a clean, committed version; version number set
- [ ] Development/debug options off for release
- [ ] Tested on the minimum target hardware, not only the dev machine
- [ ] Frame rate and memory within budget on that hardware (profiler)
- [ ] Platform/store requirements (icons, age rating, permissions, file size)
- [ ] Save/load, resolution changes and input devices tested

**3D printing**
- [ ] Real size in mm checked 🔍
- [ ] Watertight mesh, no non-manifold edges 🔍
- [ ] Minimum wall thickness for the process and material
- [ ] Orientation and supports reviewed in the slicer preview
- [ ] Printer and material profile from the manufacturer

**3D/real-time asset handoff**
- [ ] Scale and up-axis match the destination (for example 1 unit = 1 m, Y-up or Z-up)
- [ ] Transforms applied, pivot where it should be
- [ ] Polycount and texture sizes within budget
- [ ] Textures named and packed as agreed (and in the right color space: color maps sRGB, data maps linear)
- [ ] Opens correctly in the destination app (test import)
