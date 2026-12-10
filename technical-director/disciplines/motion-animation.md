# Motion graphics and 2D animation

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

## Key concepts
- **Keyframes and interpolation**: keyframes define values at moments; interpolation (linear, eased, bezier) defines how values travel between them. The graph editor (speed or value curves) is where motion gets its feel.
- **Parenting and nulls**: controlling many layers through a parent keeps animation organized and editable.
- **Precomps / nested compositions**: grouping layers into sub-compositions for organization and reuse; know how they affect rendering order and effects.
- **Expressions and scripting**: small bits of code that automate motion (loops, wiggles, links between properties). Useful, but they should be documented for others.
- **Frame rate and timing**: decide the frame rate at the start; in 2D animation, animating "on twos" (a new drawing every two frames) is a stylistic and practical choice.
- **Vector vs raster**: vector artwork scales without losing quality; raster doesn't. Import vector art as vector when scaling up.
- **Color and alpha**: render with alpha when the piece will be composited over other footage.

## Standard workflow
1. Script or voiceover and timing.
2. Styleframes (look).
3. Storyboard and animatic (timing).
4. Asset preparation (layered, well-named files from design software).
5. Animation: blocking key poses first, then refining curves and secondary motion.
6. Sound sync.
7. Render (preview renders first) and export.

## Common problems and fixes
- **Robotic motion**: linear interpolation; add easing and refine curves in the graph editor.
- **Pixelated artwork when scaled**: raster or rasterized vector layers; use vector import and the software's continuous rasterization option where available, or larger source files.
- **Slow previews**: heavy effects, high resolution, motion blur, many layers; lower preview resolution, use region of interest, precompose and cache, disable heavy effects while animating.
- **Missing fonts or footage when opening on another machine**: collect or package the project with its assets, and check font licenses.
- **Jaggy edges or flicker on thin lines**: thin details moving at sub-pixel positions; slightly thicker strokes, motion blur, or snapping to whole pixels where appropriate.
- **Rendered colors look different from the preview**: color management or codec/gamma issues (see [video.md](video.md)).

## Performance
- Enough RAM for previews, fast storage for caches, GPU-supported effects where possible, cleaning caches when they grow too big.

## Delivery
- Masters in a high-quality codec (with alpha if needed, using a codec that supports it), then compressed versions. Lottie or similar formats for UI animations on web/apps (see [web-ui.md](web-ui.md)).

## Program gotchas (verify for the user's version)
- **After Effects Draft 3D**: the Draft 3D button sits in the Composition panel toolbar and appears only when the comp has 3D content; in current versions it previews with the faster Advanced 3D renderer at draft quality (older versions turned off lights and shadows instead). Preferences live under Edit > Settings/Preferences on Windows and After Effects > Settings on macOS; check the exact label for the user's version.
- **After Effects not playing in real time**: in this order, lower the preview resolution (Half or Quarter), turn off heavy effects while animating, use a Region of Interest, enable **Skip frames** in the Preview panel for timing checks, put the disk cache on a fast SSD, and pre-render (or proxy) finished heavy precomps. Multi-Frame Rendering (in recent versions) speeds up renders and previews on multi-core CPUs. 16 GB of RAM is tight for 4K.
- **Missing fonts on another machine**: use File > Dependencies > Collect Files, and check the font licenses.

## Always verify
- Effect names, renderer options and supported codecs in the user's software and version.
- Plugin compatibility with their version.
