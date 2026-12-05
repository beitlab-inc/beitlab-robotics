# 5. Import the same design

**Goal:** recognise three different import jobs and reproduce the tutorial arm
without confusing exchanged geometry with editable sketches. Keep your original
project. Every import below creates a separate copy.

## Choose the right format

| What you have | Use | What still needs your attention |
| --- | --- | --- |
| Placed solids in one CAD assembly | STEP | Up axis, links, proposed joint axes and limits |
| A robot description with its meshes | URDF ZIP | Fixed/floating base, mesh paths, masses and joints |
| Separate unassembled part files | Loose parts | Units, placement, mates, link groups and joints |
| Studio's editable sketch history | Existing feature project / feature JSON | Keep using the manual workshop; STEP does not carry this history |

A STEP export keeps solid geometry and placement but does not guarantee meaningful
robot joints. A URDF ZIP keeps a robot description but does not reconstruct a
rectangle sketch or dimension lock. Automatic rebuilding of imported meshes into
parametric CAD is currently disabled; do not expect an Edit sketch action on an
arbitrary imported STL.

## Do it yourself: round-trip the URDF

This is the most direct way to reproduce the original articulation.

1. In the original 100 mm arm project, build Model successfully, then choose
   **Download URDF ZIP**. Or use the [course's exported URDF ZIP](downloads/rotary-arm-urdf.zip).

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--1 -->

   ![Export the built 100 mm baseline as a portable URDF ZIP.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--1.jpg)

   <!-- /step-shot -->

2. Go to **My robots → Import a design**.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--2 -->

   ![My robots → Import a design opens the reviewed upload form.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--2.jpg)

   <!-- /step-shot -->

3. Under **CAD file (STEP or ZIP)**, choose that ZIP. Keep its folder structure;
   do not upload the URDF XML alone when it refers to separate mesh files.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--3 -->

   ![Upload the ZIP containing the URDF and all its meshes.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--3.jpg)

   <!-- /step-shot -->

4. Wait for the import checks. Read errors, warnings and any inferred values.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--4 -->

   ![Read the actual URDF import checks, warnings and inferred values.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--4.jpg)

   <!-- /step-shot -->

5. Name the new project `Tutorial arm — URDF import`.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--5 -->

   ![Give the imported copy its own name.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--5.jpg)

   <!-- /step-shot -->

6. Choose **Fixed base**: our base is attached to the workbench, not free-falling.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--6 -->

   ![Choose Fixed base for the table-mounted tutorial arm.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--6.jpg)

   <!-- /step-shot -->

7. Read the ownership/license declaration and choose the statement that is
   actually true for your source. Do not claim third-party files as your own.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--7 -->

   ![Confirm the source-rights declaration truthfully before creation.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--7.jpg)

   <!-- /step-shot -->

8. Click **Create robot**. Let its model build and inspect the result.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--8 -->

   ![Create imports a separate project and builds its articulated model.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--8.jpg)

   <!-- /step-shot -->

9. Move the `pivot` joint, check the ±60° range and compare the zero pose with
   lesson 3. You should see the same placed geometry, not the feature history.

   <!-- step-shot:05-import--do-it-yourself-round-trip-the-urdf--9 -->

   ![Check the imported pivot and ±60° range against the native design.](assets/steps/05-import--do-it-yourself-round-trip-the-urdf--9.jpg)

   <!-- /step-shot -->

![The tutorial URDF import report with fixed-base and source-rights choices](assets/13-import-urdf.png)

*The report precedes project creation. Read the actual warnings before confirming the import.*

![The imported tutorial arm after its Model build](assets/14-imported-model.png)

*The portable ZIP preserves the articulated pivot. The import may add simulation-only position drives; this does not select physical electronics.*

## Do it yourself: import the STEP assembly

1. Download **STEP** from the successful CAD result, or use
   [rotary-arm.step](downloads/rotary-arm.step).

   <!-- step-shot:05-import--do-it-yourself-import-the-step-assembly--1 -->

   ![Export exact solids from the successful baseline CAD result.](assets/steps/05-import--do-it-yourself-import-the-step-assembly--1.jpg)

   <!-- /step-shot -->

2. In My robots choose **Import a design**, select this STEP file, and wait for
   its geometry report. Expect two tutorial solids. Do not accept a 1,000× scale
   difference just because the viewer can fit the object on screen.

   <!-- step-shot:05-import--do-it-yourself-import-the-step-assembly--2 -->

   ![The tutorial STEP report should identify two placed solids.](assets/steps/05-import--do-it-yourself-import-the-step-assembly--2.jpg)

   <!-- /step-shot -->

3. Inspect the reported units and choose **+Z up** for this file. Choose a fixed
   base and give the copy a different name.

   <!-- step-shot:05-import--do-it-yourself-import-the-step-assembly--3 -->

   ![Verify the units and +Z up orientation, then select fixed base.](assets/steps/05-import--do-it-yourself-import-the-step-assembly--3.jpg)

   <!-- /step-shot -->

4. Read and complete the actual source-rights declaration, then **Create robot**.

   <!-- step-shot:05-import--do-it-yourself-import-the-step-assembly--4 -->

   ![Create only after reviewing geometry, orientation and source rights.](assets/steps/05-import--do-it-yourself-import-the-step-assembly--4.jpg)

   <!-- /step-shot -->

5. In Model, review **Joints from the CAD import**, if offered. Use **Show** on
   each joint to inspect its axis. Geometry heuristics may suggest a different
   articulation; their output is a draft.

   <!-- step-shot:05-import--do-it-yourself-import-the-step-assembly--5 -->

   ![Review any inferred STEP joints; CAD geometry alone does not confirm articulation.](assets/steps/05-import--do-it-yourself-import-the-step-assembly--5.jpg)

   <!-- /step-shot -->

6. Compare the draft with the known design: base → arm, local anchors
   (0,0,10) and (0,0,0) mm, axis +Z, revolute, limits ±60°. Correct the editable
   joint definition through its file link if it differs.

   <!-- step-shot:05-import--do-it-yourself-import-the-step-assembly--6 -->

   ![Compare the imported joint definition with the known parent, axis and travel before confirming.](assets/steps/05-import--do-it-yourself-import-the-step-assembly--6.jpg)

   <!-- /step-shot -->

7. Only then **Confirm** the reviewed joint and build Model again. A confirmed
   joint is your judgement, not an AI assertion. If no joint was inferred, use
   the known URDF route for an exact articulated copy rather than guessing.

   <!-- step-shot:05-import--do-it-yourself-import-the-step-assembly--7 -->

   ![Use Confirm only after checking the actual draft; then rebuild Model.](assets/steps/05-import--do-it-yourself-import-the-step-assembly--7.jpg)

   <!-- /step-shot -->

A STEP import's generated CAD builder may start when you open CAD as owner. Read
its actual completion status. Merely viewing the imported assembly does not
establish that its model or a controller passed.

![STEP import report for the same two tutorial solids](assets/13-import-step.png)

*Units, up axis and base are explicit. A geometry report does not confirm the robot joints.*

## Loose parts: assembly practice

For the same geometry, download the tutorial's **printable parts ZIP** from CAD.
It contains the two designed STLs; extracting a ZIP in your computer's normal file
manager does not require installing CAD software. This is an optional assembly
exercise after the native joint lesson, not a way to preserve sketch history.

1. Choose **Import a design → Loose parts**. Select `base.stl` and `arm.stl`, or
   their ZIP, using **Part files (STEP, STL or OBJ, or one ZIP of them)**.

   <!-- step-shot:05-import--loose-parts-assembly-practice--1 -->

   ![Choose Loose parts and upload the two tutorial STL parts together.](assets/steps/05-import--loose-parts-assembly-practice--1.jpg)

   <!-- /step-shot -->

2. Wait for part checks. Confirm **mm** for these exported STLs; STL itself has
   no reliable unit metadata. Read the density assumption too.

   <!-- step-shot:05-import--loose-parts-assembly-practice--2 -->

   ![Confirm millimetres for both exported meshes and read the material-density assumption.](assets/steps/05-import--loose-parts-assembly-practice--2.jpg)

   <!-- /step-shot -->

3. Create a named fixed-base copy with the appropriate source declaration.

   <!-- step-shot:05-import--loose-parts-assembly-practice--3 -->

   ![Create a separate fixed-base assembly project after source review.](assets/steps/05-import--loose-parts-assembly-practice--3.jpg)

   <!-- /step-shot -->

4. In CAD open **Assemble**. Keep the base in the root link. Give the moving
   arm its own child link in step 7; parts in the same link move rigidly together.

   <!-- step-shot:05-import--loose-parts-assembly-practice--4 -->

   ![Assemble shows imported parts and link groups; the moving arm needs its own link.](assets/steps/05-import--loose-parts-assembly-practice--4.jpg)

   <!-- /step-shot -->

5. Select `arm` and choose **Clear the move** to remove its import-staging
   displacement. Residual moves apply after mates, so keeping that staging
   offset would separate already mated parts. Use feature lists or 3D picks
   to align the two bore axes concentrically.
   Set the arm bottom 2 mm above the base top using the face/offset mate or
   residual placement. For the supplied ZIP, select `arm`, add a Concentric mate
   `arm.h0` → `base.h0` with Same direction, then a Coincident mate
   `arm.p0` (bottom) → `base.p1` (top), Face to face, Offset `2` mm.
   Read the feature descriptions to verify these IDs. Use the known zero pose
   as your reference.

   <!-- step-shot:05-import--loose-parts-assembly-practice--5 -->

   ![Clear the imported staging move. The bore mate and bottom/top face mate with offset2 now give the intended zero pose.](assets/steps/05-import--loose-parts-assembly-practice--5.jpg)

   <!-- /step-shot -->

6. Concentric and coincident placement can leave a free turn. If the solver
   reports it, use its **Add an angle mate** action to define the zero pose.
   This placement angle is different from the model's moving-joint travel.

   <!-- step-shot:05-import--loose-parts-assembly-practice--6 -->

   ![The actual solver reports the remaining free turn and offers Add an angle mate.](assets/steps/05-import--loose-parts-assembly-practice--6.jpg)

   <!-- /step-shot -->

7. With `arm` selected, choose **New link from this part**, name it `arm_link`,
   and change its proposed joint to Revolute. Keep `base_link` as parent,
   `arm_link` as child, choose the `base.h0` bore axis and enter −60° / +60°
   limits. Leave Actuator at None (a passive joint). Choose **Update joint**
   and inspect its motion preview.

   <!-- step-shot:05-import--loose-parts-assembly-practice--7 -->

   ![Revolute: base_link → arm_link about base.h0, −60° to +60°, passive joint; inspect the aligned zero pose.](assets/steps/05-import--loose-parts-assembly-practice--7.jpg)

   <!-- /step-shot -->

8. Save `cad/assembly.yaml`, explicitly confirm the joint and **Build model**.
   Correct contradictory or under-specified mate diagnostics rather than
   piling on additional mates.

   <!-- step-shot:05-import--loose-parts-assembly-practice--8 -->

   ![CAD reports mesh-derived estimates; Model passes with the confirmed revolute joint and aligned bores.](assets/steps/05-import--loose-parts-assembly-practice--8.jpg)

   <!-- /step-shot -->

Feature IDs come from the imported geometry and can vary. Pick the features by
what they represent, not by copying a random `h0` or `p3` from another assembly.
The imported mesh source is read-only; the editable assembly is separate. The
Assemble editor is read-only on phones and for a teacher inspecting another
user's project. Use a desktop in your own project for this optional exercise.

## With Beitlab AI

Upload, choose units/base and confirm source rights yourself using the same import
form. In the imported project send:

> Help me review this tutorial arm import against the original design: base
> 60×40×8 mm, arm 100×18×6 mm, both bores 8 mm, arm pivot 10 mm from its
> left end. Fixed base; arm bottom 10 mm above the base origin. One revolute
> joint base→arm, +Z, ±60°. Explain the actual report and flag unknowns.
> Propose corrections only to the editable joint or assembly source. Keep
> imported originals, licenses and provenance. Leave proposed imported
> joints unconfirmed for me to inspect and confirm. Do not claim that the
> import recovers editable sketch history or a qualified actuator.

Review any edits, then use exactly the same zero-pose and joint checks as the
manual route. The agent can help interpret a refused import; it cannot remove
the need for valid meshes, a connected tree or your joint confirmation.

## Check your result and diagnose errors

- A URDF round-trip shows one moving joint and the same zero pose/range.
- A STEP round-trip shows the same geometry; articulation is separately reviewed.
- A loose-parts assembly has defined placements, links and a confirmed joint.
- **Missing mesh:** include every referenced mesh inside the ZIP with matching
  relative paths. The importer does not fetch arbitrary remote meshes.
- **Import huge/tiny:** check mm versus m. CAD fields are mm; URDF lengths are m.
- **Mass/inertia refused:** inspect positive masses, valid inertia and closed
  meshes. Do not invent a measured mass to silence a diagnostic.
- **Read-only import:** edit the supported joint/assembly description, or return
  to the original editable feature project.

Imported projects retain simulation-only deployment restrictions. Not verified
on hardware.

Next: [create the position-control bench](06-control.md).
