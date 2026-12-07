# 3. Assemble pan and tilt and build the model

**Goal:** connect three parts with two axes, then verify their separate motions.
The same exact joint values apply to both manual and AI projects.

## Understand the anchors

beitlab CAD stores the hinge point and axis in world coordinates at the home pose.
Pan passes through world Z 38. Tilt passes through world Z 61, 23 mm above the pan origin. The axes intersect at world (0, 0, 61) because 38+23=61. They
need not have coincident motor cases. The virtual pen centreline points along
holder +X. Physical contact mapping later assumes a sliding pen on that line.

| Field | Pan | Tilt |
| --- | --- | --- |
| Joint name | pan | tilt |
| Type | Revolute | Revolute |
| Parent | base | pan_yoke |
| Child | pan_yoke | pen_holder |
| World origin at home, mm | (0, 0, 38) | (0, 0, 61) |
| World axis at home | (0, 0, 1) | (0, −1, 0) |
| Min/max, degrees | −30 / +30 | −20 / +20 |

These are conservative **course ranges**, not measured MG90S hard stops. Positive
pan points towards +Y. Positive tilt about −Y raises +X towards +Z. Reversing the
tilt axis changes the sign in the drawing equations.

## Do it yourself
1. Open the [mechanism checkpoint](downloads/bettercad/mechanism.json). Compare its three bodies with your finished parts. In **Files**, the two `link` and two `joint` records at the end of `document.features` define the assembly. In your course project, copy those four records to the end of the feature list, keeping JSON commas and brackets valid, or replace the file with the complete checkpoint. Save with the note “Add the pan and tilt hinges”. In beitlab CAD, double-click **pan** in the timeline and check **Moves: pan_yoke**, **Hangs from: Base**, Hinge and ±30°.

   ![The beitlab CAD pan hinge moves the yoke relative to the base.](assets/pan-tilt/bc-joint-pan.jpg)

2. Close the pan panel, then double-click **tilt**. Check that the holder moves relative to the yoke and its limits are ±20°. In the source, `origin` is [0, 0, 61] and `axis` is [0, −1, 0]. The holder elevates when positive rotation around −Y tips its +X direction upward. Close the panel when finished.

   ![The tilt hinge connects the holder to the yoke and limits elevation travel.](assets/pan-tilt/bc-joint-tilt.jpg)

3. Save any editor changes. Choose **Show built CAD** and **Build CAD**. Wait for the report and inspect the part volumes and check results. You should see three designed bodies.

   ![Studio shows the CAD check result calculated from the saved beitlab CAD source.](assets/pan-tilt/bc-parts-cad-result.jpg)

4. Open Model and choose **Build model**. Read the report, including passive-joint/no-actuator warnings. The CAD tree alone does not install motor drivers.

   ![Model records a connected three-link tree and its actual checks.](assets/pan-tilt/bc-parts-model.jpg)

5. Open Options if needed. Leave tilt at 0 and move pan to +10°. The yoke and holder turn together while the base stays fixed.

   ![Pan changes the direction of the entire child assembly.](assets/pan-tilt/bc-parts-model-pan.jpg)

6. Keep pan at +10° and move tilt to +10°. Only the holder adds elevation. Check both controls and the actual collision diagnostic.

   ![The second axis raises the pen direction in the already-panned frame.](assets/pan-tilt/bc-parts-model-both.jpg)

7. Return both sliders to 0. Compare the holder centreline and the two world hinge origins with the source.

   ![The zero pose is the reference for export and calibration.](assets/pan-tilt/bc-parts-model-zero.jpg)

8. Keep **Stop at collisions** enabled. It checks nonadjacent displayed meshes; directly connected links are excluded, so inspect the yoke/holder locally as well.

   ![The browser guard is a kinematic aid, not a physical clearance certificate.](assets/pan-tilt/bc-parts-model-guard.jpg)

9. Choose **Download URDF ZIP** for a portable articulation. Keep the editable beitlab CAD source separately.

   ![The URDF ZIP includes the built description and meshes.](assets/pan-tilt/bc-parts-urdf.jpg)

## Repeat with Beitlab AI

> Use cad_edit on cad/bettercad.json. Keep the three solids. Make the yoke and holder separate components. The base stays fixed. Add pan, a hinge from base to yoke, at world (0, 0, 38) mm, axis +Z, limits ±30°. Add tilt from yoke to holder at world (0, 0, 61) mm, axis −Y, limits ±20°. Propose the changes and show how you checked the joint tree. After I apply them, help me verify zero, pan only, and combined +10° poses. Keep both hinges passive.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

## Diagnose a different result

- A disconnected Model needs the missing parent/child joint, not an arbitrary part translation.
- A base that moves indicates reversed parent/child ownership.
- A downward-positive tilt indicates the wrong axis sign or calibration sign.
- A holder passing through an ear still requires physical fit review even when an adjacent-link guard excludes it.
- A model slider has no PWM output. Lesson 6's bench and lesson 11's hardware path are separate.

Next: [add servo references and practise source edits](04-files.md).
