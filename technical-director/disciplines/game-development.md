# Game development

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers the technical side of making games: engines, asset pipeline, optimization, audio implementation, UI implementation, builds and version control.

## Key concepts
- **Engines**: each has its own strengths, scripting language and asset pipeline (for example Unity with C#, Unreal with Blueprints and C++, Godot with GDScript and C#). Choose based on the project, platform, team and learning goals.
- **Game loop and frame budget**: the game must update and render every frame; at 60 fps, each frame has about 16.7 ms. Everything (logic, physics, rendering, audio) shares that budget.
- **Draw calls, polygons and textures**: rendering cost depends on how many objects and materials are drawn, how complex they are, and how much texture memory they use.
- **LODs (levels of detail)**: simpler versions of models used at a distance to save performance.
- **Texture formats and compression**: GPU-compressed formats save memory; texture size should match how big the object appears on screen. Power-of-two sizes are a common convention for compatibility and mipmaps.
- **Collision**: simplified collision shapes instead of the visual mesh.
- **Lighting**: real-time vs baked lighting; baked is cheaper at runtime but static.
- **Asset import**: units, scale, axes, pivot points, naming and material setup must match the engine's conventions.
- **Version control**: Git with LFS for large binaries, or tools designed for big binary assets (such as Perforce). Commit often with clear messages.
- **Audio middleware**: tools like FMOD and Wwise for interactive audio, or the engine's built-in audio system.

## Standard workflow
1. Choose engine and set up the project with version control from day one.
2. Prototype the core mechanic with placeholder assets (greybox).
3. Define technical constraints: target platforms, frame rate, budgets (polygons, textures, memory).
4. Asset pipeline: naming, import settings, folder structure.
5. Build features iteratively, playtesting often.
6. Profile and optimize based on measurements, not guesses.
7. Build for each target platform; test on real devices.

## Common problems and fixes
- **Low frame rate**: profile first to find the real bottleneck (CPU or GPU, scripts, physics, rendering); then reduce draw calls (batching, instancing, combining materials), use LODs, reduce texture sizes, bake lighting, optimize scripts that run every frame.
- **Imported model has wrong scale or rotation**: export units and axes; apply transforms in the 3D software before exporting.
- **Missing textures or pink materials after import**: texture paths or shader/material compatibility with the engine's render pipeline; reassign or convert materials.
- **Physics glitches (objects passing through each other)**: high speeds with discrete collision detection, wrong scale, or thin colliders; use continuous collision detection where appropriate, correct scale, thicker colliders.
- **Merge conflicts in scenes or binary files**: binaries can't be merged; use file locking, split scenes, coordinate who edits what.
- **Build fails or behaves differently from the editor**: platform settings, missing assets in the build list, code that only works in the editor; read the build log carefully.
- **Game jam time running out**: cut scope, keep the core playable, polish what exists rather than adding features.

## Performance
- Profile on the target hardware. Set budgets early. Optimize the biggest cost first.

## Delivery
- Builds per platform with the store's or jam platform's requirements (verify them), tested on the real target. For web builds, check file size and browser compatibility.

## Program gotchas (verify for the user's version)
- **Unity low frame rate**: measure in a build, not the editor, with the laptop plugged in and on the dedicated GPU; then use the Profiler to see whether it's CPU or GPU bound. Common forest-scene fixes: shadow distance and cascades, Terrain tree distance and billboard start, grass detail distance, GPU instancing on materials, fewer real-time lights, and render scale (URP).
- **Unreal Lumen noise or flicker in interiors**: interiors with small light sources are the hardest case. Add more direct light sources (or bigger ones), avoid relying on small emissive surfaces as the main light, and check Lumen's quality settings in the Post Process Volume. For final renders with Movie Render Queue, use its cinematic quality overrides and warm-up frames.
- **Godot 4 blurry pixel art**: set Project Settings > Rendering > Textures > Default Texture Filter to Nearest, use a low base resolution with the viewport stretch mode and integer scaling, and enable pixel snapping for 2D transforms if movement looks uneven.

## Always verify
- Engine version: APIs, menu names and render pipelines change between versions.
- Platform and store requirements.
- Middleware and plugin compatibility with the engine version.
