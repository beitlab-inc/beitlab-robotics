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
2. Go to **My robots → Import a design**.
3. Under **CAD file (STEP or ZIP)**, choose that ZIP. Keep its folder structure;
   do not upload the URDF XML alone when it refers to separate mesh files.
4. Wait for the import checks. Read errors, warnings and any inferred values.
5. Name the new project `Tutorial arm — URDF import`.
6. Choose **Fixed base**: our base is attached to the workbench, not free-falling.
7. Read the ownership/license declaration and choose the statement that is
   actually true for your source. Do not claim third-party files as your own.
8. Click **Create robot**. Let its model build and inspect the result.
9. Move the `pivot` joint, check the ±60° range and compare the zero pose with
   lesson 3. You should see the same placed geometry, not the feature history.

![The tutorial URDF import report with fixed-base and source-rights choices](assets/13-import-urdf.png)

*The report precedes project creation. Read the actual warnings before confirming the import.*

![The imported tutorial arm after its Model build](assets/14-imported-model.png)

*The portable ZIP preserves the articulated pivot. The import may add simulation-only position drives; this does not select physical electronics.*

## Do it yourself: import the STEP assembly

1. Download **STEP** from the successful CAD result, or use
   [rotary-arm.step](downloads/rotary-arm.step).
2. In My robots choose **Import a design**, select this STEP file, and wait for
   its geometry report. Expect two tutorial solids. Do not accept a 1,000× scale
   difference just because the viewer can fit the object on screen.
3. Inspect the reported units and choose **+Z up** for this file. Choose a fixed
   base and give the copy a different name.
4. Read and complete the actual source-rights declaration, then **Create robot**.
5. In Model, review **Joints from the CAD import**, if offered. Use **Show** on
   each joint to inspect its axis. Geometry heuristics may suggest a different
   articulation; their output is a draft.
6. Compare the draft with the known design: base → arm, local anchors
   (0,0,10) and (0,0,0) mm, axis +Z, revolute, limits ±60°. Correct the editable
   joint definition through its file link if it differs.
7. Only then **Confirm** the reviewed joint and build Model again. A confirmed
   joint is your judgement, not an AI assertion. If no joint was inferred, use
   the known URDF route for an exact articulated copy rather than guessing.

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
2. Wait for part checks. Confirm **mm** for these exported STLs; STL itself has
   no reliable unit metadata. Read the density assumption too.
3. Create a named fixed-base copy with the appropriate source declaration.
4. In CAD open **Assemble**. Keep the base in the root link. Give the moving
   arm its own child link; parts in the same link move rigidly together.
5. Use feature lists or 3D picks to align the two bore axes concentrically.
   Set the arm bottom 2 mm above the base top using the face/offset mate or
   residual placement. Use the known zero pose as your reference.
6. Concentric and coincident placement can leave a free turn. If the solver
   reports it, use its **Add an angle mate** action to define the zero pose.
   This placement angle is different from the model's moving-joint travel.
7. Define a revolute joint between base and arm links along the bore axis,
   enter ±60° limits and inspect its motion preview.
8. Save `cad/assembly.yaml`, explicitly confirm the joint and **Build model**.
   Correct contradictory or under-specified mate diagnostics rather than
   piling on additional mates.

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
