# Photogrammetry, 3D scanning and Gaussian splats

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers turning photos or scans into 3D models, and capturing scenes as Gaussian splats or NeRFs.

## Key concepts
- **Photogrammetry**: software finds matching points across many overlapping photos, solves camera positions, then builds a point cloud, mesh and texture.
- **Overlap**: each point of the surface needs to appear in several photos; around 60–80% overlap between neighboring shots is a common guide.
- **Bad surfaces**: shiny, transparent, very dark or featureless surfaces fail because there are no stable points to match.
- **Lighting**: even, diffuse light; avoid moving shadows. Cross-polarized lighting removes reflections for clean albedo textures.
- **Scale**: photogrammetry has no real scale unless you add it (scale bars, markers, known measurement).
- **Other capture**: LiDAR (phones, terrestrial scanners), structured-light scanners for small objects.
- **Gaussian splatting / NeRF**: capture a scene as a radiance field for photoreal viewing; not a clean editable mesh. Tools include Postshot, Polycam, Luma and engine plug-ins.
- **Common software**: RealityScan (Epic; the desktop app was called RealityCapture until 2025), Agisoft Metashape, Meshroom (free, open source), phone apps like Polycam.

## Standard workflow
1. Plan coverage: rings around the object at several heights, plus top views; for spaces, overlapping paths.
2. Shoot sharp, well-exposed photos: fixed focal length, enough depth of field, low ISO, no motion blur; RAW if the texture matters.
3. Process: align, check the camera solve, build mesh, texture.
4. Clean up: remove background, fill holes, decimate or retopologize for the target use, bake detail to normal maps.
5. Export at the right scale and format for the destination (game engine, 3D print, web).

## Common problems and fixes
- **Photos don't align / model in pieces**: not enough overlap, too few features, changing light or moving object; reshoot with more overlap, add texture or markers around the object.
- **White, black or shiny object (sneakers, ceramics, metal)**: there is nothing for the software to match on the surface itself. A textured background helps the camera solve but not the object: add temporary texture (vanishing 3D-scanning spray, small removable markers), use diffuse or cross-polarized light, lock exposure and focus.
- **Holes or melted areas**: surface not covered, shiny or dark; shoot more angles, use polarized light, temporary matte scanning spray where appropriate.
- **Blurry texture**: soft or noisy photos; tripod or faster shutter, more light, lower ISO.
- **Model far too heavy**: decimate, retopologize, bake normals; for real-time use LODs.
- **Wrong scale in the engine/printer**: set scale from a known measurement before export.

## Performance
- Processing is GPU and RAM heavy; work at lower quality for tests, then full quality for the final.

## Delivery
- Game/real-time: low-poly mesh plus baked normal, albedo (without baked lighting) and other maps.
- Print: watertight mesh in mm.
- Splats: deliver in the viewer or engine format the client uses.

## Program gotchas (verify for the user's version)
- **RealityScan (formerly RealityCapture)**: Epic renamed the desktop app RealityScan 2.0 in 2025 and the phone app is now RealityScan Mobile; old tutorials use the RealityCapture name. The desktop app is Windows-only and needs an NVIDIA (CUDA) GPU for meshing; check current licensing on realityscan.com.
- **Meshroom**: needs a supported GPU for some steps in some versions; check its documentation.
- **Phone LiDAR scans**: good for rooms and large shapes, weak for fine detail.

## Always verify
- Software version, licensing and GPU requirements.
- Engine or viewer support for Gaussian splats (this changes fast).
