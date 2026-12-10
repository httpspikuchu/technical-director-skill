# Graphic design and print

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers identity files, packaging, editorial layout and prepress.

## Key concepts
- **Vector vs raster**: logos, type and illustrations that must scale go in vector; photos are raster. Raster resolution is measured at final size (ppi).
- **Color modes**: RGB for screens, CMYK for process printing, spot colors (e.g. Pantone) for exact brand colors or special inks. Converting between them changes colors; bright RGB colors may not exist in CMYK.
- **ICC profiles**: describe how a device reproduces color. The printer's profile defines the conversion and how the print will look.
- **Total ink coverage**: printers limit the sum of CMYK percentages; too much ink causes drying and smearing problems. Rich black for large areas, plain black (K only) for small text.
- **Overprint and knockout**: whether an ink prints over another or leaves a gap; wrong settings make elements disappear or change color.
- **Bleed, trim and safe area**: background elements extend past the trim; important content stays inside the safe area.
- **Paragraph and character styles, master pages and grids** (editorial): consistency and fast global changes.
- **Dielines** (packaging): the cut and fold structure, on its own layer, usually as a spot color the printer defines, never printed.

## Standard workflow (print)
1. Get the printer's spec first (profile, bleed, PDF standard, format, finishing).
2. Set up the document at the final size with bleed, in the right color mode.
3. Design with linked high-resolution images and styles.
4. Preflight: missing links, fonts, resolution, color mode, overprint, ink coverage.
5. Export a print PDF to the spec; package the project for archiving.
6. Proof (digital or physical) before the run.

## Identity files
- Deliver the logo in vector (SVG, PDF/EPS) and raster (PNG with transparency) versions; in color, one color, black and white (reversed); in RGB, CMYK and spot versions; with clear naming. Include fonts information and a guidelines document.

## Common problems and fixes
- **Blurry or pixelated images in print**: too low resolution at the final size; replace with higher-resolution images, never just upscale blindly.
- **Colors print dull or different**: RGB-to-CMYK conversion, the wrong profile, uncoated vs coated paper; soft proof with the printer's profile.
- **Black looks grey in large areas**: plain black (K only); use the printer's recommended rich black for large areas.
- **Thin white lines at the edges after trimming**: no bleed; extend backgrounds past the trim.
- **Missing or substituted fonts**: fonts not embedded, outlined or packaged; check font licenses for embedding.
- **Elements disappear in print**: unintended overprint (e.g. white set to overprint); check with an overprint preview.
- **Huge files**: oversized embedded images; link instead, resize to the needed resolution.

## Performance
- Link large images instead of embedding; use display-quality previews while designing.

## Delivery
- See [../delivery-specs.md](../delivery-specs.md). Always the printer's spec over general advice.

## Program gotchas (verify for the user's version)
- **White text disappears in print**: it's set to overprint (white overprinting prints nothing). Check with Overprint Preview (InDesign and Illustrator) and the Attributes panel. In InDesign, the [Black] swatch overprints by default, which is usually correct for black text but not for large areas.
- **PDF/X-4 from InDesign**: File > Export > Adobe PDF (Print), choose the PDF/X-4 preset, set the bleed (Marks and Bleeds), and the output profile the printer gave you. Confirm the standard in Acrobat with Preflight.

## Always verify
- Menu names, export presets and PDF standard names in the user's software and version.
- The printer's spec (profile, bleed, PDF standard, ink limits).
