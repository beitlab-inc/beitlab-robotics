# 3. Assemble and generate the model

**Goal:** connect the base and arm, then move one articulated joint. Begin with
the two parts from [lesson 2](02-cad.md). A CAD solid describes shape. A robot
model adds which body is the parent, where it attaches, how it moves, its mass
properties and simulation description.

## Understand the two anchor coordinates

Each part has its own origin. The base's top is Z = 8 mm. We put its parent
anchor at Z = 10 mm, so the arm's bottom sits 2 mm above the plate. The arm's
own anchor is (0,0,0), at the bottom centre of its bore. Joining aligns these
two points; it does not require both numbers to be equal.

The axis `[0,0,1]` means rotation around +Z, like a pointer on a horizontal dial.
The arm turns in XY. It does not pitch up from the table.

## Do it yourself

1. Open **CAD → Part workshop → Joints → Add joint**.

   <!-- step-shot:03-assembly-model--do-it-yourself--1 -->

   ![Add joint opens the assembly connection dialog.](assets/steps/03-assembly-model--do-it-yourself--1.jpg)

   <!-- /step-shot -->

2. Enter the following exact settings:

   <!-- step-shot:03-assembly-model--do-it-yourself--2 -->

   ![Enter base → arm, +Z, parent Z10, child Z0 and ±60° travel.](assets/steps/03-assembly-model--do-it-yourself--2.jpg)

   <!-- /step-shot -->

| Field | Value |
| --- | --- |
| Joint name | `pivot` |
| Joint type | Revolute |
| Parent part | `base` |
| Child part | `arm` |
| Parent anchor X / Y / Z (mm) | 0 / 0 / 10 |
| Child anchor X / Y / Z (mm) | 0 / 0 / 0 |
| Axis X / Y / Z | 0 / 0 / 1 |
| Minimum / Maximum travel | −60 / +60 degrees |

3. If an anchor reference chooser is present, you may use a feature centre to
   populate fields, then enter the exact numbers above. References copy numbers;
   moving that feature later means checking or picking its anchor again.

   <!-- step-shot:03-assembly-model--do-it-yourself--3 -->

   ![Anchor references can copy a feature point; verify the final numeric anchors.](assets/steps/03-assembly-model--do-it-yourself--3.jpg)

   <!-- /step-shot -->

4. Click **Apply**, then **Save and build**. Wait for CAD's result, open its
   checks, and investigate any failure. A spinner shows work, not completion.

   <!-- step-shot:03-assembly-model--do-it-yourself--4 -->

   ![Saved CAD build checks: read the recorded result.](assets/steps/03-assembly-model--do-it-yourself--4.jpg)

   <!-- /step-shot -->

5. Inspect the arm above the plate. Orbit by dragging, zoom to see the gap and
   use the viewer's fit action if the object has moved out of view.

   <!-- step-shot:03-assembly-model--do-it-yourself--5 -->

   ![Orbit and zoom to inspect the arm 2 mm above the base.](assets/steps/03-assembly-model--do-it-yourself--5.jpg)

   <!-- /step-shot -->

![The pivot dialog with parent and child, local anchors and travel limits](assets/03-pivot-joint.png)

*Compare the parent Z = 10 and child Z = 0 entries. The axis belongs to the
joint definition; changing a part's camera view does not change that axis.*

![The two tutorial parts after the CAD build](assets/04-cad-built.png)

*The saved geometry is a build result. The upper arm has its bore aligned above
the base's bore, with a 2 mm geometric gap.*

## Build the articulated model

1. Click **Open model**, then **Build model**.

   <!-- step-shot:03-assembly-model--build-the-articulated-model--1 -->

   ![Open Model and choose Build model.](assets/steps/03-assembly-model--build-the-articulated-model--1.jpg)

   <!-- /step-shot -->

2. Wait for the result. Model builds the articulation and its checks; CAD success
   alone is not Model success.

   <!-- step-shot:03-assembly-model--build-the-articulated-model--2 -->

   ![Wait for Model results and read its warnings independently of CAD.](assets/steps/03-assembly-model--build-the-articulated-model--2.jpg)

   <!-- /step-shot -->

3. Open **Options** if joint controls are hidden. Find the `pivot` slider.

   <!-- step-shot:03-assembly-model--build-the-articulated-model--3 -->

   ![Options contains the single pivot joint slider.](assets/steps/03-assembly-model--build-the-articulated-model--3.jpg)

   <!-- /step-shot -->

4. Move from 0° to +30°, then −30°, then back to 0°. If the slider displays
   radians, 30° is `0.5235987756` rad. Read the actual label instead of entering
   `30` in a field marked rad.

   <!-- step-shot:03-assembly-model--build-the-articulated-model--4 -->

   ![Move pivot to +30° (about 0.5236 rad).](assets/steps/03-assembly-model--build-the-articulated-model--4.jpg)

   <!-- /step-shot -->

5. Check that the base stays fixed and the bore axis does not wander. Only the
   arm should rotate.

   <!-- step-shot:03-assembly-model--build-the-articulated-model--5 -->

   ![At −30°, the base is still fixed and the arm rotates about the same bore.](assets/steps/03-assembly-model--build-the-articulated-model--5.jpg)

   <!-- /step-shot -->

6. Leave **Stop at collisions** enabled. Its adjacent-link exclusions mean that
   directly joint-connected parts are not a certified clearance test. Inspect
   the local pivot and gap yourself too.

   <!-- step-shot:03-assembly-model--build-the-articulated-model--6 -->

   ![Keep Stop at collisions enabled; adjacent-link exclusions are not a clearance certificate.](assets/steps/03-assembly-model--build-the-articulated-model--6.jpg)

   <!-- /step-shot -->

7. Use **Download URDF ZIP** for a portable articulated export. Keep your feature
   source; a URDF ZIP is not an editable sketch document.

   <!-- step-shot:03-assembly-model--build-the-articulated-model--7 -->

   ![Download URDF ZIP exports the articulation and meshes, not sketch history.](assets/steps/03-assembly-model--build-the-articulated-model--7.jpg)

   <!-- /step-shot -->

![The built Model with a single pivot joint and the arm posed](assets/05-model-30-degrees.png)

*The slider explores kinematics. This picture is not evidence that a motor or a
controller has moved a real arm.*

## With Beitlab AI

In the AI project's chat send:

> Add exactly one joint to the existing feature CAD: id `pivot`, revolute,
> parent `base`, child `arm`, parent_anchor_mm [0,0,10], child_anchor_mm
> [0,0,0], axis [0,0,1], limits [-60,60] degrees. Preserve both parts and
> their four features. Explain why these anchors leave a 2 mm gap. Propose
> the smallest edit. After I apply it, help me build CAD and Model and read
> their actual checks. Do not add an actuator or claim hardware readiness.

Review the diff, apply only that joint change, and perform the same CAD/Model
build and slider checks above. A reply saying the model is ready is not a
substitute for a recorded successful build.

## Check your result

Both projects have one root (`base`), one child (`arm`) and one joint (`pivot`).
Travel is ±60°, and zero pose matches the CAD assembly. The full reference is
[features.json](downloads/features.json). Extra UI metadata such as dimension
locks can differ while geometry and joint values agree.

## Fix common assembly mistakes

| Symptom | Check and correction |
| --- | --- |
| Model says parts are disconnected | Create the joint; CAD may build loose parts, Model needs one connected tree |
| Base moves while arm stays still | Parent and child are reversed; base must be parent |
| Arm swings out of the table | Axis should be +Z, not X or Y |
| Arm sits inside the base | Parent anchor Z should be 10 mm |
| Several joints fight over one child | Remove the extra parent connection; this model is a tree |
| Joint cannot travel to the expected pose | Check limits and collision feedback; do not disable guards to hide an error |

Next: [make a controlled file edit](04-files.md).
