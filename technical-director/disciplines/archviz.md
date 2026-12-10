# Architectural visualization (archviz)

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers turning architecture models into images, animations and real-time walkthroughs.

## Key concepts
- **Source models**: Revit, ArchiCAD, SketchUp, Rhino, AutoCAD; brought into render tools by live link, Datasmith, FBX or the tool's own importer.
- **Render tools**: real-time (Twinmotion, Lumion, D5 Render, Enscape, Unreal Engine) and offline (V-Ray, Corona, Cycles, and others).
- **Real-world scale and units**: lighting, depth of field and materials only behave correctly at correct scale.
- **Physical lighting**: sun and sky, exposure like a real camera, IES profiles for real light fixtures.
- **Camera rules**: straight vertical lines (two-point perspective, use camera shift instead of tilting), eye-level heights around 1.5–1.7 m for interiors, focal lengths that don't distort.
- **Materials**: PBR materials at real-world texture scale; glass with thickness; avoid pure black or pure white values.
- **Populating**: vegetation, people and furniture via instancing and proxies to keep scenes light.

## Standard workflow
1. Clean the model at the source: remove hidden or unneeded geometry, organize by material/layer.
2. Import or live link into the render tool; check scale and normals.
3. Assign materials; set the sun/sky or HDRI and exposure.
4. Compose cameras following architectural photography rules.
5. Populate (proxies, instances), then test renders.
6. Final renders or animation; post-production in an image editor (color, people, atmosphere).

## Common problems and fixes
- **Flickering surfaces (z-fighting)**: overlapping faces from the CAD model; delete duplicates or offset one surface.
- **Black faces or missing textures**: flipped normals, missing texture paths; fix normals, relink textures.
- **Interior too dark or noisy**: unrealistic light setup; use portals or the tool's interior settings, raise exposure like a real camera, add realistic artificial lights.
- **Converging vertical lines**: camera tilted; level it and use shift/two-point perspective.
- **Scene slow or crashing**: too much unique geometry; use proxies and instances, reduce vegetation density in the viewport.
- **Texture scale wrong (giant bricks)**: UVs from the CAD export; use real-world mapping or set scale in the material.

## Performance
- Proxies/instances for vegetation and furniture, render region for tests, denoising, lower test resolution.

## Delivery
- Stills at the resolution the client or print needs; animations at a standard frame rate; real-time walkthroughs as packaged executables, web viewers or the tool's cloud viewer.

## Program gotchas (verify for the user's version)
- **Revit to Unreal/Twinmotion**: Datasmith exporters and live links depend on matching versions. Recent Revit versions have a Twinmotion tab in the ribbon (View > Twinmotion); older ones use the separately installed Datasmith exporter toolbar, so ask the Revit version before giving the path.
- **SketchUp models**: often have reversed faces (blue side out) that render black in other tools; fix face orientation in SketchUp first.
- **Enscape, D5, Lumion**: features and licensing change often; check current editions before promising a feature.

## Always verify
- Exporter/live link compatibility with both software versions.
- Render tool system requirements (many real-time tools need specific GPUs).
