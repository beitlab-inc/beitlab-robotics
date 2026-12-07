# 2. Design the base, yoke and pen holder in beitlab CAD

Build three bodies with eight sketch and extrusion pairs. The practice file supplies their sketch planes, profiles and target bodies. You set the final dimensions in beitlab CAD and verify that the cuts pass through the intended bodies. Use a fresh course project for this exercise.

## Load the practice model

1. Open the [beitlab CAD practice source](downloads/bettercad/practice.json) in your browser and copy the entire JSON document. In your manual project's **Files**, select `cad/bettercad.json`, click in its editor and replace the contents. Enter “Start the MG90S extrusion exercise” in **Change note**, then choose **Save (commit)**.

   ![Files opens the editable beitlab CAD model and records an explicit source revision.](assets/pan-tilt/bc-file-edit.jpg)

2. Open **CAD** and its editor. The timeline contains eight pairs. Point at a timeline icon to read its name. A sketch defines a closed profile on a plane. Its following extrusion turns the profile into a new body, joins it to an existing body or cuts material away.

   ![The timeline starts with the base sketch and its extrusion.](assets/pan-tilt/bc-workspace.jpg)

## Read the planes first

Every row below uses world coordinates in millimetres. The centre is the centre of the sketch. For XY, width runs along X, height along Y and a positive extrusion goes toward +Z. For XZ the normal is −Y. For YZ, width runs along Y, height along Z and a positive extrusion goes toward +X. The parts start in their assembled positions.

| Timeline sketch | Plane and centre (X, Y, Z) | Profile | Extrusion |
| --- | --- | --- | --- |
| base 1 | XY (0, 0, 0) | Rectangle 64 × 54 | New body, 4 |
| pan_yoke 1 | XY (0, 0, 38) | Rectangle 40 × 36 | New body, 3 |
| pan_yoke 2 | XY (0, −16.5, 41) | Rectangle 26 × 3 | Join yoke, 30 |
| pan_yoke 3 | XY (0, +16.5, 41) | Rectangle 26 × 3 | Join yoke, 30 |
| pan_yoke 4 | XZ (0, 18, 61) | Circle Ø12 | Cut yoke, 36 |
| pen_holder 1 | YZ (0, 0, 61) | Rectangle 24 × 18 | New body, 8 |
| pen_holder 2 | YZ (8, 0, 61) | Circle Ø18 | Join holder, 30 |
| pen_holder 3 | YZ (0, 0, 61) | Circle Ø12 | Cut holder, 38 |

## Finish the parts by hand

1. Double-click **base 1** in the timeline to open its sketch. Inspect the four joined rectangle edges in the sketch plane. Their corners are (−32, −27), (32, −27), (32, 27) and (−32, 27). Choose **Finish sketch**.

   ![The native base sketch opens in beitlab CAD's Sketch tools.](assets/pan-tilt/bc-base-sketch.jpg)

2. Double-click **Extrude base 1**. Keep **New body**, enter **4** in **Distance**, then press Enter or choose **OK**. The result is the stationary base plate. Use the same edit action for each following extrusion.

   ![The base plate is a one-sided 4 mm extrusion.](assets/pan-tilt/bc-base-1.jpg)

3. Set **Extrude pan_yoke 1** to **3 mm**. Confirm **New body** so the yoke can later rotate separately from the base. Its floor spans Z 38–41.

   ![The yoke floor has its own body and a 3 mm depth.](assets/pan-tilt/bc-pan_yoke-1.jpg)

4. Set **Extrude pan_yoke 2** to **30 mm**. Confirm **Join** targets the yoke. The ear starts at the top of the floor, at Y −16.5.

   ![The first ear joins the floor and reaches Z 71.](assets/pan-tilt/bc-pan_yoke-2.jpg)

5. Set **Extrude pan_yoke 3** to **30 mm**. Its sketch is on the opposite side at Y +16.5. Both ears now stand the same height.

   ![The second ear joins the same body on the opposite side.](assets/pan-tilt/bc-pan_yoke-3.jpg)

6. Set **Extrude pan_yoke 4** to **36 mm**. Confirm **Cut** targets the yoke. Starting at Y +18 on XZ and moving −36 along Y puts a nominal Ø12 hole through both ears at world Z 61.

   ![The XZ bore cuts both ears along the future tilt axis.](assets/pan-tilt/bc-pan_yoke-4.jpg)

7. Set **Extrude pen_holder 1** to **8 mm**. Its YZ rectangle creates the third body. Positive distance follows +X.

   ![The holder begins with an independent 8 mm backing plate.](assets/pan-tilt/bc-pen_holder-1.jpg)

8. Set **Extrude pen_holder 2** to **30 mm**. The Ø18 sleeve joins the backing plate at X 8 and extends to X 38.

   ![The sleeve grows outward from the plate toward positive X.](assets/pan-tilt/bc-pen_holder-2.jpg)

9. Set **Extrude pen_holder 3** to **38 mm**. The Ø12 cut starts at X 0, passes through the plate and opens the far end of the sleeve. Confirm the operation, then press **Ctrl+S** (⌘S on macOS) in beitlab CAD to save the project.

   ![The final cut reaches the sleeve end and leaves a hole for the sliding insert.](assets/pan-tilt/bc-pen_holder-3.jpg)

The finished parts should match the [solids checkpoint](downloads/bettercad/parts.json). Compare feature names, operation, target body and distance. The yoke and holder each remain a single connected solid. The geometry locates a separate sliding pen insert. It still needs a measured spring, guide and retention.

## Repeat with Beitlab AI

Load the same practice source in your AI project. Then send this brief.

> Read cad/bettercad.json and use cad_edit on this beitlab CAD timeline. Set the eight extrusion distances, in order, to 4, 3, 30, 30, 36, 8, 30 and 38 mm. Keep each sketch, body, join/cut target, plane and axis. Explain which cuts form the yoke bore and the through bore in the holder. Show the proposed CAD edit for my review.

Inspect the proposal and apply the changes you intend to keep. Reopen the timeline and compare the same eight distances. The downloadable checkpoint is also available for students completing the course without AI.

Next: [assemble pan and tilt](03-assembly-model.md).
