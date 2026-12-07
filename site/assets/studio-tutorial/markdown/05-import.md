# 5. Export and import the pan–tilt project

**Goal:** preserve geometry and review articulation while learning three input
routes. Use only the course exports or files whose source rights you actually own.
Keep the editable native project: STEP/STL do not preserve its feature history.

## Do it yourself: portable URDF
1. From the successful current Model, choose **Download URDF ZIP**. Keep its meshes inside the ZIP.

   ![The built pan–tilt URDF carries both revolute joints.](assets/pan-tilt/bc-urdf.jpg)

2. On My robots choose **Import a design**, upload pan-tilt-urdf.zip and wait for the report. Read every warning and inferred value.

   ![The actual portable-description import report is the checkpoint.](assets/pan-tilt/import-urdf.jpg)

3. Name the copy, choose **Fixed base**, and truthfully confirm source rights before Create robot.

   ![Source declaration and base selection are explicit operator decisions.](assets/pan-tilt/import-create.jpg)

4. Read the built Model and pose pan and tilt. Check names, −Y tilt sign, ranges, link ownership and the same zero pose. Imported simulation drives, if present, are not physical MG90S drivers.

   ![The imported articulation must match the native two-axis tree.](assets/pan-tilt/import-model.jpg)

URDF lengths are metres and joint angles are radians. Pan parent Z 38 mm becomes
0.038 m; the tilt origin 23 mm becomes 0.023 m. ±30° is ±0.523599 rad; ±20° is
±0.349066 rad. Read the export's frames rather than assuming mesh units.

## CAD and portable-model axes are different coordinate frames

beitlab CAD defines both joint origins in world coordinates (Z 38 and Z 61 mm). URDF expresses the second origin relative to the first, giving 23 mm. The Studio export also uses the SDK's CAD-to-URDF rotation:
`(X_urdf,Y_urdf,Z_urdf) = (Y_cad,−X_cad,Z_cad−Z_root)/1000`.
For this course Z_root=0. Thus the CAD tilt axis (0, −1, 0) is exported as
**(−1, 0, 0) in URDF**, while pan remains(0, 0, 1). The holder's zero pointing
axis+X in CAD becomes−Y in URDF. This is an intentional frame conversion,
not a lost tilt axis. Do not overwrite the exported vector to make its text
match the CAD vector. Test the same physical motion after transforming frames.

The CAD drawing plane X = 100 mm becomes URDF Y = −0.100 m. A CAD paper point
(100,U,61+V) mm becomes(U,−100, 61+V)/1000 m. Keep lesson 8's drawing equations
in its explicitly declared CAD/paper frame, or transform the whole geometry
consistently before using a portable model.

## Do it yourself: STEP geometry
1. From the completed CAD result, download STEP. It includes the purchased reference solids; use the printable ZIP when you want only designed parts.

   ![Exact STEP solids and printable designed parts have different scopes.](assets/pan-tilt/bc-step.jpg)

2. Import pan-tilt.step in a new named fixed-base copy. Inspect its units, orientation and actual geometry report.

   ![A STEP report establishes geometry and any inferred articulation separately.](assets/pan-tilt/import-step.jpg)

3. Read the proposed joint description in Model or Files. STEP contains no native feature history or authoritative robot joint tree: compare each proposal with the known pan/tilt table before confirming.

   ![Do not confirm a guessed STEP articulation merely because its solids look correct.](assets/pan-tilt/import-step-review.jpg)

A STEP import that has no valid two-axis articulation is still a useful geometry
copy. Correct or author the supported joint source before claiming equivalence;
use the portable URDF route when your goal is the known articulation.

## Do it yourself: loose designed parts
1. Choose **Loose parts**, upload pan-tilt-parts.zip, wait for checks and confirm mm for these course STLs. Read the density assumption.

   ![Loose mesh units and estimated mass are explicit import inputs.](assets/pan-tilt/import-loose.jpg)

2. Create a fixed-base copy and read CAD Assemble. Keep base in the root link; the yoke and holder need different links for independent motion.

   ![A loose-part tree begins without an accepted articulated placement.](assets/pan-tilt/assemble-tree.jpg)

3. Inspect a selected part’s feature list and residual move. Clear an import staging move before mating. Use actual bores/faces or source coordinates, not feature IDs copied from a different mesh.

   ![Residual moves apply after mates and can offset an otherwise solved part.](assets/pan-tilt/assemble-part.jpg)

This optional mesh exercise deliberately stops at placement review. The yoke's
small bores and the holder's guided insert are not a complete pair of concentric
shaft interfaces: do not invent a mate to an absent bearing. Use the native
feature source or the portable URDF for the exact course tree. If you complete a
new assembly, its actual placements, connected links and reviewed joints need
explicit save, joint confirmation and Model checks. An uploaded mesh alone cannot
supply that evidence.

## Repeat with Beitlab AI

> Review this pan-tilt import against the course's native three-part/two-joint
> source. State the actual units, source rights, purchased-vs-printable geometry,
> base type, inferred joints and missing information. Preserve imported originals.
> Check the CAD pan +Z / ±30°, tilt −Y / ±20° and the corresponding transformed URDF axes and the 0.038/0.023 metre origins. Leave joint
> confirmation to me. Do not claim that STEP recovers sketch history or that an
> imported simulation actuator can command MG90S PWM.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

Next: [make the two-servo control bench](06-control.md).
