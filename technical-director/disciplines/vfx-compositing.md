# VFX and compositing

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

## Key concepts
- **Scene-linear workflow**: compositing math (light, blur, merges) works correctly on linear light values. Convert footage to linear for comp and back to the display space for viewing and delivery. ACES and OpenColorIO (OCIO) are common standards for managing this.
- **Plates**: the original footage. Keep them untouched; work non-destructively.
- **Alpha and premultiplication**: transparency stored with the image. Mixing premultiplied and straight alpha wrongly causes dark or bright edges.
- **Tracking**: 2D tracking follows points in the image; 3D camera tracking (matchmoving) reconstructs the real camera so CG can be placed in the scene. Needs good features, parallax and lens data.
- **Lens distortion**: real lenses distort; undistort for tracking and CG, then redistort to match the plate.
- **Keying**: extracting a subject from a green or blue screen; done in layers (core matte, edge matte, despill) for quality.
- **Rotoscoping**: hand-animated masks; slow, so plan it in the budget.
- **Render passes (AOVs)**: separate lighting components from 3D (diffuse, specular, shadows, depth, IDs) for control in comp.

## Standard workflow
1. On set: reference photos, HDRI for lighting, measurements, lens and camera data, clean plates, tracking markers if needed.
2. Ingest and conform plates, set up color management.
3. Prep: denoise if needed, paint out, rotoscoping.
4. Tracking and matchmove.
5. CG and FX, rendered with passes.
6. Compositing: integrate (light, color, black levels, grain, depth of field, motion blur, lens effects).
7. Review per shot, iterate.
8. Render out in the agreed format and color space.

## Common problems and fixes
- **CG looks pasted on**: mismatched black levels, color, light direction, grain, sharpness or motion blur. Compare channel by channel and match grain last.
- **Dark or bright fringes on edges**: premultiplication mismatch or too-hard edges; check premultiply/unpremultiply order, soften edges, despill.
- **Green spill on the subject**: despill and edge color correction.
- **Tracking slipping**: not enough features or parallax, motion blur, wrong lens data; add or choose better points, set the correct focal length and sensor size, undistort first.
- **Colors shift between apps**: different color management settings (OCIO config, view transform); align them across the pipeline.
- **Banding or clipping in comp**: working in 8-bit or integer formats; use float (EXR) for intermediates.

## Performance
- Use proxies or lower resolution while building comps; precompute (cache) heavy nodes; crop to the region of interest; manage disk cache size.

## Delivery
- Image sequences (EXR for intermediates; the client's format for finals), in the agreed color space, with consistent frame numbering and naming. Respect handles (extra frames) if the edit requires them.

## Program gotchas (verify for the user's version)
- **Houdini Pyro sourcing**: Pyro Source in Volume Scatter mode needs closed geometry with a real interior (a flat grid or disc, or a tube without end caps, gives an empty source); use Surface Scatter for flat or open shapes. On the Pyro Solver, Quick Setups > Initialize Sources fills the Sourcing tab from the incoming volumes; per field, choose the operation (Add, Copy, Pull…). Pull drives an existing velocity toward the source velocity instead of adding to it every frame.
- **Nuke dark edges after keying**: usually a premultiplication mismatch (a Merge "over" expects premultiplied input; premultiplying twice darkens edges) or despill darkening the edge. Check whether the keyer's output is already premultiplied before adding a Premult node. In Keylight, the Screen Replace settings control what replaces the removed spill color. Consider edge extend or additive keying for fine hair.
- **Tracking slips**: undistort the plate and set the correct focal length and sensor size before solving.

## Always verify
- Node and tool names in the user's compositing software and version.
- The project's color pipeline (which OCIO config, which ACES version, if used).
- The client's delivery spec.
