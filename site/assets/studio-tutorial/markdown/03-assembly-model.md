# 3. Assemble pan and tilt and build the model

**Goal:** connect three parts with two axes, then verify their separate motions.
The same exact joint values apply to both manual and AI projects.

## Understand the anchors

Pan attaches the yoke's local zero to base Z 38. Tilt attaches the holder's local
zero to yoke Z 23. The axes intersect at world (0,0,61) because 38+23=61. They
need not have coincident motor cases. The virtual pen centreline points along
holder +X. Physical contact mapping later assumes a sliding pen on that line.

| Field | Pan | Tilt |
| --- | --- | --- |
| Joint name | pan | tilt |
| Type | Revolute | Revolute |
| Parent | base | pan_yoke |
| Child | pan_yoke | pen_holder |
| Parent anchor, mm | (0,0,38) | (0,0,23) |
| Child anchor, mm | (0,0,0) | (0,0,0) |
| Axis in parent frame | (0,0,1) | (0,−1,0) |
| Min/max, degrees | −30 / +30 | −20 / +20 |

These are conservative **course ranges**, not measured MG90S hard stops. Positive
pan points towards +Y. Positive tilt about −Y raises +X towards +Z. Reversing the
tilt axis changes the sign in the drawing equations.

## Do it yourself
1. Open **Joints → Add joint** and enter the Pan column exactly. Apply it.

   ![Pan connects base to pan_yoke around the vertical +Z axis.](assets/pan-tilt/joint-pan.jpg)

2. Add the Tilt column exactly, including Axis Y=−1. Apply it. The holder must be a child of the yoke, not another child of the base.

   ![Tilt is the second joint in the serial tree.](assets/pan-tilt/joint-tilt.jpg)

3. Choose **Save and build**. Wait for the actual CAD report. Inspect failures and scope; an animation or spinner is not a completed build.

   ![A completed CAD outcome records valid solids and the authored zero-pose geometry.](assets/pan-tilt/cad-result.jpg)

4. Open Model and choose **Build model**. Read the report, including passive-joint/no-actuator warnings. The CAD tree alone does not install motor drivers.

   ![Model records a connected three-link tree and its actual checks.](assets/pan-tilt/model-result.jpg)

5. Open Options if needed. Leave tilt at0 and move pan to+10°. The yoke and holder turn together while the base stays fixed.

   ![Pan changes the direction of the entire child assembly.](assets/pan-tilt/model-pan.jpg)

6. Keep pan at+10° and move tilt to+10°. Only the holder adds elevation. Check both controls and the actual collision diagnostic.

   ![The second axis raises the pen direction in the already-panned frame.](assets/pan-tilt/model-both.jpg)

7. Return both sliders to0. Compare the holder centreline and the two local anchor values with the source.

   ![The zero pose is the reference for export and calibration.](assets/pan-tilt/model-zero.jpg)

8. Keep **Stop at collisions** enabled. It checks nonadjacent displayed meshes; directly connected links are excluded, so inspect the yoke/holder locally as well.

   ![The browser guard is a kinematic aid, not a physical clearance certificate.](assets/pan-tilt/model-collisions.jpg)

9. Choose **Download URDF ZIP** for a portable articulation. Keep the editable feature source separately.

   ![The URDF ZIP includes the built description and meshes.](assets/pan-tilt/model-export.jpg)

## Repeat with Beitlab AI

> Add only the course pan and tilt joints to the existing three-part feature CAD.
> Use the exact table above: pan +Z with parentZ38 and ±30 degrees; tilt −Y with
> parentZ23 and ±20 degrees. Both child anchors are zero. Explain worldZ61 and
> positive elevation. Preserve every feature. After my explicit apply, help me read
> the real CAD/Model results and test zero, pan-only and combined10-degree poses.
> Do not add an actuator or claim that a physical servo moved.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

## Diagnose a different result

- A disconnected Model needs the missing parent/child joint, not an arbitrary part translation.
- A base that moves indicates reversed parent/child ownership.
- A downward-positive tilt indicates the wrong axis sign or calibration sign.
- A holder passing through an ear still requires physical fit review even when an adjacent-link guard excludes it.
- A model slider has no PWM output. Lesson6's bench and lesson 11's hardware path are separate.

Next: [add servo references and practise source edits](04-files.md).
