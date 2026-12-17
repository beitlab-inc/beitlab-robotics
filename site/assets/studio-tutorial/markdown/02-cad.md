# 2. Build the three parts of a pan–tilt pen head

Open your pen project from [lesson 1](01-start.md) or the [first robot guide](guides/getting-started.md). You will make a stationary base, a turning yoke with two ears, and a tilting holder for a sliding pen. Each moving part needs its own solid. At the home pose the pen points along +X, the ears sit on either side of it along Y, and Z points up.

**Already have a base?** Check its size against the first row below. Continue at step 3 under [Build by hand](#build-by-hand-from-an-empty-editor), or [ask Beitlab AI to add the other parts](#build-the-same-solids-with-beitlab-ai).

## Read the planes first

All lengths are in millimetres. A Library box starts with its bottom face centred on its local origin. A cylinder starts with its bottom circular face centred there and grows along local +Z. Enter **Size** in the shape's own axes, rotate the shape about its origin, then use **Position** to place that origin in the world. A cylinder's W and D are both its diameter. These are the eight shapes you will add.

| Shape | Size W × D × H | World position X, Y, Z | Rotation | Result |
| --- | --- | --- | --- | --- |
| Box, `base` | 64 × 54 × 4 | 0, 0, 0 | 0° | Base, Z 0–4 |
| Box, `pan_yoke` | 40 × 36 × 3 | 0, 0, 38 | 0° | Yoke floor, Z 38–41 |
| Box, `ear_near` | 26 × 3 × 30 | 0, −16.5, 41 | 0° | Ear, Y −18 to −15 |
| Box, `ear_far` | 26 × 3 × 30 | 0, +16.5, 41 | 0° | Ear, Y 15–18 |
| Cylinder, `ear_bore_tool` | 12 × 12 × 36 | 0, 18, 61 | X +90° | Ø12 across both ears, towards −Y |
| Box, `pen_holder` | 8 × 24 × 18 | 4, 0, 52 | 0° | Holder backing, X 0–8 |
| Cylinder, `sleeve` | 18 × 18 × 30 | 8, 0, 61 | Y +90° | Sleeve, X 8–38 |
| Cylinder, `pen_bore_tool` | 12 × 12 × 38 | 0, 0, 61 | Y +90° | Ø12 along +X through backing and sleeve |

## Build by hand from an empty editor

1. Open **CAD** in the manual project. Open **Library** and choose **Box**. The editor adds one solid and selects it in **Browser**. A new shape can arrive beside an existing shape, so check all three Position fields every time.

   ![Library shows the Box and Cylinder commands used to construct the pen head.](assets/pan-tilt/current-native-library.jpg)

2. Right-click the new body in Browser, choose **Rename**, type `base` and press Enter. With the body selected, set **Size** W **64**, D **54**, H **4**, then **Position** X **0**, Y **0**, Z **0**. Press Tab after each value to commit it. Leave the three **Rotation** fields at 0°. Click **Fit** to frame the plate. Its bottom corners span X ±32 and Y ±27.

   ![The selected base plate has a width of 64, a depth of 54 and a height of 4 mm.](assets/pan-tilt/current-native-base.jpg)

3. Choose **Library → Box** again. Rename the body `pan_yoke`. Set W/D/H to **40 / 36 / 3** and X/Y/Z to **0 / 0 / 38**. Use Fit if the floor is outside the view. The space between the base and the floor is intentional. The pan-axis reference will be at the centre of the floor's underside.

   ![The yoke starts as a separate floor positioned 38 mm above world zero.](assets/pan-tilt/current-native-floor.jpg)

4. Add a box named `ear_near`. Set W/D/H to **26 / 3 / 30** and X/Y/Z to **0 / −16.5 / 41**. Its bottom rests on the floor and its outside face is flush with the floor edge at Y −18.

   ![The first upright ear meets the floor along its negative-Y edge.](assets/pan-tilt/current-native-ear-near.jpg)

5. Add a second box named `ear_far` with the same **26 / 3 / 30** size. Set X/Y/Z to **0 / 16.5 / 41**. Both ears reach Z 71, with a 30 mm clear gap between their inner faces.

   ![The second upright has the same size, on the opposite edge of the floor.](assets/pan-tilt/current-native-ear-far.jpg)

6. In Browser select `pan_yoke` first. Hold Shift while clicking `ear_near` and `ear_far`. Open **Combine**, choose **Join** and clear **Keep tools**. Check that the panel says the two bodies go **into pan_yoke**, then click **Combine** in the panel. The target you select first gives the result its name.

   ![The Combine preview joins the two ears to the selected yoke floor.](assets/pan-tilt/current-native-join-ears.jpg)

7. Choose **Library → Cylinder**. Rename it `ear_bore_tool`. Enter W/D/H **12 / 12 / 36**, Rotation X/Y/Z **90 / 0 / 0** and Position X/Y/Z **0 / 18 / 61**. Think of this cylinder as a drill that starts on the outer face of one ear and ends on the outer face of the other.

   ![The Ø12 cutter runs from Y +18 towards Y −18 at the tilt-axis height.](assets/pan-tilt/current-native-ear-tool.jpg)

8. Select `pan_yoke`, then Shift-click `ear_bore_tool`. Open **Combine → Cut**. Choose **No gap** and clear **Keep tools**. Check that the cylinder is cut **out of pan_yoke** and confirm **Combine**. Look through the two openings along Y.

   ![The cut preview uses the yoke as the target and the crosswise cylinder as its tool.](assets/pan-tilt/current-native-cut-ears.jpg)

9. Add a box named `pen_holder`. Set W/D/H to **8 / 24 / 18**, X/Y/Z to **4 / 0 / 52**, and leave Rotation at zero. That X position puts the back face at X 0 and the front at X 8. Keep this body separate from the yoke so the pen can tilt.

   ![The holder backing sits between the yoke ears and remains a separate body.](assets/pan-tilt/current-native-holder.jpg)

10. Add a cylinder named `sleeve`. Enter W/D/H **18 / 18 / 30**, Rotation X/Y/Z **0 / 90 / 0**, Position X/Y/Z **8 / 0 / 61**. This time the cylinder extends along +X, starting on the face of the backing.

    ![The outer sleeve points along positive X from the holder backing.](assets/pan-tilt/current-native-sleeve.jpg)

11. Select `pen_holder`, Shift-click `sleeve`, and choose **Combine → Join**. Clear **Keep tools**, check that the sleeve goes **into pen_holder**, and confirm.

    ![Join makes the backing and its outer sleeve one moving body.](assets/pan-tilt/current-native-join-sleeve.jpg)

12. Add a cylinder named `pen_bore_tool`. Enter W/D/H **12 / 12 / 38**, Rotation X/Y/Z **0 / 90 / 0**, Position X/Y/Z **0 / 0 / 61**. It begins 8 mm farther back than the sleeve and reaches the same outer end.

    ![A Ø12 cylinder spans the complete depth of both the backing and sleeve.](assets/pan-tilt/current-native-pen-tool.jpg)

13. Select `pen_holder`, Shift-click `pen_bore_tool`, and choose **Combine → Cut**. Choose **No gap**, clear **Keep tools** and confirm. The nominal sleeve wall is **3 mm**, half the difference between its 18 mm outside diameter and 12 mm bore.

    ![The last Combine operation cuts the pen passage through the holder.](assets/pan-tilt/current-native-cut-sleeve.jpg)

14. Click **Fit**, orbit around the mechanism, and look into the holder from its free end. Browser should show exactly `base`, `pan_yoke` and `pen_holder` as the resulting bodies. Save with **Ctrl+S** or **⌘S** inside the editor. Keep this project for [lesson 3](03-assembly-model.md).

    ![The manual project contains the three completed, independently selectable bodies.](assets/pan-tilt/current-native-three-solids.jpg)

## Build the same solids with Beitlab AI

1. Open **Beitlab AI → Build for me**. Paste the brief below, including the dimensions. If you already have a base, keep it and check that the proposal adds only the yoke and holder. Review any changes to the [requirements](guides/getting-started.md#chat) before starting the new parts.

   > Build the three parts of my pan–tilt pen in Beitlab CAD. If a matching base exists, reuse it and skip the first step. If it differs, ask me before changing it. All lengths are in mm and all points are world X, Y, Z.
   >
   > - base: XY rectangle 64 × 54 centred at (0, 0, 0), extruded 4 along +Z (Z 0 to 4). New body base.
   > - Yoke floor: XY rectangle 40 × 36 centred at (0, 0, 38), extruded 3 along +Z (Z 38 to 41). New body pan_yoke.
   > - Near ear: XY rectangle 26 along X × 3 along Y centred at (0, −16.5, 41), extruded 30 along +Z (Y −18 to −15, Z 41 to 71). Join into pan_yoke.
   > - Far ear: XY rectangle 26 × 3 centred at (0, 16.5, 41), extruded 30 along +Z (Y 15 to 18). Join into pan_yoke.
   > - Ear bore: XZ circle Ø12 centred at (0, 18, 61), extruded 36 towards −Y (Y 18 to −18). Cut from pan_yoke.
   > - Holder backing: YZ rectangle 24 along Y × 18 along Z centred at (0, 0, 61), extruded 8 along +X (X 0 to 8). New body pen_holder.
   > - Sleeve: YZ circle Ø18 centred at (8, 0, 61), extruded 30 along +X (X 8 to 38). Join into pen_holder.
   > - Pen bore: YZ circle Ø12 centred at (0, 0, 61), extruded 38 along +X (X 0 to 38). Cut from pen_holder.
   >
   > Keep base, pan_yoke and pen_holder as three separate bodies. Report the body count, each body's volume and both bore directions, and leave the proposed edit for my review.

   ![The assisted project has the complete pan–tilt brief, with all eight dimensioned steps, staged in its chat input.](assets/pan-tilt/current-native-ai-solids.jpg)

2. Send the brief when you want to use AI credits. When the CAD proposal is ready, open `cad/beitlab-cad.json`, read the summary and inspect the file changes. Check each target, plane, origin and distance against the table. A sketch on XZ at world Y +18 uses plane offset **−18**, since the XZ normal points towards −Y. If a cut misses a solid or the pen bore stops short, ask for a correction. Choose **Apply what I kept** once the proposal matches, reopen CAD, and perform the three-body check above. The screenshot shows a scripted README proposal using the same review controls. In this exercise, inspect your proposed `cad/beitlab-cad.json`.

   ![Studio shows a scripted README proposal in the same panel used to review cad/beitlab-cad.json.](assets/pan-tilt/current-review-proposal.jpg)

Download the [three bodies as built by hand](downloads/beitlab-cad/manual-parts.json) to inspect or resume the Library and Combine procedure in a fresh project. For an independent check, open the [equivalent sketch-and-extrusion reference](downloads/beitlab-cad/parts.json) in a separate inspection project. Its eight sketch and extrusion pairs describe the same geometry. Compare the parts by dimensions and axes. The manual tree records the boxes, cylinders and Combine operations used to make them. The dimensions locate a sliding pen insert. The actual pen, guides, spring, retention and servo mounting hardware need measured clearances before fabrication.

Next: [assemble pan and tilt](03-assembly-model.md).
