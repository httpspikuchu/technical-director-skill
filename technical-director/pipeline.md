# Pipeline: files, versions, backups, color and collaboration

A good pipeline prevents most technical problems. Recommend it proactively when a problem came from a pipeline issue, and explain why each habit matters.

## Project structure

- **One project folder** with everything inside it (source media, assets, project files, exports), so it can be moved, archived or shared without breaking links.
- **Consistent subfolders** (for example: `01_brief`, `02_references`, `03_assets`, `04_project`, `05_renders`, `06_exports`, `07_delivery`). The exact names matter less than always using the same ones.
- **Relative paths** whenever the software allows it, so links survive moving the folder.

## Naming

- **Descriptive, sortable names**: `project_asset_description_v003.ext`. Dates as `YYYY-MM-DD` so they sort correctly.
- **No spaces or special characters** in file and folder names (use `_` or `-`). Many tools, render farms, servers and engines break with spaces, accents or symbols.
- **Never "final", "final2", "final_real"**: use version numbers.

## Versioning

- **Save incremental versions** (`v001`, `v002`…) at meaningful points, instead of overwriting one file. If something breaks or the client wants an earlier version, you can go back.
- For code, game projects and text-based files, use **version control** (Git; for large binary files in games, Git LFS or tools designed for big assets, such as Perforce). Explain commits as save points with a message.

## Backups: the 3-2-1 rule

- **3 copies** of important data, on **2 different types of storage**, with **1 off-site** (for example, a cloud backup).
- **Sync is not backup**: a synced folder also syncs deletions and corruptions. A real backup keeps history.
- Test that backups can actually be restored.

## Color management

- Decide the **working color space** at the start and keep it consistent across the pipeline (for example, sRGB for web, Rec.709 for HD video, a print profile defined with the printer, a scene-linear workflow for 3D and VFX; ACES is a common standard in film and VFX).
- **Calibrate the monitor** if color decisions matter, and know what the monitor can and can't show.
- **Tag files with their color profile or space**, and convert deliberately on export, never by accident.
- When something "looks different" in another app or device, suspect color management first.

## Media management (video, 3D, VFX)

- **Proxies or optimized media** for heavy footage, so editing stays fluid; relink to the originals for final export.
- **Keep camera originals untouched** and back them up before working.
- **Consistent settings** for the whole project (frame rate, resolution, sample rate, units and scale), decided before starting.

## Collaboration and handoff

- Agree on **formats, versions of software, naming and folder structure** with the team before starting.
- **Package projects** for handoff with the software's collect, package or consolidate function, so all linked files travel together (fonts, images, textures, media). Remind them about font licensing when packaging fonts.
- **Document** what isn't obvious: color space, frame rate, units, plugins used, versions.

## Archiving

- At the end of a project, **archive the folder** with project files, sources and deliverables, plus a short note on software versions and plugins. Re-opening a project years later is much easier that way.
