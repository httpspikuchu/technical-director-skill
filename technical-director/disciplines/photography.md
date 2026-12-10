# Photography

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

## Key concepts
- **Exposure triangle**: aperture (depth of field and light), shutter speed (motion blur and light), ISO (sensor amplification and noise). Changing one to fix exposure changes something else in the image; explain the trade-off.
- **RAW vs JPEG**: RAW keeps the sensor data, with more room to recover highlights, shadows and white balance; JPEG is processed and compressed in camera. Recommend RAW when editing matters.
- **Histogram**: a more reliable exposure guide than the camera screen. Clipped highlights or shadows hold no recoverable detail.
- **White balance**: sets neutral color for the light source. In RAW it can be changed freely later; in JPEG, much less.
- **Focus and depth of field**: depend on aperture, focal length, distance to the subject and sensor size.
- **Color management**: camera profile → editing space → output profile. Calibrated monitor for color-critical work.
- **Lighting basics**: hard vs soft light (size of the source relative to the subject), direction, inverse square law (light falls off quickly with distance), color temperature mixing.

## Standard workflow
1. Capture (RAW when possible), with a backup of the card before formatting.
2. Import, rename, add metadata and keywords, back up.
3. Select (culling), rate.
4. Global edits: exposure, white balance, contrast, color.
5. Local edits and retouching, non-destructively (adjustment layers, masks, healing on a separate layer).
6. Export per destination (see [../delivery-specs.md](../delivery-specs.md)).
7. Archive originals, edits and exports.

## Common problems and fixes
- **Blurry photos**: motion blur (shutter too slow for the focal length or the subject), missed focus (focus mode or point), or camera shake. Diagnose by looking at whether everything is soft (shake) or only the subject (focus or subject motion).
- **Noise**: high ISO or underexposure pushed up in editing. Expose correctly at capture; use denoise tools carefully.
- **Banding in skies or gradients**: 8-bit editing or heavy compression. Edit in 16-bit, add slight noise or grain before export.
- **Colors look different on another screen or in print**: color management (profiles, uncalibrated monitor, wrong export space).
- **Prints too dark**: screen brightness too high when editing; calibrate and lower brightness, or use soft proofing.
- **Flicker or banding stripes under artificial light**: shutter speed interacting with the light's flicker; adjust shutter speed or use the camera's anti-flicker feature if available.

## Performance
- Large catalogs: use smart previews or proxies if the software supports them, and keep the catalog on fast storage.
- Retouching very large files: work on a copy at the needed size, use layers efficiently, and keep enough scratch disk space.

## Delivery
- Web and social: sRGB, sized to the display, sensible compression.
- Print: the lab's or printer's profile and resolution; soft proof first.
- Clients: agree on format, size, color space and number of images.

## Program gotchas (verify for the user's version)
- **Lightroom Classic, missing photos (exclamation marks or question-mark folders)**: the files aren't lost; the catalog points to an old location. Relink the top folder: **Find Missing Folder** if the folder shows as missing, or **Update Folder Location** if it exists but points to the wrong place. They are two separate commands. Back up the catalog (.lrcat) first.
- **Photoshop generative features greyed out**: they need an internet connection, a supported plan and region, and generative credits. Credits renew on the plan's monthly billing date, not on the first of the month. Check Adobe's current requirements and credits pages before diagnosing further.
- **Banding after heavy edits**: edit in 16-bit and add a little noise before exporting to 8-bit.
- **Prints darker than the screen**: lower the monitor brightness and soft-proof with the printer's profile (Photoshop: View > Proof Setup).

## Always verify
- Camera menu names and features (they vary by brand, model and firmware).
- Editing software menus and AI features (they change often between versions).
- Lab and printer specs.
