# XR: VR, AR and mixed reality

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers VR headsets, mobile and social AR effects, mixed reality and WebXR.

## Key concepts
- **Frame rate is a comfort requirement**, not a nice-to-have: the app must hold the refresh rate it runs at. On standalone headsets the app selects the rate from those the device supports (Quest 3 supports several between 72 and 120 Hz; many apps run at the 72 Hz default), so first check which rate the app requests: the frame budget is 13.9 ms at 72 Hz, 11.1 ms at 90 Hz, 8.3 ms at 120 Hz. Dropped frames cause discomfort, so performance budgets are tighter than on a monitor.
- **Standards and runtimes**: OpenXR is the cross-vendor standard; engines reach headsets through it (Unity XR plug-ins and XR Interaction Toolkit, Unreal's OpenXR plug-in, Godot's OpenXR support). Apple visionOS uses its own stack (RealityKit, Reality Composer Pro, or Unity with its visionOS support).
- **Standalone vs PC VR**: standalone headsets use mobile chips; budget draw calls, polygons, texture memory and overdraw like a phone game.
- **Rendering features**: single-pass / multiview stereo rendering, fixed or eye-tracked foveated rendering, MSAA (often preferred over post-process AA in VR).
- **Comfort**: avoid camera motion the user didn't cause, offer teleport and snap turning, keep UI at a comfortable distance, real-world scale (1 unit = 1 m in most engines).
- **AR**: plane/image/face tracking (ARKit on iOS, ARCore on Android); social AR effects are built in each platform's own tool (Snap Lens Studio, TikTok Effect House). Meta shut down Spark (third-party AR effects for Instagram/Facebook) in January 2025.
- **WebXR**: XR in the browser (three.js, Babylon.js, A-Frame); needs HTTPS and a supported browser.

## Standard workflow
1. Pick the target device(s) first; that sets the performance budget and SDK.
2. Set up the project with the engine's official XR template or package.
3. Greybox at real scale and test in the headset early and often, not only in the editor.
4. Build interactions and locomotion with comfort options.
5. Profile on the device, optimize, then polish.
6. Package and submit following the store's technical requirements.

## Common problems and fixes
- **Black edges when turning the head**: missed frames; the system reprojects the last frame and the edges it never rendered show black. Fix the frame rate, not the edges.
- **Stutter or discomfort**: profile on the device; reduce draw calls (batching, instancing, atlases), lower render scale, cut real-time lights and shadows, bake lighting, avoid heavy post-processing.
- **Everything looks too big or small**: scale is wrong; check units and the camera/rig height setup.
- **Black screen or app doesn't launch on the headset**: XR plug-in not enabled for that platform, wrong build target, developer mode off, missing permissions.
- **Controllers not detected**: input profile/action mapping not set for that device; use the toolkit's action-based input.
- **AR objects drift or float**: poor tracking (low light, plain surfaces, reflections); use well-lit textured surfaces and anchors.
- **AR effect rejected or too heavy**: check the platform's file size and performance limits and review guidelines.

## Performance
- Profile on the device with the vendor's tools (for example Meta's developer tools, Xcode Instruments for visionOS, the engine profiler connected to the headset).
- Bake lighting, use LODs, keep transparency and overdraw low, compress textures for the target platform.

## Delivery
- Each store (Meta Horizon Store, Steam, Apple App Store, platform effect galleries) has its own technical and content review requirements; read the current ones before submission.

## Program gotchas (verify for the user's version)
- **Unity**: enable the target in Project Settings > XR Plug-in Management for each platform (Android tab for standalone Android headsets); use the XR Interaction Toolkit samples as a starting rig.
- **Unreal**: the VR template is the quickest working start; Mobile/forward shading settings matter for standalone.
- **Meta Spark AR**: shut down in January 2025; recommend Lens Studio or Effect House for new social AR.
- **Apple Vision Pro**: native apps need a Mac with Xcode; Unity support depends on the Unity version and license, so check Unity's current visionOS docs.

## Always verify
- Headset refresh rates, SDK versions and store requirements on the vendor's developer site.
- Engine XR package versions and which ones are deprecated.
- Platform AR effect limits and review rules.
