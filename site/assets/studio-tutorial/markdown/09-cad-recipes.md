# 9. Sketch and extrude a mounting plate from scratch

Open a separate empty **beitlab CAD** project for this exercise. You will draw an XY rectangle and create the same 64 × 54 × 4 mm plate used as the course base. Here you can place the first corner anywhere convenient on XY. In the mechanism the first corner is at (−32, −27) so the plate is centred on the pan origin. Use the positioned sketch in lesson 2 for that assembly.

## Create the plate

1. Open **Browser** in the editor. Expand **Origin**, right-click **XY plane**, and choose **Sketch on the XY plane**. The view turns to face XY and the sketch tools appear.

   ![The XY plane’s context menu starts a sketch in a known coordinate frame.](assets/pan-tilt/bc-plane.jpg)

2. Choose **Rectangle** (R). Click once for the first corner, then move diagonally towards the opposite corner. Enter **64** for Width, press Tab, enter **54** for Height and press Enter. The unit for both fields is millimetres.

   ![Two numeric fields set the rectangle's exact size after its starting point is placed.](assets/pan-tilt/bc-rectangle.jpg)

3. Inspect the **64 mm** and **54 mm** dimension labels. Width and height fix size; an unconstrained corner can still move the whole rectangle. Horizontal and vertical constraints keep the edges aligned with the sketch axes.

   ![The sketch displays its accepted dimensions and constraints.](assets/pan-tilt/bc-dimension.jpg)

4. Press Esc to leave Rectangle, then choose **Finish sketch**. The closed profile becomes **Sketch 1** in the timeline. To revise it later, double-click its timeline icon.

   ![The completed XY profile becomes a feature in the timeline.](assets/pan-tilt/bc-sketch-finished.jpg)

5. Choose **Extrude** (E), click inside the rectangle and keep **New body**. Set **Distance** to **4 mm** and press Enter. If the tool asks for a profile, click in the closed interior.

   ![Extrude uses the closed rectangle as a profile and 4 mm as the distance.](assets/pan-tilt/bc-new-extrude.jpg)

6. Inspect **Extrude 1** and the new body in **Browser**. Orbit to see its thickness; use **Fit** to reframe it. Save to your project with Ctrl+S or ⌘S. A solid of these dimensions occupies 13,824 mm³.

   ![The new extrusion is an editable timeline feature and produces a solid.](assets/pan-tilt/bc-new-body.jpg)

## Use the same skills on the pen assembly

The yoke starts as a second body. Its two **Join** operations add material to the yoke; **Cut** removes material for the bore. **New body** leaves solids separate so joints can move them independently. Compare all eight operations against [lesson 2's dimension table](02-cad.md#read-the-planes-first).

To practise a mounting hole on this separate plate, start a sketch on its top face, choose Circle, mark its centre, enter a diameter of 3 mm, and finish the sketch. Extrude the circular region as a Cut through the plate. The real MG90S fastener diameter, clearance and hole positions require measurements.

A **Pattern** repeats selected geometry; set its direction, count and spacing and inspect the copies. A **Mirror** reflects it across a selected plane. Use **Fillet** or **Chamfer** with a small value on selected edges and inspect the resulting solid. A **Revolve** needs a closed section and an axis. Use **Undo** if a new operation removes a thin wall or breaks the next timeline step.

## Repeat with Beitlab AI

> In my independent beitlab CAD practice project, use cad_edit to add a closed 64 × 54 mm XY rectangle centred at zero. Extrude it 4 mm in +Z as one new body. Explain its bounds and verify its volume. Leave the edit for review. Keep my main pan–tilt project separate.

Compare the accepted dimensions, extrusion operation, body count and volume for both routes before adding holes.

Next: [feature reference](10-feature-reference.md).
