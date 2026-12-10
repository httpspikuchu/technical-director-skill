# Virtual production (LED volumes and in-camera VFX)

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers LED volume shoots (in-camera VFX), real-time engines on set, camera tracking and genlock.

## Key concepts
- **In-camera VFX (ICVFX)**: a real-time 3D environment is displayed on an LED wall behind the actors and filmed directly; the part of the wall the camera sees (the inner frustum) is rendered from the tracked camera's perspective, the rest (outer frustum) provides light and reflections.
- **Engine and cluster rendering**: commonly Unreal Engine with nDisplay, rendering across several synchronized machines; other systems exist (for example disguise-based workflows).
- **Camera tracking**: optical or marker-based systems send the physical camera's position, rotation and lens data (focal length, focus, distortion) to the engine.
- **Sync**: genlock and frame lock keep the camera shutter, LED processors and render nodes on the same timing; mismatches cause tearing, banding or flicker.
- **Latency**: tracking-to-wall delay makes the background lag behind camera moves; it must be measured and compensated.
- **Color**: LED wall, camera and engine need a managed color pipeline (often OCIO) and calibration so the wall reads correctly on camera.
- **Moiré and pixel pitch**: the wall's pixel pitch and the camera's focus/distance determine whether moiré appears; keep the wall slightly out of focus.

## Standard workflow
1. Previs and tech-scout of the environments in the engine; agree shots and camera moves.
2. Build and optimize the environment for real-time playback at the required frame rate on the wall's resolution.
3. Calibrate the volume: tracking, lens, latency, color, genlock.
4. Pre-light: match practical lights on set to the virtual environment.
5. Shoot with an operator team running the engine ("brain bar"), with saved scene states per setup.
6. Post: the plate is mostly final; fix seams, moiré or edges, and add elements as needed.

## Common problems and fixes
- **Background lags behind camera moves**: measure and set latency compensation; reduce render load; check the tracking system's frame rate and network.
- **Tearing, rolling bands or flicker**: genlock/frame lock not configured on all nodes, LED processor and camera; shutter angle and frame rate incompatible with the LED refresh.
- **Moiré**: increase distance to the wall, shallower depth of field, change angle, check pixel pitch suitability.
- **Wall looks wrong on camera (color shift, low contrast)**: color pipeline not calibrated; check OCIO config, LED processor settings and camera settings.
- **Frame drops**: scene too heavy for the cluster; optimize geometry, lights, effects; check every node's performance.
- **Visible seam between inner and outer frustum**: frustum padding and color/exposure match.

## Performance
- The scene must hold the shooting frame rate on every render node with headroom; profile on the actual hardware.

## Delivery
- Deliver camera plates with tracking metadata and lens data for any post work; keep the scene states and engine version archived.

## Program gotchas (verify for the user's version)
- **Unreal nDisplay**: configuration, sync policy and genlock options change between engine versions; follow Epic's ICVFX documentation for the exact version on set.
- **Live Link / tracking plug-ins**: tracking vendors ship their own plug-ins; versions must match the engine version.
- **Safety and scope**: a volume is a team operation (engine operators, LED technicians, tracking technicians). If the user is a student or small team, say what's realistic and suggest renting a stage with crew.

## Always verify
- Engine version docs for nDisplay and ICVFX.
- LED processor and panel specs from the supplier (pixel pitch, refresh rate, supported frame rates).
- Tracking vendor documentation.
