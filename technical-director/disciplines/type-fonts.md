# Type and fonts

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

## Key concepts
- **Font formats**: OTF and TTF for desktop use; WOFF2 for the web (compressed); variable fonts contain a range of weights or widths in one file.
- **Licensing**: desktop, web, app and broadcast use are often licensed separately. Embedding in PDFs or apps, and sending fonts to others, may be restricted. Check the license (EULA) before using or sharing a font.
- **OpenType features**: ligatures, alternates, small caps, old-style figures, language-specific forms; available only if the font includes them and the software supports them.
- **Kerning and tracking**: kerning adjusts specific letter pairs; tracking adjusts all spacing. Metric kerning uses the font's built-in pairs; optical kerning lets the software calculate it.
- **Character set and languages**: not every font includes every language's characters (accents, other scripts).
- **Hinting and rendering**: how fonts display at small sizes on screens.

## Type design workflow (technical side)
1. Sketches; digitize control characters first.
2. Draw outlines with clean curves (nodes at extremes, smooth connections).
3. Set metrics (sidebearings), then kerning.
4. Expand the character set, including diacritics for the target languages.
5. Add OpenType features if needed.
6. Test in real use; generate font files; prepare licensing.

## Common problems and fixes
- **Font missing on another computer or in a shared file**: not installed or not packaged; package fonts (if the license allows) or outline them for final print files.
- **Accented characters showing in a different font**: the font lacks those glyphs; choose a font with the needed character set.
- **Font doesn't appear in the app after installing**: font cache issues or installation scope (user vs system); restart the app, clear the font cache following the OS documentation.
- **Uneven spacing in headlines**: kerning; try optical kerning, then adjust pairs manually.
- **Web fonts look different from the design**: format, weight files not loaded, or font rendering differences; check the loaded files and weights.

## Delivery
- Web: WOFF2, only the weights and characters needed (subsetting if the license allows).
- Print: embedded in the PDF (if the license allows) or outlined.

## Program gotchas (verify for the user's version)
- **Font installed but not showing**: restart the app; check whether it was installed for the user or for all users (Windows); clear the font cache following the OS documentation.

## Always verify
- License terms for the specific font and use.
- Type design software menus and features for the user's version.
