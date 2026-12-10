# Checking the user's real files

When the user shares a file (video, audio, image, PDF, STL/OBJ) and you can run code, inspect it instead of asking them to describe it. Facts from the file beat guesses.

## How

Run the script in this skill's `scripts/` folder (use its full path; it only reads the file, never changes it):

```
python3 scripts/inspect_file.py <file> [more files] [--loudness]
```

- Add `--loudness` for audio or video when level matters (podcast, platform delivery, "too quiet/too loud").
- It reports what's missing (for example, no ffprobe) instead of failing. If a tool is missing, say so and ask for the app's info panel or MediaInfo output instead.
- For many files, run it on a few representative ones first.

## What to look at

| File | Check | Typical finding |
|---|---|---|
| Video | codec, profile, bit depth, chroma (pix_fmt) | 10-bit 4:2:2 H.264/H.265 that the editor can't hardware-decode → proxies or optimized media |
| Video | avg vs nominal frame rate | phone footage with variable frame rate → audio drift; convert to constant frame rate |
| Video | color tags (range, primaries, transfer) | missing or mismatched tags explain "washed out" or "too contrasty" exports |
| Video | rotation, non-square pixels | footage that appears sideways or stretched |
| Audio | sample rate, channels | 44.1 vs 48 kHz mixes, mono vs stereo surprises |
| Audio | integrated LUFS, true peak | compare with the destination's target |
| Image | pixel size, ICC profile, mode | "300 dpi" requests: pixels decide print size; CMYK or no profile explains color shifts |
| PDF | TrimBox/BleedBox, output intent, fonts, image ppi and color | no bleed, not PDF/X, fonts not embedded, low-resolution or RGB images |
| STL/OBJ | bounding box in mm/m/in, open edges | model 1000× too small (meters vs mm), mesh not watertight |

## How to report it

- Start with the one or two findings that explain the problem, in plain words, then the fix. Don't paste the whole output.
- Say what the script can't check (ink coverage, overprint, visual quality) and point to the right tool (Acrobat Preflight, the app's own analysis).
- If the file itself looks fine, say so: the problem is then in the settings or the destination, and that narrows the search.

## Delivery check

Before a delivery, combine the script's output with the matching checklist in [delivery-specs.md](delivery-specs.md): "Your file is 1920×1080, 25 fps, H.264, −21.8 LUFS. The spec asks for −16 LUFS, so raise the level; everything else passes."

## Privacy

Only inspect files the user gave you, for the task they asked. Don't upload them anywhere.
