# 10. Studio feature reference for the pan–tilt course

Use this as an index while following the two-MG90S pan–tilt pen course. The tutorial project exercises
CAD, Model, Files and scoped control-model experiments. Other capabilities depend
on the chosen robot, account role, model bindings and available compute. A hidden,
disabled or unsupported action is not made available merely by asking AI.

## Home and navigation

| Feature / where | How to use it; what to expect |
| --- | --- |
| My robots | Resume an owned project; check its name before editing |
| Idea box | Describe task, dimensions and known parts; submitting starts AI work |
| Build manually | Create a private beitlab CAD project and begin without an AI message |
| More ways to start | Reveal the remaining supported start choices |
| Example preview | Orbit, zoom, fit and inspect before Create; preview alone makes no project |
| Example copy | Explicitly create a private copy; later changes belong to its own history |
| Balance representation | Choose the available simulation baseline or mechanical-detail example deliberately |
| Advanced examples | Inspect arm, hand, humanoid and mobile mechanisms; their mechanical drafts retain open qualification |
| Simulator references | Import pinned SO-101 or TurtleBot3 models; read license and read-only source restrictions |
| Import a design | Review a STEP, URDF ZIP or loose-parts report before creating a copy |
| Continue | Return to the last project/next useful action when offered |
| Getting started / tour | Read, skip, resume or replay navigation guidance; progress is browser/account scoped |
| Command search | Find navigation/actions from the top bar; F1 is shown where supported |
| All tools | Reveal stages outside the short stage row |
| Options | Show the active stage's parameters, files, view settings and checks |
| Account menu | My robots, My boards, documentation, account functions and sign out |
| Theme | Choose available system/light/dark appearance; does not change geometry |
| Phone drawers | Open/close chat and Options to recover canvas space |

## Project stages and source

| Feature / where | How to use it; what to expect |
| --- | --- |
| Overview | Read project summary and the next useful action |
| Design loop | Inspect change impact and stale stages before rerunning checks |
| Requirements | Record task, dimensions and constraints; leave unknown measurements explicit |
| Electronics | Declare the actual compute brain, sensors, actuators and power assumptions |
| Device library | Read typed capabilities and cited mechanical/electrical facts |
| Custom device | Declare missing hardware and inspect its generated self-test requirements |
| CAD | Author parts, assembly and purchased-hardware placement |
| Model | Build the joint tree and URDF/MJCF; inspect frames, mass and motion |
| Analysis | Run supported dynamics/checks; read per-check scope and unsupported cases |
| Simulate | Explicitly start the available physics session or supported task mode |
| Control | Define functions and components, inspect model support, run scoped tests |
| Build guide | Read parts, assembly/bring-up tasks and open work for the real build |
| Firmware | Generate supported source from qualified inputs, then compile |
| Deploy | Read readiness and physical deployment gates |
| Lessons | Follow available guided exercises; teacher locks may limit which answers AI can provide |
| Files | Browse the single project tree and edit supported source |
| Logs | Search/filter recorded activity and open its associated result |
| History | Read saved edits, runs and versions with their original inputs |
| Versions | Name a checkpoint and read its actual readiness/blockers |

## CAD sketch and feature tools

beitlab CAD stores the editable timeline in `cad/bettercad.json`. Use **Browser** to find bodies, sketches, components and joints. Hover over a timeline icon for its name and operation; double-click to edit it.

| Feature | How to use it |
| --- | --- |
| Sketch | Choose a flat face or origin plane. In Browser, right-click a plane and use its Sketch command |
| XY / XZ / YZ | Use the named principal plane or an offset plane. Their positive normals are +Z, −Y and +X |
| Rectangle / circle / line / slot / polygon | Sketch the profile, enter its dimensions and close the outline before extruding |
| Dimensions and constraints | Set exact lengths, diameters and supported geometric relationships; inspect the remaining degrees of freedom |
| Finish sketch | Accept the profile and return to the solid tools |
| Extrude | Pick a closed region, enter Distance and choose New body, Join, Cut or Intersect |
| Profile / direction / extent | Check the selected region, side and termination in the extrusion panel |
| Revolve | Spin a planar section about a selected axis |
| Loft / sweep | Connect sections or move one profile along a path |
| Fillet / chamfer | Select intended edges and inspect the preview before accepting the size |
| Plane / Construct | Make a reference for sketches away from the origin |
| Pattern / Mirror | Repeat geometry with declared spacing, count or symmetry plane |
| Undo / redo | Revisit the last model edit |
| Timeline rollback | Step back to inspect the result at an earlier feature. Return to the end before checking the final assembly |
| Parameters | Name a dimension, use it in an expression and inspect dependent features after a change |
| Save | Commit the current beitlab CAD model to the Studio project |
| Show built CAD / Build CAD | Inspect the last server result or rebuild the saved source |
| Files | Read the saved beitlab CAD source, add a change note and compare history |

## Assembly and 3D inspection

| Feature | How to use it |
| --- | --- |
| New component | Group the bodies that must move together. Ungrouped bodies belong to the fixed base in the course |
| Joint | Select the component that moves, its parent, joint kind, axis, origin and limits |
| World hinge origin | Define the axis in world coordinates at the home pose. The pen example uses Z 38 and Z 61 mm |
| Fixed joint | Connect bodies rigidly |
| Revolute joint | Rotate around an axis with angular travel |
| Prismatic joint | Translate along an axis with linear travel |
| Link/root tree | Keep one connected root and one parent per child for Model |
| Assemble mode | Edit imported loose-part placements in `cad/assembly.yaml` |
| Concentric mate | Align axes; alone can leave slide/turn freedom |
| Coincident/offset mate | Align faces or establish a controlled separation |
| Angle mate | Resolve remaining placement turn; not the moving joint's range |
| Move/rotate gizmo | Adjust residual placement after mates; inspect local frame |
| Joint confirmation | A human checks imported joint intent; AI leaves proposed joints unconfirmed |
| Orbit / zoom / fit | Inspect the view; these do not edit CAD source |
| Exploded view | Separate display positions for understanding assembly |
| Section X/Y/Z | Reveal interior geometry without cutting the saved solids |
| Show standard parts | Toggle display of purchased geometry; classification and BOM remain |
| Auto / Full detail | Choose display fidelity; exports and checks use original geometry |
| Spinner / activity label | Indicates a pending job; read terminal status for its outcome |
| Model sliders | Explore kinematics within recorded joint limits |
| Stop at collisions | Browser pose guard, with adjacent/rigid exclusions and bounded coverage; not hardware protection |
| Zero pose / sweep | Use the available pose actions and inspect guard feedback |
| Frames / centres of mass | Inspect coordinate conventions and model properties where offered |

## Exports and file changes

| Feature | Procedure / distinction |
| --- | --- |
| Download STEP | Export the exact built CAD assembly; no native feature history |
| Printable parts ZIP | Export designed printable parts; purchased motors/fasteners stay excluded |
| Individual STL | Download a part mesh; verify mm for these CAD exports |
| Download URDF ZIP | Export successful model with portable mesh paths and provenance |
| Project ZIP | Keep a snapshot of the project's current files |
| Git bundle | Keep project history for external use; not required for the browser lesson |
| New file | Give a supported relative path, then save its content |
| Save (commit) | Persist source with a change note and new revision |
| Discard unsaved file changes | Reopen a file and confirm the discard prompt; not a rollback of a saved commit |
| Requirements Revert | Drop unsaved form changes using the Requirements form control |
| Read-only file | Follow the generating source instead of editing outputs/import originals |
| Stale badge | Result inputs differ from current saved inputs; rerun affected work |
| Conflict/reload | Review the latest saved version before reapplying your draft |

## Beitlab AI

| Feature | Procedure / distinction |
| --- | --- |
| Learn | Ask for concepts, predictions and hints; some lesson steps remain yours |
| Build for me | Request complete proposals, then inspect their concrete changes |
| Expert | Ask focused questions and narrow edits |
| Session list | Keep separate conversations within one robot |
| Session summary | Read/edit the summary used when a long conversation is compacted |
| File context | Save your work and open the relevant file before asking about it |
| Image attachment / clipboard paste | Add supported PNG/JPEG references; inspect thumbnails and remove mistakes |
| Image limits | Up to two images, 3 MiB each; a picture does not supply exact CAD dimensions |
| Thinking/tool steps | Inspect ongoing tool work and errors; activity is not completion |
| Temporary try | Agent may test proposed inputs without committing them |
| Proposed-file list | Open each file in the central review |
| Keep/Reject change | Select individual intended changes |
| Keep/Reject file | Decide a whole proposed file after reading it |
| Previous/next review file | Walk through a multi-file proposal before applying |
| Apply | Commit only kept changes and run selected follow-up stages |
| Reject all | Leave the saved project unchanged by that proposal |
| Ask Beitlab AI on an error | Attach that run's diagnostic context to a help request |
| Suggested messages | Often prepare a draft; read it before explicitly sending |
| Usage / allowance | Read account usage and limits; a chat mode does not bypass them |

## Control, experiments and account tools

| Feature | Procedure / distinction |
| --- | --- |
| Define a function | Name what the robot should do before choosing implementation |
| Describe existing control | Declare provided loops/feedback without pretending their parameters are known |
| Engineering details | Inspect typed component graph, ports, resources and assumptions |
| Component review | Review explicit source changes before Keep changes |
| Model support assessment | Read missing adapters/parameters instead of inferring readiness |
| Tests / Run test | Execute one supported declared test on saved inputs |
| Experiments | Browse named tests and their latest stored result |
| Plots | Inspect target/response and choose a recorded signal with units |
| Logs | Read saved process output or open Run output |
| Specifications | Read the exact saved source/settings for the selected run |
| More details | Open metrics, parameters and stored output files |
| Saved runs | Browse readable dates/results and open an older execution |
| Optional tracking columns | Add parameter/metric columns when useful |
| Compare | Select recorded runs and inspect differences in inputs and evidence |
| Controller lab / SIL | Where supported, design controllers and run real model/scenario SIL; distinct from component bench evidence |
| Training / policies | Read setup, training and evaluation separately; no real GPU training is implied by a configuration |
| My boards | Claim/view supported boards and their current state |
| Browser flashing | Supported boards and browser protocols only; does not qualify wiring/motion |
| Human terminal | Owner-authorized human-only channel; not an agent shell |
| Credits / billing | Inspect the environment label and actual credit/payment capability |
| Exhausted AI allowance | Each refused AI-spending attempt opens the credit-options dialog again; dismiss it to keep working manually |
| Sandbox purchase | Test credits/test-card behavior is not live payment or funded production AI |
| Teacher views | Inspect permitted student work and lesson progress; not ownership of another student's design |
| Example licenses | Read actual source and redistribution terms before sharing copied assets |

For a tool's engineering scope, trust its current diagnostic and saved result.
ROS 2 Studio bridging, automatic parametric rebuilding of arbitrary imported meshes,
general-purpose CAD constraints, public signup/wallet enforcement and unrestricted
robot deployment must not be inferred from these reference entries. The
[hardware lesson](11-hardware.md) explains the boundary after simulation.
