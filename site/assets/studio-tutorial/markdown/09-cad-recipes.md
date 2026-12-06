# 9. Practise Studio CAD on a mounting plate

Use a separate practice project so extra solids do not interfere with the main
pan–tilt assembly. A view's Isolate action hides other parts; it does not remove
them from a full-project collision check. Keep a single independent plate per
practice project before a full build.

## Do it yourself: small sketch exercises
1. Add a practice plate, choose **Draw center rectangle**, draw approximately and enter exact64 × 54 mm dimensions. Keep XY and zero offsets.

   ![Draw approximately, then enter dimensions; screen pixels are not millimetres.](assets/pan-tilt/recipe-rectangle.jpg)

2. Use **Dimension**, set an exact dimension, then try sketch Undo/Redo. A numeric lock prevents an accidental drag changing the supported value; it is not a universal constraint solver.

   ![The active sketch has its own numeric constraints and Undo/Redo.](assets/pan-tilt/recipe-dimension.jpg)

3. In a fresh practice part choose **Draw line outline**, make a closed rectangle and Finish line outline. Inspect its ordered vertices.

   ![A valid polygon must close without crossing its edges.](assets/pan-tilt/recipe-outline.jpg)

4. Choose an edge in **Sketch edge**, apply Horizontal or Vertical, and move a connected vertex. Inspect how equal coordinates propagate. Finish and extrude only after checking the profile.

   ![Supported H/V constraints preserve edge alignment during vertex edits.](assets/pan-tilt/recipe-constraint.jpg)

5. On an independent64 × 54 × 4 plate, cut one diameter 3 hole at(−26,−21,0), Forward 4. Add a linear pattern with2 instances and StepU 52, StepV 0.

   ![Two nominal mounting holes are spaced52 mm across the plate.](assets/pan-tilt/recipe-pattern.jpg)

6. Preview the native solid and inspect every hole before saving/building. A second row can be a separate cut pair atY+21; keep the same source and measured hardware pattern when designing real mounts.

   ![Native preview verifies the actual solid rather than just the sketch outline.](assets/pan-tilt/recipe-preview.jpg)

## Circular patterns, slots and three-point circles

A circular pattern repeats a feature about its declared localU/V centre. For four
copies at radius 10, use an independent plate, a diameter 3 cut at(X 10,Y 0), count 4
and centre(0,0). Verify all copies fit inside the part and do not cross the edge.
A linear StepU is along the sketchU axis, which is not always worldX.

A rounded slot needs an overall length greater than its width. Enter its dimensions
and verify that a cut removes material while leaving one connected solid. A
three-point circle needs three non-collinear points. For the course's known bore,
centre/diameter is the simpler choice. Neither tool measures your physical pen.

## Mirror, offsets, revolves and edge finishing

U/V mirror reflects the supported profile, not the whole robot's joint tree.
A profile offset expands/contracts the sketch; it is not extrusion depth. Some
polygon offsets are explicitly unsupported. Revolve uses a closed section and a
supported axisU/V, which must not cross the section's interior. A full revolution
is360°, not an instruction to turn the physical servo360°.

Fillet and chamfer are ordered solid features. Start with a small radius/distance,
select the intended edge rule and inspect the native result. They can fail when
they consume a thin wall or conflict with later cuts. A pretty rounded model
still needs actual strength, fabrication and clearance evidence.

## Sketch on a real face

Use Sketch on face after previewing the current native solid. Pick a supported
planar face and inspect the resulting local frame before adding/cutting. If you
choose an isolated part, keep its local dimensions distinct from its assembly
placement. Applying a face feature changes the draft; preview and Save are separate.
Read any “draft changed” warning rather than reusing a stale picked face.

## Purchased parts and dimensions

Library screws, MG90S servos, bearings and OpenBuilds parts are purchased geometry.
Keep source/license information and exclude them from the printable parts ZIP.
A matching model name or body envelope does not qualify a spline, hole pattern,
servo current or bearing arrangement. Use actual library IDs and named datums.

## Repeat with Beitlab AI

> In this independent practice project, propose only a64×54×4 plate with two
> diameter 3 through holes atX±26,Y−21. Keep editable feature-cad/2 and a linear
> pattern with2 instances and52 mm spacing. Explain its local plane and ordered
> operations. Do not change my main pan–tilt project or invent a measured MG90S
> hole pattern. Let me inspect the source and native result before applying it.

For other tools, ask for one operation at a time and retain the same manual
acceptance check: source dimensions, native solid, saved revision and honest limits.

Next: [feature reference](10-feature-reference.md).
