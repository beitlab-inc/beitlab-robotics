# 3. Give the pen head its pan and tilt motions

Open the three-body project you saved in [lesson 2](02-cad.md). The base stays on the table. The yoke and everything it carries turn together when pan changes. The pen holder can also tilt relative to that yoke. You will connect the bodies at their existing home positions, set two precise hinge frames, then build and move the exported model. [Using Beitlab AI? Start with the hinge brief](#repeat-with-beitlab-ai), then come back to the same pose checks.

## Place the two hinge frames

Use these **world coordinates at the CAD home pose**. The tilt hinge lies 23 mm higher than the pan hinge. Positive pan sweeps the pen from +X towards +Y. Positive tilt raises its free end towards +Z. The limits are course settings in degrees. Physical MG90S travel and mounting orientation require calibration.

| Field | Pan | Tilt |
| --- | --- | --- |
| Joint name | `pan` | `tilt` |
| Kind | Hinge (revolute) | Hinge (revolute) |
| Moves | `pan_yoke` | `pen_holder` |
| Hangs from | Base | `pan_yoke` |
| Origin X, Y, Z in mm | 0, 0, 38 | 0, 0, 61 |
| Axis X, Y, Z | 0, 0, 1 | 0, −1, 0 |
| Lower, Upper in degrees | −30, +30 | −20, +20 |

## Join the bodies by hand

1. Click **Fit** in CAD. Open **Assemble → Joint**. In **Moves**, choose the loose body `pan_yoke`. The editor makes it a component. Leave its **Snap** empty so its home pose stays where you built it. In **Hangs from**, choose **Base**, then click an exposed patch of the base plate's top face. Under **How it moves**, select **Hinge (revolute)**. Set **Lower** to **−30** and **Upper** to **30**, pressing Tab to commit each field. The parent snap commonly reads **0, 0, 4 mm**. It gives the hinge an initial point on the base surface. Click **OK**.

   ![The Joint panel makes the yoke a component, keeps the base fixed, and shows the initial top-face snap and ±30-degree hinge.](assets/pan-tilt/current-native-joint-pan.jpg)

2. Open **Joint** again. Under **Moves** choose the loose `pen_holder` and leave its Snap empty. Under **Hangs from** choose `pan_yoke`. Click the broad outer face of the ear on the negative-Y side, beside the circular opening. Check the panel names both components and lists a parent snap. Set the hinge to **−20 / 20** and confirm **OK**. Save inside CAD with **Ctrl+S** or **⌘S**.

   ![The holder is the moving component and the yoke is its parent, with a provisional snap on the ear.](assets/pan-tilt/current-native-joint-tilt.jpg)

3. Open **Files → cad/beitlab-cad.json**. Find the first record with `"type": "joint"` and name **Joint 1**. Set its `name` to `"pan"`, `origin` to `[0, 0, 38]`, and `axis` to `[0, 0, 1]`. In **Joint 2**, set `name` to `"tilt"`, `origin` to `[0, 0, 61]`, and `axis` to `[0, -1, 0]`. Keep the existing `id`, `child`, `parent`, limits and link records. The generated identifiers belong to your own project. These edits replace the provisional face points with the specified hinge centres. Enter **Set the pen head's two hinge frames** as the change note and click **Save (commit)**.

   ![The Files editor shows the numerical hinge records and the change note before saving the corrected world frames.](assets/pan-tilt/current-native-joint-source.jpg)

4. Return to CAD. Double-click **pan** in the timeline. Check **Moves: pan_yoke**, **Hangs from: Base**, the **0, 0, 38 mm** parent snap and the −30° / +30° limits. Close the panel.

   ![The reopened pan hinge shows the saved reference point and moving component.](assets/pan-tilt/current-native-final-pan.jpg)

5. Double-click **tilt**. Check **Moves: pen_holder**, **Hangs from: pan_yoke**, the **0, 0, 61 mm** parent snap and the −20° / +20° limits. Close the panel. The [manual two-hinge checkpoint](downloads/beitlab-cad/manual-mechanism.json) contains this assembly on the Library/Combine history. The [sketch-and-extrusion assembly](downloads/beitlab-cad/mechanism.json) supplies a second editable reference.

   ![The saved tilt hinge connects the holder to the yoke at the centre of the pen axis.](assets/pan-tilt/current-native-final-tilt.jpg)

## Build the model and test the pen direction

1. In **CAD**, choose **Parts → Build CAD**. Wait for the parts and robot model to finish building. Read its checks and inspect the three designed solids. The base is 64 × 54 × 4 mm, giving **13,824 mm³**. Expect approximately **8,321 mm³** for the bored yoke and **6,792 mm³** for the bored holder. The two bore cylinders are tools consumed by the cuts.

   ![Studio’s completed CAD build shows the three-body manual design and its check status.](assets/pan-tilt/current-native-cad-result.jpg)

2. Choose **Built model** in the same **CAD** tab. Find two sliders under **Options → Passive joints** and check the chain **base → pan_yoke → pen_holder**. The course model uses placeholder actuator limits. Read the warnings before interpreting any results. The sliders articulate a model before motor drivers or a controller have been added.

   ![The built three-link model exposes the pan and tilt joints.](assets/pan-tilt/current-native-model.jpg)

3. Set **pan** to **+10°** and leave **tilt** at **0°**. Look down on the base. Both yoke ears and the sleeve sweep together while the base holds still.

   ![With pan at +10 degrees, the yoke and holder turn as one assembly.](assets/pan-tilt/current-native-model-pan.jpg)

4. Leave pan at **+10°** and set **tilt** to **+10°**. Look from the side. The tip end of the sleeve rises. The yoke keeps the same elevation.

   ![Both joint sliders are at +10 degrees and the sleeve has elevated relative to the ears.](assets/pan-tilt/current-native-model-both.jpg)

5. Return both sliders to **0°**. The sleeve should be horizontal and its axis should pass centrally between the yoke ears. This is the pose used for the paper-plane calibration in the drawing lesson.

   ![Returning both sliders to zero restores the horizontal home pose.](assets/pan-tilt/current-native-model-zero.jpg)

6. Keep **Stop at collisions** enabled when exploring other poses. Studio checks the displayed meshes of nonadjacent links. The yoke and holder share a hinge, so inspect their clearance visually and later measure it on the physical assembly.

   ![Stop at collisions is in Options above the joint sliders.](assets/pan-tilt/current-native-model-guard.jpg)

7. Choose **Download URDF ZIP**. It includes `robot.urdf` and three link meshes. In this export the CAD world coordinates **(X, Y, Z)** become **(Y, −X, Z)** about the base origin. The mesh for a pen pointing along CAD +X therefore points along exported −Y. The exported tilt axis **−X** still raises this pen. The URDF uses metres and parent-relative origins: pan is **0.038 m** above the base and tilt is another **0.023 m** above pan.

   ![Download URDF ZIP is in the Built model toolbar.](assets/pan-tilt/current-native-urdf.jpg)

## Repeat with Beitlab AI

1. In the assisted project, start with the three solids you approved in lesson 2. Open the assistant and enter the brief below. Request the proposal when you want to spend AI credits. It should keep the existing bodies and their home locations.

   > Read cad/beitlab-cad.json and use cad_edit. Leave base fixed. Make pan_yoke and pen_holder separate components. Add pan from Base to pan_yoke at world (0,0,38) mm, axis (0,0,1), limits −30° to +30°. Add tilt from pan_yoke to pen_holder at (0,0,61) mm, axis (0,−1,0), limits −20° to +20°. Both hinges are passive. Check the proposed model tree. Show the diff, component names, origins and axes for my review.

   ![The assistant input shows the two required relationships, limits, axes and request to review.](assets/pan-tilt/current-native-ai-joints.jpg)

2. Open the proposed file in **Review**. Read `child` and `parent` together with their corresponding component names. Check that pan's parent is null (Base) and tilt's parent is the yoke's component ID. Keep the intended changes and choose **Apply what I kept**. [Build the saved design and test all three poses](#build-the-model-and-test-the-pen-direction). The screenshot shows a scripted README proposal using the same diff controls. Here, review your proposed `cad/beitlab-cad.json`.

   ![A scripted README diff demonstrates the controls for reviewing the proposed CAD assembly.](assets/pan-tilt/current-review-diff.jpg)

If the base turns, check parent and child selection. If the pen dips at positive tilt, check the sign of the axis in the CAD frame. If Studio reports a disconnected model, check that each moving component contains a body and has exactly one incoming joint. Building a model does not drive an MG90S.

Next: [inspect the purchased servos and revise a file](04-files.md).
