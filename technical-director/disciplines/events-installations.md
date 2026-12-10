# Events and installations

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers projection, LED screens, show control, interactive installations and live visuals.

## Key concepts
- **Projection**: brightness (lumens) relative to screen size and ambient light, throw distance and lens, keystone vs proper alignment, edge blending when several projectors combine, projection mapping onto objects or buildings.
- **LED walls**: pixel pitch (distance between LEDs) decides the minimum viewing distance and the effective resolution; content must be created at the wall's exact pixel resolution, which is often unusual.
- **Media servers and playback**: dedicated software/hardware for reliable playback, mapping and synchronization of multiple outputs.
- **Show control and synchronization**: timecode and protocols (such as MIDI, OSC, DMX for lighting, Art-Net) to synchronize video, light and sound.
- **Interactive installations**: sensors (cameras, depth sensors, buttons, distance sensors), real-time software (such as TouchDesigner, game engines, creative coding tools), and robust behavior for unattended running.
- **Reliability**: shows can't crash. Redundancy, backups, tested playback files and auto-restart for installations.

## Standard workflow
1. Site survey: dimensions, surfaces, ambient light, power, rigging points, network, sightlines.
2. Technical design: equipment list, signal flow diagram, content resolution and format specs.
3. Content creation at the exact output resolution and frame rate.
4. Previsualization (mockups, 3D previs of the space).
5. Testing in a studio before the event.
6. Installation, alignment, calibration.
7. Rehearsals with the full system.
8. Show, with a backup plan; for installations, monitoring and maintenance.

## Common problems and fixes
- **Image too dim**: not enough lumens for the size and ambient light; reduce image size, control ambient light, add projectors or use LED.
- **Content stretched or blurry on an LED wall**: content not at the wall's native resolution; create content at the exact pixel map provided by the LED supplier.
- **Visible seams between projectors**: edge blending and color matching; calibrate overlap and color.
- **Stutter during playback**: codec not suited to playback, files not optimized for the media server, frame rate mismatch; use the playback codec the media server recommends.
- **Moiré when filming LED walls**: camera sensor interacting with the LED grid; adjust focus, distance, angle or shutter.
- **Installation stops working unattended**: crashes, sleep settings, updates; disable sleep and automatic updates, add watchdog or auto-restart, log errors.

## Safety
- Rigging, electrical load, heat and cable management must follow local regulations and be done by qualified people. Flag this clearly; never improvise rigging.

## Program gotchas (verify for the user's version)
- **Projectors hung from a ceiling**: only with a mount rated for the projector, fixed to a rated point, with a separate safety cable; set the projector to ceiling/inverted mode. Never zip ties or unknown pipes.
- **Microsoft Azure Kinect**: Microsoft discontinued the Azure Kinect Developer Kit. It still works with existing SDK support in tools like TouchDesigner (Windows only), but recommend checking alternatives for new long-term installations.
- **TouchDesigner displacement**: center the displacement map around mid-grey (midpoint 0.5) so it pushes in both directions instead of one.

## Always verify
- Equipment specs from the manufacturer or rental company (lumens, pixel pitch, inputs).
- Media server and software versions, supported codecs and protocols.
- Venue regulations.
