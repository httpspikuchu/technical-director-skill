# 3D printing

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

Covers preparing models for FDM (filament) and resin printing, slicers and common print failures.

## Key concepts
- **FDM (filament)**: melts plastic layer by layer; good for larger, functional parts. Common materials PLA (easiest), PETG, ABS/ASA (need enclosure and ventilation), TPU (flexible).
- **Resin (SLA/MSLA)**: cures liquid resin with light; high detail for miniatures and jewelry; needs washing and curing, and careful handling.
- **Printable mesh**: watertight (manifold), no flipped normals, no zero-thickness walls, real units (usually mm), minimum wall thickness for the process.
- **Slicer**: turns the model into machine instructions (G-code or printer-specific files): layer height, walls, infill, supports, temperatures, speed. Common slicers: PrusaSlicer, Bambu Studio, OrcaSlicer, UltiMaker Cura; resin: Chitubox, Lychee.
- **Supports and orientation**: overhangs beyond roughly 45° usually need support; orientation affects strength, surface quality and support marks.

## Standard workflow
1. Model with printing in mind (thickness, tolerances for parts that fit together, split large models).
2. Check and repair the mesh (Blender 3D Print Toolbox, slicer repair tools, Meshmixer-type tools).
3. Export STL or 3MF in mm.
4. Slice with a profile for the exact printer and material; preview layers.
5. Print a small test or calibration piece if anything is new.
6. Post-process: remove supports, sand, prime, paint; resin: wash and cure.

## Common problems and fixes
- **Model imports tiny or huge**: units mismatch (exported in m or inches); rescale or re-export in mm.
- **Print doesn't stick / first layer fails**: bed leveling or Z offset, dirty bed, wrong bed temperature; clean the bed, recalibrate the first layer.
- **Warping or corners lifting**: material shrinks; brim, enclosure, correct bed temperature, avoid drafts.
- **Stringing**: retraction and temperature; wet filament (dry it).
- **Layer shifts**: belts, speed too high, nozzle collisions.
- **Resin print stuck to the vat film or failing**: supports too weak or too few, exposure times wrong, poor orientation; use the resin maker's exposure settings and a calibration print.
- **Slicer shows holes or missing walls**: non-manifold geometry; repair the mesh.

## Safety
- Resin is a skin and eye irritant: nitrile gloves, eye protection, ventilation, follow the resin's safety data sheet; don't pour uncured resin down the drain.
- ABS/ASA and resin fumes: ventilate. Never leave a printer unattended for long prints without fire safety considerations.

## Program gotchas (verify for the user's version)
- **Blender**: Blender's default unit is the meter and STL has no units, so a model built at real size in meters arrives 1000× too small in a slicer that reads mm. Either export with Scale 1000, or set Scene > Units to Unit Scale 0.001 + Millimeters and export with Scale 1 and **Scene Unit unchecked** (Scene Unit applies the unit scale and shrinks it again). Check real size first in N panel > Item > Dimensions. The 3D Print Toolbox add-on checks thickness and non-manifold geometry.
- **3MF vs STL**: 3MF keeps units, colors and settings; STL has no units.
- **Printer profiles**: always start from the manufacturer's official profile for that printer and nozzle.

## Always verify
- The printer manufacturer's recommended settings and slicer profiles.
- The material maker's temperatures and resin exposure times.
