# 9. CAD tools in small exercises

These optional exercises extend the plate workflow without changing the core
course. Make a separate practice project or a deliberate saved checkpoint first.
Use the manual tool, then ask AI for the same smallest source change. Build and
inspect each operation before adding the next one.

## Draw instead of typing a primitive

1. Add a practice part and choose **Draw center rectangle**.

   <!-- step-shot:09-cad-recipes--draw-instead-of-typing-a-primitive--1 -->

   ![Add a practice part and choose the centre-rectangle drawing tool.](assets/steps/09-cad-recipes--draw-instead-of-typing-a-primitive--1.jpg)

   <!-- /step-shot -->

2. Click a centre, then an opposite corner. Set width and height numerically to
   60 and 40 mm afterward; approximate mouse placement is only the first draft.

   <!-- step-shot:09-cad-recipes--draw-instead-of-typing-a-primitive--2 -->

   ![Draw approximately, then enter exact 60 × 40 mm dimensions.](assets/steps/09-cad-recipes--draw-instead-of-typing-a-primitive--2.jpg)

   <!-- /step-shot -->

3. Click **Dimension** (shortcut D where available), select a dimension and set
   its exact number. A fixed dimension protects against accidental drag edits.

   <!-- step-shot:09-cad-recipes--draw-instead-of-typing-a-primitive--3 -->

   ![Set a precise dimension and keep it fixed against dragging.](assets/steps/09-cad-recipes--draw-instead-of-typing-a-primitive--3.jpg)

   <!-- /step-shot -->

4. Try dragging a handle, then **Undo sketch** and **Redo sketch**.

   <!-- step-shot:09-cad-recipes--draw-instead-of-typing-a-primitive--4 -->

   ![Sketch Undo/Redo works inside the active sketch before Apply.](assets/steps/09-cad-recipes--draw-instead-of-typing-a-primitive--4.jpg)

   <!-- /step-shot -->

5. Finish sketch, extrude 8 mm and Apply. Workshop Undo/Redo now refers to applied
   draft operations, which is a separate history from sketch Undo/Redo.

   <!-- step-shot:09-cad-recipes--draw-instead-of-typing-a-primitive--5 -->

   ![Apply the 8 mm extrusion; workshop Undo/Redo is a separate draft history.](assets/steps/09-cad-recipes--draw-instead-of-typing-a-primitive--5.jpg)

   <!-- /step-shot -->

AI prompt: “Propose a 60×40 mm XY rectangle, depth 8 mm, with its width fixed
against dragging. Explain which metadata keeps it editable; preserve other parts.”

## Outline, polygon and horizontal/vertical constraints

1. In another practice sketch choose **Draw line outline**. Click four corners
   and finish the outline. Shift aligns a line segment while drawing.

   <!-- step-shot:09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--1 -->

   ![Finish a closed four-edge outline; aligned edges infer H/V constraints.](assets/steps/09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--1.jpg)

   <!-- /step-shot -->

2. Select an edge and add **Horizontal** or **Vertical** as appropriate.

   <!-- step-shot:09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--2 -->

   ![Select an edge and apply the supported horizontal constraint.](assets/steps/09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--2.jpg)

   <!-- /step-shot -->

3. Move a corner: connected constrained edges should retain the equal coordinate.

   <!-- step-shot:09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--3 -->

   ![Moving a vertex propagates equal coordinates along constrained edges.](assets/steps/09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--3.jpg)

   <!-- /step-shot -->

4. Enter exact vertex coordinates in the inspector for a controlled shape.

   <!-- step-shot:09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--4 -->

   ![Enter numeric vertices for an exact closed profile.](assets/steps/09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--4.jpg)

   <!-- /step-shot -->

5. Undo a change, redo it, then finish and extrude.

   <!-- step-shot:09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--5 -->

   ![Finish the constrained profile and apply its solid feature.](assets/steps/09-cad-recipes--outline-polygon-and-horizontal-vertical-constraints--5.jpg)

   <!-- /step-shot -->

These are closed-profile tools with numeric locks and H/V constraints. They are
not a general multi-entity CAD solver. Do not expect an unsupported spline,
open curve or arbitrary constraint to become a valid solid. Changing topology
can clear incompatible constraints; inspect them again after removing a vertex.

AI prompt: “Explain the saved polygon's H/V constraints and propose one vertex
change that preserves them. Do not replace the part or claim a complete constraint solver.”

## Circle and three-point circle

A centre/diameter circle is best for a known bore. A three-point circle is useful
when three measured points on its circumference are known. Pick three non-collinear
points, then verify the resulting diameter numerically. Three points on one
straight line cannot define a finite circle.

Practice a diameter-8 through cut in an 8 mm plate. Set all offsets explicitly:
a new feature can inherit the previous feature's position. Reset them to zero
when you want a centred bore.

## Slot, mirror and profile offset

Try a closed rounded slot on an isolated practice plate. Define its width and
length numerically and ensure it remains inside the plate before cutting through.
Use supported U/V mirror controls to reflect a profile. Mirroring a sketch does
not automatically mirror all parts and joints in the assembly.

A supported primitive profile offset expands/contracts that profile. It is not
an extrusion depth. Polygon offset can be disabled with an explanation; do not
substitute a different tool without checking what it changes.

AI prompt: “Add one centred slot cut to this practice plate, preserving one
valid solid. State its exact dimensions and offset before proposing the source.”

## Linear and circular patterns

Use a separate project for each independent plate exercise. Parts left on top
of one another can fail full-project collision checks even when you isolate
one part for viewing. Isolation changes the view; it does not remove other solids.

1. Make one diameter-4 cut in a 60×40×8 mm practice plate at (−20,−10,0).

   <!-- step-shot:09-cad-recipes--linear-and-circular-patterns--1 -->

   ![Make a diameter-4 through cut at (−20,−10) on the 8 mm practice plate.](assets/steps/09-cad-recipes--linear-and-circular-patterns--1.jpg)

   <!-- /step-shot -->

2. Add a **linear pattern** to that feature with count 2 and 40 mm spacing along
   X. Inspect holes at X = −20 and +20, Y = −10.

   <!-- step-shot:09-cad-recipes--linear-and-circular-patterns--2 -->

   ![Linear pattern: two instances, 40 mm step along sketch U (X).](assets/steps/09-cad-recipes--linear-and-circular-patterns--2.jpg)

   <!-- /step-shot -->

3. For a circular exercise use a separate plate and a diameter-4 bore at radius
   12 mm from its centre. Pattern four copies at 90° about its centre.

   <!-- step-shot:09-cad-recipes--linear-and-circular-patterns--3 -->

   ![Circular pattern: four holes about the origin, giving 90° spacing.](assets/steps/09-cad-recipes--linear-and-circular-patterns--3.jpg)

   <!-- /step-shot -->

4. Inspect every copy and the native solid preview, then save/build.

   <!-- step-shot:09-cad-recipes--linear-and-circular-patterns--4 -->

   ![Inspect the four holes in the circular-pattern plate. Keep each independent exercise in its own project before a full build.](assets/steps/09-cad-recipes--linear-and-circular-patterns--4.jpg)

   <!-- /step-shot -->

The pattern repeats a supported extrusion feature, not the whole robot. Avoid
copies outside the part, self-intersecting profiles and zero spacing. Counts
and geometry have bounded limits; use the form's actual validation messages.

AI prompt: “Propose a four-hole circular cut pattern of diameter 4 mm at radius
12 mm, 90° spacing, through this 8 mm plate. Preserve the exterior and show all
four intended centres.”

## Fillet and chamfer

Select supported edge groups on a practice solid and try a 1 mm fillet or chamfer.
Preview the native solid before applying. Edge treatment is an ordered feature:
a later bore or extrusion can change which edges exist. A radius too large for
the remaining material may fail legitimately. Reduce it or choose the intended
edge group instead of ignoring the failure.

AI prompt: “Propose a 1 mm outside-edge chamfer on this plate using the supported
feature format. Identify the edge group and preserve the bore diameters.”

## Revolve

A revolution turns a closed profile around an in-plane axis. In a separate practice
part use a rectangle next to the chosen U/V axis, choose **Tool → Revolve**, check
the axis offset and angle, then preview. For a full turn use 360°. The shape must
remain one valid connected solid, without an unintended self-intersection.

Do not use a disconnected revolved boss as an extra island in an existing plate.
If it should be a separate purchased component, keep it separate and classified
correctly instead of pretending it is printable material.

## Start a feature on a face

Open the native solid preview for a practice part. Pick a supported principal
planar face, then start an additive boss or subtractive pocket from it. Check
the highlighted face and sketch normal before applying. **Through part** sets
a cut depth to the current far side; it is not an unlimited future cut.

Where **Measure from → Minimum face bounds** is offered, the dimensions start
at that face's full minimum bounds. Switching to **Part origin** changes the
measurement reference, not the intended physical point. Cylindrical or oblique
surfaces are not a general arbitrary-face sketch plane.

AI prompt: “Explain the selected face's coordinate system. Propose one centred
boss on its principal planar face, without changing the part placement or holes.”

## Purchased hardware and OpenBuilds

A purchased screw, servo or board can be visible in CAD and contribute to the BOM
and mass. It should remain purchased hardware, outside the designed-parts printable
ZIP. The supported standard library and licensed OpenBuilds parts have their own
IDs, dimensions, source notes and placement fields. Copy actual IDs and named
mounting datums from the library, not a guessed product name.

In editable feature CAD, hardware placements are preserved while you edit the
manufactured parts. Advanced placement can require editing the supported source;
there is not a universal drag-and-drop electronics design tool. Inspect the
installed BOM and source licenses before ordering or redistributing anything.

AI prompt: “Find a supported library part for this purchased component. Show its
actual ID and dimensional source, state unknown fit values, and propose a host-bound
placement. Keep it purchased and excluded from printable parts.”

## Check your result

For each exercise record the feature, dimensions, local frame and native build
outcome. Reload the saved project and verify it stays editable. Compare manual
and AI-assisted source changes, including any extra features the AI proposed.
No exercise establishes printed fit, load capacity or hardware operation.
