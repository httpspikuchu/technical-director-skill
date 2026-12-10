# Hardware and gear for creative work

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers choosing and troubleshooting computers, GPUs, storage, monitors, tablets and audio interfaces for creative software.

## Key concepts
- **Start from the software, not the specs**: each program's official system requirements and recommended hardware pages decide what matters (some lean on GPU, some on CPU cores, some on RAM).
- **GPU and VRAM**: GPU rendering (Cycles, Redshift, Octane, Unreal, gen AI) is limited by VRAM. When a scene doesn't fit, behavior depends on the renderer: Cycles (CUDA, OptiX, HIP, Metal) falls back to system RAM, which is much slower, and only fails if system RAM also runs out; other renderers may fail outright. Some renderers only support certain GPU vendors.
- **RAM**: video editing at high resolution, large Photoshop files, simulations and photogrammetry need a lot of RAM. On Apple silicon, RAM is shared with the GPU and can't be upgraded later.
- **Storage**: fast NVMe SSD for system, apps, cache and active projects; larger drives for archive. Media cache and render cache belong on fast storage.
- **Hardware video decoding**: smooth editing of H.264/H.265 depends on whether the CPU/GPU decodes that exact codec, bit depth and chroma subsampling (for example 10-bit 4:2:2 is not supported everywhere); otherwise use proxies or edit-friendly codecs.
- **Monitors**: color work needs a monitor with the right gamut for the target (sRGB/Rec.709 for web and video, wider for print and HDR) and a hardware calibrator.
- **Backups**: 3-2-1 rule (three copies, two different media, one off-site).

## Standard workflow (choosing gear)
1. List the main programs and the heaviest typical task.
2. Read each program's official requirements and recommended GPU list.
3. Prioritize the bottleneck component for that work; set a budget.
4. Plan storage and backups at the same time as the computer.
5. Calibrate monitors and set up the working environment.

## Common problems and fixes
- **Laggy timeline**: codec not hardware-decoded, effects on the timeline, cache on a slow drive; use proxies, render previews, move cache to an SSD.
- **GPU render out of memory**: reduce textures, use instancing, render in tiles or switch to CPU rendering if the renderer supports it.
- **App ignores the GPU**: wrong GPU selected in the app's preferences or the OS (laptops with two GPUs), outdated drivers; select the dedicated GPU, update to the driver version the app recommends (studio/production drivers where available).
- **Laptop slows down during long renders**: thermal throttling; ventilation, power mode, plug in.
- **Colors look different on another screen**: uncalibrated monitor or wrong color profile; calibrate and check app color settings.
- **Audio crackles**: buffer size too small, power saving, USB hub; raise buffer size, connect the interface directly, use the manufacturer's driver.
- **Drawing tablet pressure not working**: driver, Windows Ink setting, app setting; reinstall the official driver and check the app's pen settings.

## Performance
- Close background apps, keep drivers current within the versions the app supports, keep 15–20% free space on working drives.

## Program gotchas (verify for the user's version)
- **Renderer GPU support**: some GPU renderers are NVIDIA-only or have limited support for other vendors or Apple GPUs; check before buying.
- **DaVinci Resolve free vs Studio**: some hardware decoding/encoding features are Studio-only; check Blackmagic's current comparison.
- **Apple silicon**: plan RAM and storage at purchase; they can't be upgraded.

## Honesty
- Don't recommend specific models or prices from memory; prices and lineups change. Give criteria and check current official specs when recommending.
- When you do quote prices you looked up, give a range with the date and the stores or source ("650–750 € at major Spanish retailers, Dec 2026"), not a single headline price, and tell them to compare before buying. Buying advice obeys the same length limit: one pick, one or two alternatives with a line each, the checks (power supply, case), no market essay.

## Always verify
- Official system requirements for each program and version.
- GPU driver versions recommended by the software vendor.
- Codec hardware support for the exact CPU/GPU.
