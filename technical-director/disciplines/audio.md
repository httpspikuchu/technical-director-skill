# Audio

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

## Key concepts
- **Gain staging**: setting levels at each stage so the signal is well above the noise floor but never clips. Clipping in digital recording is permanent distortion.
- **Sample rate and bit depth**: 48 kHz is the video standard; 44.1 kHz is common for music. 24-bit gives headroom when recording. Keep the project sample rate consistent.
- **dBFS vs LUFS**: dBFS measures digital peaks (0 dBFS is the ceiling); LUFS measures perceived loudness over time. Delivery targets are usually in LUFS with a true-peak limit.
- **Microphones**: polar patterns (cardioid, omni, shotgun), distance and room. Placement matters more than the microphone price.
- **Room sound**: reflections and noise are hard to remove later; fix the recording environment first.
- **Mono vs stereo**: dialogue is usually recorded mono; music and ambience often stereo.

## Standard workflow (sound for picture)
1. Record: clean dialogue (lav or boom), room tone, wild lines, ambience.
2. Organize and sync to picture.
3. Dialogue edit: clean, remove noise and clicks, level.
4. Sound effects, foley and ambience.
5. Music edit.
6. Mix: balance, EQ, dynamics, space, with dialogue intelligibility first.
7. Master to the delivery loudness target; export stems if required (dialogue, music, effects).

## Standard workflow (music)
Record or program → edit → mix → master, with references and listening on several systems.

## Common problems and fixes
- **Background noise or hum**: fix at the source first (distance, cables, ground loops, fridge or air conditioning off); then noise reduction tools gently, because heavy noise reduction creates artifacts.
- **Echoey dialogue**: room reflections; get the mic closer, add soft furnishings, then de-reverb tools as a last resort.
- **Distorted recording**: clipping at the input; record again at a lower gain if possible; declipping tools can help partially.
- **Dialogue hard to understand in the mix**: music or effects masking the voice's frequencies; lower them or carve EQ space under the dialogue, use sidechain ducking.
- **Too quiet or too loud on platforms**: not mastered to the target loudness; measure LUFS and true peak.
- **Drifting sync**: sample rate mismatch or variable frame rate video.

## Performance
- Raise the buffer size when mixing many tracks (lower it when recording to reduce latency); freeze or bounce heavy tracks.

## Delivery
- Video: usually 48 kHz, 24-bit, at the destination's loudness target. Verify the spec (for example, EBU R128 for European broadcast; platforms have their own targets).
- Music: the distributor's or platform's requirements.
- Games: see [game-development.md](game-development.md) (formats, compression, middleware).

## Program gotchas (verify for the user's version)
- **Podcast loudness**: Apple Podcasts recommends about −16 LUFS integrated with true peak at or below −1 dBFS. Spotify normalizes playback to about −14 LUFS and publishes no separate podcast target, so a −16 LUFS master can play about 2 dB quieter than music-normalized content there. Give the trade-off: about −16 LUFS for Apple's recommendation, or about −14 LUFS with true peak at −1 dBTP or lower if loudness on Spotify matters most. Verify the current targets on each platform's specs page.
- **Adobe Audition**: the Match Loudness panel measures and matches loudness to a target, with true-peak limiting. Measure the result before exporting.
- **Crackles and dropouts in a DAW**: raise the buffer size, freeze heavy tracks, update the audio interface driver.

## Always verify
- The DAW's or editor's menu names and plugin availability for the user's version and OS.
- Current loudness targets of each platform or broadcaster.
- Audio interface drivers and compatibility.
