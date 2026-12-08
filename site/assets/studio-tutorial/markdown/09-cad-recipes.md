# 9. Make the same base with a sketch and an extrusion

Open a separate, empty beitlab CAD practice project. In [lesson 2](02-cad.md) you sized a Library box. Here you will draw and constrain the outline yourself, extrude it and centre the result at the same home position. The finished plate spans **X −32 to +32**, **Y −27 to +27** and **Z 0 to 4 mm**.

## Draw and constrain the outline

1. Open **Browser**, expand **Origin**, right-click **XY plane** and choose **Sketch on the XY plane**. The camera faces the sketch. Find the intersection of the two world axes. You will use this visible origin as a repeatable first corner.

   ![The XY plane’s context menu offers Sketch on the XY plane.](assets/pan-tilt/current-native-sketch-plane.jpg)

2. Select **Rectangle** or press **R**. Snap the first click to the origin. Move the pointer diagonally towards **positive X and positive Y**. Enter **64** in **Width**, press Tab, enter **54** in **Height**, then press Enter. Moving into the positive quadrant before typing determines which way the rectangle extends.

   ![After placing the first corner at the origin, the two fields set the width and height in millimetres.](assets/pan-tilt/current-native-sketch-size.jpg)

3. Read the **64 mm** and **54 mm** labels. The closed profile has corners (0, 0), (64, 0), (64, 54) and (0, 54). The origin snap fixes one corner, the horizontal and vertical constraints align the sides, and the two dimensions set the size. If you placed the first corner away from the origin, Undo and repeat before extruding.

   ![The accepted rectangle shows both driving dimensions and the corner on the axes.](assets/pan-tilt/current-native-sketch-dimensions.jpg)

4. Press **Esc** to put down Rectangle, then click **Finish sketch** or press Enter. **Sketch 1** appears in the timeline. A double-click on that feature reopens the outline for editing.

   ![The finished XY profile is recorded as Sketch 1 in the timeline.](assets/pan-tilt/current-native-sketch-finished.jpg)

## Give it thickness and centre it

1. Choose **Extrude** or press **E** and click inside the closed rectangle. Choose **New body**, keep a one-sided extrusion, enter **4 mm** in **Distance**, and confirm. Positive extrusion on this XY plane grows along +Z.

   ![The rectangle is selected for a 4 mm one-sided extrusion into a new body.](assets/pan-tilt/current-native-sketch-extrude.jpg)

2. Select **Body 1** in Browser. In **Position**, enter **X −32**, **Y −27**, **Z 0**, pressing Tab after each changed value. This moves the *body* by half its width and depth so its bottom face is centred at world zero. Right-click Body 1, choose **Rename**, enter `base`, and press Enter. Choose **Fit** and save with **Ctrl+S** or **⌘S**. You now have one 64 × 54 × 4 mm solid of volume **13,824 mm³**, matching the base in the hand-built pen head.

   ![The selected base is centred by its X and Y offsets after the 4 mm extrusion.](assets/pan-tilt/current-native-sketch-centred.jpg)

## Repeat with Beitlab AI

1. Open a second empty practice project. Enter this brief in the assistant. It asks for an equivalent centred sketch directly on XY. It produces the same bounds as the rectangle-and-move method above.

   > Use cad_edit to draw a closed 64 × 54 mm XY rectangle centred at world (0,0). The opposite corners are (−32,−27) and (32,27). Extrude it 4 mm along +Z as one new body named base. State the body's bounding coordinates and volume, and leave the edit for review.

   ![The assistant input contains the dimensions and expected result for the separate plate exercise.](assets/pan-tilt/current-native-ai-plate.jpg)

2. Send the brief when ready to use AI credits. In **Review**, inspect the sketch plane, rectangle, extrusion distance and **New body** operation in the proposed CAD source. After **Apply what I kept**, reopen CAD, inspect the dimensions and build the saved project. Compare the plate's bounds and volume with the manual result. The screenshot shows a scripted README proposal after it was applied. In this exercise, check the saved `cad/beitlab-cad.json`.

   ![The saved state of a scripted README proposal demonstrates the review control used for the CAD edit.](assets/pan-tilt/current-review-saved.jpg)

## Transfer the sketch method to the pen head

The [sketch-and-extrusion parts reference](downloads/beitlab-cad/parts.json) contains eight profile/extrusion pairs. Open it in a separate inspection project if you want to inspect the pen head this way. Double-click a timeline sketch to examine its plane and dimensions. Double-click the following extrusion to inspect its direction, operation and target.

| Profile | Plane and offset along its normal | What the extrusion does |
| --- | --- | --- |
| Base, 64 × 54 rectangle centred at (0, 0) | XY, 0 mm | New body, 4 mm toward +Z |
| Yoke floor, 40 × 36 rectangle centred at (0, 0) | XY, +38 mm | New body, 3 mm toward +Z |
| Ears, 26 × 3 rectangles centred at (0, −16.5) and (0, +16.5) | XY, +41 mm | Join each ear to the yoke, 30 mm toward +Z |
| Ear bore, Ø12 circle centred at (X 0, Z 61) | XZ, **−18 mm**, placing it at world Y +18 | Cut the yoke, 36 mm toward −Y |
| Backing, 24 × 18 rectangle centred at (Y 0, Z 61) | YZ, 0 mm | New body, 8 mm toward +X |
| Sleeve, Ø18 circle centred at (Y 0, Z 61) | YZ, +8 mm | Join to the holder, 30 mm toward +X |
| Pen passage, Ø12 circle centred at (Y 0, Z 61) | YZ, 0 mm | Cut the holder, 38 mm toward +X |

Next: [Studio feature reference](10-feature-reference.md).
