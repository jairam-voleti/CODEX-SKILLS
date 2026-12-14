# Functional FDM design notes

## Process and structure

Use 256 × 256 × 256 mm as the nominal P2S envelope. Start with the Bambu Studio P2S 0.4 mm nozzle and 0.20 mm Standard preset unless the setup differs. Check the active machine and process profiles, actual material, build surface, brim, supports, purge tower and head clearance. An axis-aligned size check only screens the proposed orientation. Rotate or split oversized parts with locating features and accessible fasteners away from peak stress. Preserve scale.

Treat numbers below as prototype choices. Start a small indoor unloaded fit model in PLA. Consider PETG for toughness, or a suitable UV-resistant grade for outdoor use. Check the actual grade's service data, creep, moisture, temperature and printing requirements. Use the intended material for fit tests.

- Sketch the load path. For a cantilever estimate root moment as perpendicular force times reach in N·mm. For a solid rectangular section of width b and bending depth h, nominal stress is 6M/(b h²) in MPa. Use only for comparing concepts. Printed shells, notches and layer bonds change the result. Check pullout, bearing, bending, slip and deflection separately.
- Keep principal tension in the layer plane where possible. Print an L bracket on its side if this keeps continuous roads around the elbow. Compare against bore finish and bed contact. Increase section depth, add tapered gussets with radiused roots and spread clamp loads before adding bulk infill.
- For a first small general bracket trial consider four walls, five top and bottom layers and 25% gyroid. Adjust for loads and thickness. Check actual line widths and perimeter spacing in preview. Four roads at 0.45 mm give roughly 1.8 mm on one side before overlap effects. A thin web may fill solid. Check for gaps or missing roads.
- Prefer a stable footprint, upward-facing precision recesses and vertical bore axes. Screen downward faces shallower than 45° above horizontal for support. Bridge only between supported ends using a proven span. Try chamfers, arched roofs, sacrificial membranes or splits. Keep supports removable. Relieve bottom edges for first-layer spread without narrowing the seating land. Avoid double compensation.

## Fit and assembly

- Distinguish target clearance from manufacturing variation. A 10 mm pin with 0.20 mm radial gap needs a 10.40 mm bore before process correction. Worst diametral gap = smallest finished bore minus largest finished pin. Compare half that gap with worst relative center offset for circular mates. Include positional error, tilt, shrinkage and thermal growth. For long patterns consider one locating hole and a slot along the expansion direction only if allowed.
- For a loose slide trial compare 0.15, 0.25 and 0.35 mm **per side** using the real wall, depth, orientation and profile. Test print-in-place joints separately for fused first layers and trapped supports. For a modeled 4.50 bore measuring 4.32, trial a +0.18 mm diameter correction to target 4.50 finished. Keep pitch fixed. Do not scale the whole part. Check repeat measurements before transferring corrections.
- Distinguish clearance, thread, insert and press fits. Use actual hardware drawings for head, washer, nut, driver sweep, engagement, insert pilot, boss and tip clearance. Verify remaining floor and edge material at the largest recess. Keep clamp faces flat. For repeated service consider captive nuts or inserts. For snaps include root radius, travel stop and room for flex. Test fatigue and retention.
- For enclosures verify lid sweep, port offsets, plugs, cable bend, ventilation and assembly sequence. For fixtures distinguish locating from clamping and allow part removal.

## Utilities

Run from the skill directory with Python 3.9+ and a writable output path. Example for a light-duty flat tie with three 4.5 mm clearance holes on 50 mm centers, 8 mm end margins to center, 16 mm width and 4 mm thickness:

    python3 scripts/link.py /tmp/link.stl --pitch 50 --diameters 4.5 4.5 4.5
    python3 scripts/check.py /tmp/link.stl --size 116 16 4 --bore 0 0 4.5 --bore 50 0 4.5 --bore 100 0 4.5

For a vertical-hole test strip use --pitch 12 --margin 6 --width 12 --diameters 4.3 4.5 4.7 and match the real depth. Read left to right from the first center at the origin. Mark the order before lifting the strip. Include the script and exact command when using it as source.

The checker expects one connected outer shell in binary STL, mm, exact shared vertices. It screens edge pairing, winding, volume, dimensions and sampled circular wall geometry. It cannot exclude all self-intersections, internal obstructions, weak regions or print failures. Use CAD sections and slicer inspection as well. Handle sealed cavities and multi-body models with a solid-aware checker.

## Design references

- [Autodesk Fusion sketch constraints](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-FULLY-DEFINE-CONSTRAIN-SKETCH.htm)
- [Prusa FFF design, orientation and fit](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)
- [CadQuery solid and export API](https://cadquery.readthedocs.io/en/latest/classreference.html)
- [Bambu Studio machine and process profiles](https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL) — resolve inherited defaults and machine overrides in the installed version.
