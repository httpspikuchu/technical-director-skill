# Old tutorials: what changed between versions

_Last reviewed: 2026-12. When a user follows an old tutorial and a menu, node or setting "doesn't exist", check here first, then the program's release notes._

## How to use this
- Ask which version the tutorial uses and which version the user has. Most "it's not there" problems come from that gap.
- Look up the old name below and give the user the new name and where to find it.
- If it isn't listed, search the official release notes or upgrade guide for every version between the tutorial's and the user's.
- If a feature was removed, say so plainly and give the replacement. Don't send the user hunting for a menu that no longer exists.

## Blender (current: 5.3, Nov 2026)
- **Right-click select → left-click select (2.80)**: Left click selects by default. Right-click select is still available in Preferences > Keymap; the "Blender 2.7" keymap is there too. [source](https://wiki.blender.org/release_notes/2.80/ui/)
- **Blender Internal renderer, Game Engine → removed (2.80)**: Use EEVEE (real-time) or Cycles. There is no BI. [source](https://wiki.blender.org/release_notes/2.80/removed_features/)
- **Layers / Groups → Collections (2.80)**: Organise and hide objects with collections in the Outliner. [source](https://wiki.blender.org/release_notes/2.80/layers/)
- **Principled BSDF sockets renamed (4.0)**: Subsurface → Subsurface Weight, Specular → Specular IOR Level, Transmission → Transmission Weight, Coat → Coat Weight, Sheen → Sheen Weight, Emission → Emission Color. Subsurface Color is gone (SSS uses Base Color now), and Specular Tint is a color. [source](https://wiki.blender.org/release_notes/4.0/python_api/)
- **Principled BSDF behaviour (4.0)**: IOR now drives both reflection and transmission, and IOR Level scales specular. Old Specular values won't look the same. [source](https://wiki.blender.org/release_notes/4.0/shading/)
- **Auto Smooth checkbox → "Smooth by Angle" (4.1)**: Use Object > Shade Smooth by Angle, or the Smooth by Angle modifier (a node-group asset). In Edit Mode use Set Sharpness by Angle. [source](https://developer.blender.org/docs/release_notes/4.1/modeling/)
- **Musgrave Texture → Noise Texture (4.1)**: Pick the fBM/Multifractal/etc. type in the Noise Texture node. Dimension became Roughness, and Detail is the old value − 1. Old files convert automatically. [source](https://developer.blender.org/docs/release_notes/4.1/rendering/)
- **EEVEE Legacy → rewritten EEVEE ("EEVEE Next") (4.2)**: Material Blend Mode → Render Method. Screen-Space Refraction → Raytraced Transmission. Contact Shadows removed. [source](https://developer.blender.org/docs/release_notes/4.2/eevee)
- **EEVEE Bloom checkbox → compositor Glare node, Bloom type (4.2)**: Add the bloom in the Compositor. [source](https://developer.blender.org/docs/release_notes/4.2/eevee_migration/)
- **Preferences > Add-ons → Extensions (4.2)**: Bundled add-ons such as Node Wrangler moved to extensions.blender.org. Get them from Preferences > Get Extensions after allowing online access. [source](https://code.blender.org/2024/05/extensions-platform-beta-release/)
- **Grease Pencil rewrite (4.3)**: Strokes always use World Space thickness (Screen Space is gone). 4.3+ GP files don't open correctly in 4.2. Old GP Python scripts and add-ons break. [source](https://developer.blender.org/docs/release_notes/4.3/grease_pencil/)
- **Compositor nodes/options deprecated (4.5) → removed (5.0)**: Map Value was dropped (use Map Range or Clamp). Compositor Math/Map Range/Color Ramp etc. were replaced by the shader-node versions. Most node options became inputs. [source](https://developer.blender.org/docs/release_notes/4.5/compositor/)

## Unity
- **LWRP → URP (2019.3)**: The Lightweight Render Pipeline became the Universal Render Pipeline. Use URP packages, assets and shaders. [source](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@7.3/manual/upgrade-lwrp-to-urp.html)
- **Unity 2023 LTS → Unity 6 (2024)**: The yearly names ended. Versions are now 6000.x (6.0, 6.1…) and the product name no longer gets an "LTS" suffix. [source](https://discussions.unity.com/t/unity-6-new-naming-convention/942214)
- **Build Settings → Build Profiles (Unity 6)**: Open File > Build Profiles. It's the same window, renamed and extended. [source](https://docs.unity3d.com/6/Documentation/Manual/build-profiles.html)
- **Input Manager (Input.GetAxis…) → Input System package (Unity 6 default)**: Unity recommends the Input System. To follow an old tutorial, set Edit > Project Settings > Player > Other Settings > Active Input Handling to "Both" or "Old", then restart. [source](https://docs.unity3d.com/6/Documentation/Manual/input-introduction.html) · [setting](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.17/manual/Installation.html)
- **Legacy Input Manager = deprecated**: Unity says it "will be removed in future versions". [source](https://docs.unity.com/en-us/engine/6000.6/manual/input/legacy)
- **Built-in Render Pipeline → deprecated (6.5)**: It stays until at least 6.7 LTS. Start new projects in URP. HDRP gets no new features. [source](https://unity.com/topics/render-pipelines-strategy-for-2026)

## Unreal Engine (current: 5.8, June 2026)
- **UE4 baked lighting / LPV / DFGI → Lumen (5.0)**: Lumen is dynamic GI, so you don't need lightmap baking. LPV and DFGI were replaced. [source](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-migration-guide?lang=en-US) · [blog](https://www.unrealengine.com/en-US/blog/unreal-engine-5-is-now-available)
- **Hardware Tessellation → removed; Nanite (5.0)**: Use Nanite for high-poly meshes. [source](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-migration-guide?lang=en-US)
- **World Composition → World Partition (5.0)**: World Composition is deprecated. Big worlds use World Partition's grid streaming. [source](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-migration-guide?lang=en-US)
- **Matinee → Sequencer (5.0)**: Do cinematics and camera animation in Sequencer. [source](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-migration-guide?lang=en-US)
- **Cascade → Niagara (deprecated in 5.0)**: Make VFX in Niagara. The Cascade to Niagara Converter plugin ports old systems. [source](https://dev.epicgames.com/documentation/en-us/unreal-engine/cascade-to-niagara-effects-converter-plugin-for-unreal-engine)
- **PhysX → Chaos (5.0)**: Chaos is the default physics engine and behaves differently, so retune old physics values. [source](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-migration-guide?lang=en-US)
- **Sequence Recorder → Take Recorder; Sound Cues → MetaSounds (5.0)**. [source](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-migration-guide?lang=en-US)
- **Action/Axis Mappings → Enhanced Input (UE5)**: Enhanced Input is on by default. Create Input Actions and an Input Mapping Context instead of using Project Settings > Input mappings. [source](https://dev.epicgames.com/documentation/en-us/unreal-engine/enhanced-input-in-unreal-engine)
- **UE4 editor layout → UE5 UI (5.0)**: The Content Browser can now be summoned and stowed as a drawer, and tabs dock to a collapsible sidebar. [source](https://www.unrealengine.com/en-US/blog/unreal-engine-5-is-now-available)

## Godot 3 → 4 (current docs cover up to 4.7)
- **3D nodes got a "3D" suffix (4.0)**: Spatial → Node3D, KinematicBody → CharacterBody3D, KinematicBody2D → CharacterBody2D, and so on. The project upgrade tool renames them. [source](https://docs.godotengine.org/en/stable/tutorials/migrating/upgrading_to_godot_4.html)
- **yield → await; export → @export annotations (4.0, GDScript 2.0)**: Write `await signal_name` or `await get_tree().create_timer(1).timeout`. [source](https://godotengine.org/article/gdscript-progress-report-new-gdscript-now-merged)
- **instance() → instantiate(); Tween node → Tweeners (4.0)**. [source](https://docs.godotengine.org/en/stable/tutorials/migrating/upgrading_to_godot_4.html)
- **Texture "Filter" import option → CanvasItem Texture > Filter (4.0)**: Set it per CanvasItem in 2D (a project setting gives the default; use Nearest for pixel art). In 3D, set it per material. [source](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_images.html)

## Adobe
- **Premiere Pro → "Adobe Premiere" (26.0, Jan 2026)**: Dropped "Pro". It's the same NLE. [source](https://petapixel.com/2026/01/20/rebranded-adobe-premiere-26-arrives-with-one-click-object-tracking)
- **Premiere File > Export > Media dialog → Export mode (22.3, Apr 2022)**: Use the Export tab in the header bar (Import / Edit / Export). Quick Export is still there. [source](https://blog.adobe.com/en/publish/2022/04/12/new-in-premiere-pro-redesigned-import-and-export-integrated-reviews-and-auto-color)
- **Premiere: Effect Controls / Essential Graphics for basic tweaks → Properties panel (25.0, Oct 2024)**: This context-aware panel holds common video, audio, text and graphics controls, with buttons that open the specialised panels. [source](https://community.adobe.com/questions-729/new-properties-panel-in-premiere-pro-25-0-1413315)
- **Photoshop: File > Save for Web → File > Export > Save for Web (Legacy)**: It still exists under Export. File > Export > Export As is the modern option. [source](https://creativepro.com/exporting-web-graphics-from-photoshop/)
- **Lightroom Classic: separate Graduated Filter / Radial Filter / Adjustment Brush → Masking panel (11.0, Oct 2021)**: Brush, Linear Gradient and Radial Gradient now live in Masking, alongside Select Subject and Select Sky. [source](https://helpx.adobe.com/lightroom-classic/help/whats-new/2022.html)

## DaVinci Resolve (current: 21.1, Sept 2026)
- **Standalone Fusion → Fusion page inside Resolve (15)**: Old Fusion-standalone tutorials map to the Fusion page. [source](https://www.blackmagicdesign.com/media/partial/release/20180409-01)
- **Film Look Creator = Studio only (new in 19)**: It's a Color page effect. The free version doesn't have it. [source](https://www.toolfarm.com/tutorial/in-depth-davinci-resolve-studio-vs-the-free-version/)
- **New Photo page; Fusion effects editable in Cut/Edit keyframe and curve editors (21)**: Tutorials made before 21 won't show these. The node editor can also show nodes in rows or as a layer list. [source](https://www.blackmagicdesign.com/media/partial/release/20260414-01)

## Cinema 4D
- **R-numbers → year numbers (R25 → S26 → 2023)**: R25 was the last perpetual release. After S26 came 2023, 2024 and so on, subscription only. [source](https://www.cgchannel.com/2022/09/maxon-ships-cinema-4d-2023/)
- **Redshift as a separate purchase → included**: Redshift GPU comes with all current Cinema 4D subscriptions. [source](https://support.maxon.net/hc/en-us/articles/15709997126428-How-is-Redshift-included-with-a-Cinema-4D-Subscription)

## Houdini
- **DOP-network Pyro (shelf tools) → SOP-level Pyro (18.0)**: The whole Pyro pipeline now runs in SOPs (Pyro Solver SOP, sparse solver). Old DOP tutorials still work but are the older route. [source](https://www.sidefx.com/docs/houdini/news/18/pyro.html)
- **18.5**: Added the Minimal OpenCL mode on the Pyro Solver SOP for fast previews. [source](https://www.sidefx.com/docs/houdini/news/18_5/pyro.html)

## Maya
- **mental ray → Arnold (2017)**: Arnold is the default renderer and mental ray isn't bundled. [source](https://autodesk.com/support/technical/article/Changes-to-rendering-in-Autodesk-Maya-2017)

## Other
- **RealityCapture → RealityScan (2.0, June 2025)**: Same desktop photogrammetry app, renamed by Epic. [source](https://www.realityscan.com/news/realityscan-20-new-release-brings-powerful-new-features-to-a-rebranded-realitycapture)
- **Meta Spark AR Studio → shut down (14 Jan 2025)**: Third-party effects stopped working on that date. Spark tutorials are dead; point users to another AR platform. [source](https://spark.meta.com/blog/meta-spark-announcement/)
