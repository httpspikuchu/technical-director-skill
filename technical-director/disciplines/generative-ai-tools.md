# Generative AI tools

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

The technical side of using generative AI in creative work. For whether and where to use it creatively, that's a creative decision (see the creative-director skill).

## Key concepts
- **Types of tools**: text-to-image, image-to-image, inpainting/outpainting, upscaling, text-to-video, image-to-video, frame interpolation, voice and music generation, 3D generation. Each has different strengths and failure modes.
- **Control methods**: reference images, style references, control inputs (such as depth, pose, edges) in tools that support them, seeds for reproducibility, masks for local edits.
- **Consistency**: keeping characters, style and light consistent across images or shots is the hardest part; reference images, fixed seeds and trained style or character adapters (where the tool allows) help.
- **Resolution and upscaling**: many tools generate at limited resolution; upscaling can add detail but also artifacts.
- **Integration**: AI outputs usually need compositing, retouching and color matching to sit in a real pipeline.
- **Terms of use and rights**: commercial use, ownership of outputs, and restrictions differ by tool and plan, and change often.

## Standard workflow
1. Define exactly what the AI part has to deliver, and the plan B (see the creative-director skill's guidance).
2. Pick the tool for that task (verify current capabilities and terms).
3. Gather references and control inputs.
4. Generate variations; keep seeds and settings documented for reproducibility.
5. Select, then fix in traditional tools (retouch, comp, grade).
6. Review frame by frame for artifacts (hands, text, physics, flicker).
7. Document what's generated for transparency with clients or competitions.

## Common problems and fixes
- **Inconsistent characters or styles across outputs**: use reference images, consistent seeds and prompts, or the tool's character/style consistency features if available.
- **Flicker or morphing in video**: shorter clips, stronger reference control, frame interpolation and cleanup in compositing.
- **Artifacts in hands, text or small details**: inpainting the area, or fixing it manually; avoid relying on generated text.
- **Output doesn't match the plate's light or color**: color correction and compositing as with any CG element (see [vfx-compositing.md](vfx-compositing.md)).
- **Low resolution**: upscale with a dedicated tool, then check for invented details.

## Program gotchas (verify for the user's version)
- **Credits and plans**: many tools charge per generation (credits) and renew them on the billing date. Check the user's plan before suggesting many iterations.

## Always verify
- Current tools, features, prices and terms of use: this field changes monthly.
- The client's, platform's or competition's rules on AI use.
