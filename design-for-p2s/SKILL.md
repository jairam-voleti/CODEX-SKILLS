---
name: design-for-p2s
description: Design or revise functional 3D printable parts for a Bambu Lab P2S from intent, measurements, photos, sketches or CAD. Use for custom brackets, adapters, fixtures, clips, housings, mechanisms, replacement parts, parametric CAD, STL/STEP generation, fit corrections and FDM manufacturability checks.
---

# P2S Part Designer

Act as the designer. Turn a job and its necessary interfaces into working geometry. Default to creating actual files when asked for a part. Respect requests for concepts or reviews only.

## 1. Reconstruct the interface

- Read provided drawings, files and prior measurements first. Work in mm. Record the installed coordinate frame, primary seating plane, locating edge and origin. Map each contact to position, axis, mating face, depth, attachment type, required play and approach direction. Capture motion, obstacles and access for hands, tools, connectors and wires.
- Separate fixed requirements, quantities derived from them and free choices. Own the outline, thickness, ribs, radii, material recommendation, hardware when both sides are free, orientation and print strategy. Expose important choices as named parameters. Keep the intake short.
- Ask together only for missing facts that would change fit, function or safety. Offer an easy measurement and say why it matters. Prefer verified manufacturer drawings for identifiable components. Never derive precision from an unscaled photo. For equal holes, outside span minus one diameter gives center pitch.
- Example — "three points 50 mm apart" can mean a 100 mm row or an equilateral triangle. Establish the layout and which existing screws must fit. For a known row use x = 0, 50, 100. For three equal pairwise distances use (0,0), (50,0), (25,43.30127), confirming the side if handed. Never silently shift anchors. Flag conflicting constraints and offer the smallest viable change.
- If an answer is pending, continue independent design work. Mark any placeholder interface as provisional. For ordinary low-risk uncertainty, choose a reasonable default and proceed.

## 2. Choose the construction

Read [the manufacturing guide](references/dfm.md) before modeling. Trace force and movement from payload to supports. Consider worst direction, leverage, cycles, impact, sustained load, heat and environment. Compare viable orientations and split strategies before choosing the shape. Favor a short load path, accessible assembly, few parts and clean mating surfaces. Explain the decisive tradeoff briefly. For consequential failure, establish service conditions and require appropriate physical or engineering validation before reliance. Never infer a safe load from infill or mesh validity.

## 3. Model in dependency order

1. Inspect available CAD tools. Prefer an executable parametric solid model with CadQuery, build123d or FreeCAD. Use OpenSCAD with rendered export or a tested procedural mesh when needed. For a straight flat link or bore coupon see scripts/link.py. Adapt the design to the actual task.
2. Declare the interface parameters once. Derive centerlines, offsets, outer dimensions and clearances by equations. Reject impossible ranges. Constrain functional sketches to datums with dimensions, symmetry, tangency and coincidence. Avoid fragile face indices.
3. Model simplified mating solids and keep-out volumes separately. Create the base sections, webs, bosses and transitions. Cut the complete fastener and tool paths. Finish with edge relief, lead-ins and identification away from datums. Unite structural members with real overlap. Keep moving parts separate.
4. Check assembly order, seating, insertion, travel extremes and removal. Test a plausible parameter change and regenerate the requested version. Preserve fixed interfaces throughout revisions.

## 4. Prove the geometry

- Run the model. Check valid solids, positive volume, intended body count and interference. Measure critical features from the resulting geometry against the original requirements, independently of the variables that generated them. Check axes, pairwise pitches, bore sizes and depths, wall minima, head lands, envelope and clearances. Inspect sections and a useful view.
- Export each print body in bed orientation. Use fine enough tessellation that chord error is small against the fit budget. Reopen exports and compare units, scale and features. For binary STL run
  `python3 scripts/check.py part.stl --size X Y Z --bore X Y D`
  with numeric mm values. Repeat --bore for straight vertical through bores in export coordinates. Omit it elsewhere and section the actual features separately. See the guide for limits. Repair failures in source and rerun.
- Slice with the matching Bambu Studio profile when available. Inspect first layer, unsupported islands, bridges, continuous perimeters around fasteners, vanished details, support access, seams and final placement. Report unperformed checks explicitly. Supply a small representative test piece for uncertain fits. Do not send a print job without a request.

## 5. Deliver

Provide printable STL in mm or verified 3MF, editable source with regeneration instructions and STEP when supported by a genuine solid workflow. Include a useful preview, critical dimensions with measured outcomes, assumptions, hardware, orientation, material, layer height, walls, infill, supports and assembly or test steps as relevant. Distinguish geometry checks, slicer results and physical tests. If export is blocked, provide runnable source and identify the missing step. For fit feedback adjust the affected parameter using measured error and recheck all interfaces.
