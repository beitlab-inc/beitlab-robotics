# 2. Design the base, yoke and pen holder

**Goal:** author eight ordered solid features in three parts. Use the manual
project. Do not add purchased servos yet. All dimensions below are millimetres.

## Read the coordinate system first

The XY plane has normal +Z. XZ has normal −Y. YZ has normal +X. A Forward
extrusion follows that normal. The Offset X/Y/Z fields locate a sketch in the
part's own coordinates; they are not camera positions. In YZ, Width is local U
along Y and Height is local V along Z.

A part needs one connected solid. Adding an ear that only floats above the floor
will fail; these ears start exactly at Z 3, on top of the 3 mm floor. A cut needs
existing material, so make each outer shape before its bore. Reset all offsets
explicitly: a new feature can inherit the preceding feature's values.

## Do it yourself: make the base
1. Choose **Add part** and name it `base`. Keep Add material, Rectangle and XY. Set Width 64, Height 54 and offsets (0,0,0).

   ![Base sketch: XY rectangle64 × 54 at local zero.](assets/pan-tilt/cad-base-1.jpg)

2. Choose **Finish sketch**. Set Depth 4 and Forward, then **Apply**. Apply updates the draft; it is not a project commit.

   ![A Forward 4 extrusion makes the base plate.](assets/pan-tilt/extrude-base-1.jpg)

## Do it yourself: make the yoke
1. Choose **Add part**, name it `pan_yoke`, and use an XY additive rectangle40 × 36 at (0,0,0).

   ![The yoke starts as its own 40 × 36 floor.](assets/pan-tilt/cad-pan_yoke-1.jpg)

2. Finish the sketch, set Forward depth 3 and Apply.

   ![The floor is 3 mm thick.](assets/pan-tilt/extrude-pan_yoke-1.jpg)

3. Select pan_yoke and choose **Add feature**. Add an XY rectangle26 × 3 at (0,−16.5,3).

   ![The first ear begins on the floor and spans Y−18 to −15.](assets/pan-tilt/cad-pan_yoke-2.jpg)

4. Finish, use Forward depth 30 and Apply. The ear reaches local Z 33.

   ![An additive30 extrusion forms the first connected ear.](assets/pan-tilt/extrude-pan_yoke-2.jpg)

5. Add the second XY rectangle26 × 3 at (0,+16.5,3). Keep the positive sign on Y.

   ![The second ear is symmetric across Y 0.](assets/pan-tilt/cad-pan_yoke-3.jpg)

6. Finish, use Forward depth 30 and Apply.

   ![The second ear has the same height.](assets/pan-tilt/extrude-pan_yoke-3.jpg)

7. Add a **Cut material** circle, diameter 12, on XZ with offset (0,18,23). This locates the horizontal tilt axis.

   ![XZ has normal−Y: this bore passes across both ears.](assets/pan-tilt/cad-pan_yoke-4.jpg)

8. Finish, use Forward depth 36 and Apply. Read the feature order: floor, ear, ear, cut. The bore is nominal teaching geometry, not a qualified servo spline.

   ![Forward 36 cuts from Y+18 to Y−18 through both ears.](assets/pan-tilt/extrude-pan_yoke-4.jpg)

## Do it yourself: make the holder envelope
1. Choose **Add part**, name it `pen_holder`, and add a YZ rectangle24 × 18 at (0,0,0).

   ![The YZ back plate has width alongY and height alongZ.](assets/pan-tilt/cad-pen_holder-1.jpg)

2. Finish, use Forward depth 8 and Apply. This extends the plate along +X.

   ![The holder back plate occupies X 0 through8.](assets/pan-tilt/extrude-pen_holder-1.jpg)

3. Add an additive YZ circle, diameter 18, at (8,0,0).

   ![The sleeve begins at the front of the back plate.](assets/pan-tilt/cad-pen_holder-2.jpg)

4. Finish, use Forward depth 30 and Apply. It touches the back plate and ends at X 38.

   ![The sleeve and back plate fuse into one part.](assets/pan-tilt/extrude-pen_holder-2.jpg)

5. Add a YZ **Cut material** circle, diameter 12, at (0,0,0).

   ![The bore is on the holder axis and passes through the entire part.](assets/pan-tilt/cad-pen_holder-3.jpg)

6. Finish, use Forward depth 38 and Apply. Read the three-feature history. This envelope locates a separately measured sliding pen insert; it does not implement its spring or retention.

   ![The nominal12 bore leaves an annular sleeve and a mounting back plate.](assets/pan-tilt/extrude-pen_holder-3.jpg)

The loose parts overlap around zero before assembly. Do not move sketches to
hide that overlap. Add the joints in lesson 3 before the complete CAD build.
The [mechanism reference](downloads/features-mechanism.json) includes those joints;
compare its features now, rather than pasting it and skipping the exercise.

## Repeat with Beitlab AI

> Use the exact three parts and eight ordered features from the course mechanism
> reference. First propose cad/features.json with joints empty and loose positions/
> rotations zero. Preserve editable feature-cad/2, all planes, offsets and depths.
> Do not add Python, a board or hardware. Explain why XZ Forward goes towards−Y
> and YZ Forward goes towards+X. Leave the full CAD build until I add the joints.
> Propose only the intended file for central review.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

Review dimensions and units, including the XZ bore's positive Y 18 start and the
holder sleeve's X 8 start. An AI screenshot of the right silhouette is insufficient:
you must be able to reopen and edit its eight features in the same workshop.

## Check your result

Exactly three designed parts: base has one feature; pan_yoke has four; pen_holder
has three. All loose positions/rotations remain zero. The file remains editable.

Next: [assemble the pan and tilt joints](03-assembly-model.md).
