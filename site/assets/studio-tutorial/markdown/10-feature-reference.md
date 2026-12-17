# 10. Find the right Studio tool

Begin with the result you want. To make the pen sleeve longer, edit a feature **inside Beitlab CAD**. To check the robot built from that saved feature, choose **CAD → Parts → Build CAD** and inspect **Built model**. To see whether the new model follows a square, open its **Control** experiment. Each works on a different part of the same private project.

| I want to… | Start here |
| --- | --- |
| Make a solid, add a hole or turn a part into a moving component | [CAD design](02-cad.md) · [Assembly](03-assembly-model.md) |
| Draw a measured profile, make an extrusion or practise camera controls | [CAD practice](09-cad-recipes.md) · [Camera exercise](01-start.md) |
| Edit a file, compare two revisions or add purchased servos | [Files, dimensions and history](04-files.md) |
| Bring in an existing part or an articulated robot, or send someone the printable files | [Import and export](05-import.md) |
| Turn paper coordinates into servo angles or compare saved runs | [Create the controller](06-control.md) · [Run experiments](07-experiments.md) · [Analyse shapes](08-analysis-simulation.md) |
| Qualify hardware or structure a class exercise | [Hardware](11-hardware.md) · [Teaching](12-teaching.md) |

## The native CAD editor

The inner **Model**, **Assemble**, **Inspect**, **Drawing**, **Render** and **Electronics** tabs belong to the CAD editor. The Browser lists the document's bodies, sketches, components, joints and poses. The timeline records the ordered construction steps. A computer screen can show the ribbon; a narrower view groups tools in menus.

### Build and modify solids

| Tool | What to select or enter |
| --- | --- |
| Library | Insert a Box or Cylinder, then set its dimensions. The manual pen uses these primitive solids as stock and cutting tools. |
| Select, Move, Turn | Pick a body. Use the axes and numeric fields to place it relative to the model origin. Check both the direction and the unit before accepting. |
| Sketch (K), origin plane or planar face | Choose the plane on which to draw. The positive normal is +Z for XY, −Y for XZ and +X for YZ. An offset is measured along that normal. |
| Line, rectangle, circle, arc, ellipse, slot, polygon, spline | Build a profile from sketch entities. Close the perimeter if you want a solid extrusion. Use construction lines to locate geometry. |
| Sketch dimensions, constraints and snap | Dimension a line, radius or separation. Horizontal, vertical, coincident and other available relationships restrict motion. Read the degrees of freedom while editing. |
| Sketch palette | Toggle grid, snap, points, dimensions, constraints and projected geometry. **Find open ends** helps you locate gaps in a profile. |
| Finish sketch, Extrude (E) | Finish the sketch, pick a closed region, set direction and distance, then choose the solid operation. A cut needs existing material along its path. |
| Revolve, Loft, Sweep | Revolve a section about an axis, connect profiles on different planes or move a profile along a path. Selection order matters for Loft. |
| Push/pull, Offset face, Shell | Select the target face. Move it, offset it along its normal or pick a face to leave open in a hollow body. |
| Combine, Split body | For Combine choose the target, tool bodies and Join, Cut or Intersect. For Split choose the cutting face or plane. |
| Hole, Fillet, Chamfer | Place a hole on a flat face. Select edges for a radius or a bevel. Check the result at the size you entered. |
| Construct, Plane, Pattern, Mirror | Create a plane, axis or point for later features. Repeat a body with a count and spacing or mirror it across a plane. |
| Canvas, Decal, Gear, Mount | Put an image on a plane for tracing or on a face as a decal. The gear and mount tools provide their own size and placement inputs. |
| Parameters, timeline, Undo and Redo | Use named sizes and expressions where the field accepts them. Double-click a feature to edit it. Moving along the timeline shows intermediate geometry. Return to the end to inspect the final solid. |
| Save | Focus the inner editor and use **Ctrl+S** or **⌘S**. Studio commits `cad/beitlab-cad.json` and any referenced assets together. **History** identifies the saved revision. |

### Assemble and inspect in the editor

![The native Assemble ribbon shows Component, Joint, Rigid group, Save pose, Drive link, Clashes and Sweep.](assets/pan-tilt/current-reference-assemble.jpg)

| Tool | Try it on the pen |
| --- | --- |
| Component | Group bodies that move together. The tilt servo case belongs to the yoke component. Unassigned bodies form the base link in this course. |
| Joint | Pick a parent and moving child. Set the axis, origin and limits. The pen uses two **Hinge** joints. A slider gives linear travel, a wheel continuous rotation and a fixed joint a rigid connection. |
| Rigid group, Drive link | Group parts with a fixed relationship or couple available joint motion. Independent pan and tilt each retain their own joint. |
| Save pose, Sweep, Clashes | Store a named configuration, move through available travel and inspect possible intersections. Restore **Home** before comparing geometry at rest. |
| View cube, Fit, named views | Click a face of the cube for a principal view, use **Fit** to frame the bodies and save a repeatable camera angle. Shift + left-drag orbits, right/middle-drag pans and the wheel zooms. |
| Measure, Section | Pick geometry to measure a length, gap or angle. Move a section through the sleeve to see the bore. |
| Overhangs, Thin walls | Inspect the model using the editor's print checks and selected settings. Verify a real print independently. |

![Native Inspect opens measurement, section, overhang, thin-wall and clash controls.](assets/pan-tilt/current-reference-inspect.jpg)

### Drawings, renders and exchanged files

![Drawing offers a new sheet, a sheet for every part or a drawing from sketches.](assets/pan-tilt/current-reference-drawing.jpg)

| Workspace or command | Result |
| --- | --- |
| Drawing | Start a sheet with **New drawing**, **Every part** or **From sketches**. Place and dimension the required views. A drawing sheet documents the part. |
| Render | Compose a visual representation of the model. Keep engineering dimensions and joint verification with the features and model reports. |
| Electronics in the editor | Opens the editor's electronics design workspace. Use the outer Studio **Electronics** stage for the robot's declared board, sensors, actuators and resources. |
| Import STL, STEP or 3MF | Drag a supported geometry file onto the editor or use its import command. Look for the resulting **Import** step and body in the Browser. |
| Import as a reference | Add geometry for positioning or checking another part. Inspect the owning component and the result of a Studio CAD build when classifying course hardware. |
| Editor Export | Choose the bodies, format and available resolution. The dialog offers STL, 3MF, STEP, GLB/glTF and URDF according to the selection. Use the course's **CAD → Built model → Download URDF ZIP** for the tested robot-tree round trip. |

## Studio home, project stages and results

The outer Studio stage bar changes the project task. **Options** changes with the selected stage. **All tools** exposes stages outside the short bar. Use **Search commands…** or **F1** to look for an action, and close chat or Options to reclaim canvas space on a phone.

| Where | How to use it |
| --- | --- |
| My robots, Build manually | Name a private project with **Beitlab CAD** and resume it from this page. An idea typed into the home input goes to AI when you send it. |
| Example preview, Create | Inspect a reference example, then create your own editable copy. Read the description and source licence for the chosen balance, arm, humanoid, vehicle or simulator example. |
| Import a design | Start a new robot from a STEP assembly, a URDF ZIP or loose parts. Review units, warnings, orientation, base type and source rights at the importer. |
| Getting started, account menu | Replay the Studio tour, find the documentation, return to projects or boards and manage account preferences. |
| Overview, design loop | Read project status, inspect affected stages and find the next saved input or check. |
| Requirements, Electronics | Record the task and limits, then choose an actual brain, sensors, actuators and resources. The device library provides evidence. A custom device needs its own identification and checks. |
| CAD → Design, Parts, Build CAD | Edit and save in Design. Build CAD generates the parts and then the robot model. Inspect the result in Parts and read the checks in Run output. |
| Built CAD Options | Inspect designed and purchased parts. Explode the view, select an X/Y/Z section, toggle standard parts or change available detail settings. |
| Built CAD exports | **Download STEP** exports the full solids. **Download printable parts (ZIP)** packages designed parts. Use individual STL downloads where shown. |
| Imported loose-parts Assemble | Work with detected faces, axes, links and residual placement. Concentric mates align axes, coincident/offset mates position faces and angular mates set orientation. Save the placement and review joint intent. |
| CAD → Built model | Build the connected tree and inspect its root, joints, transforms and mass data. Use the pose sliders, frames, zero pose or sweep. **Stop at collisions** is a browser pose guard with exclusions for adjacent or rigid parts. |
| Built model export | **Download URDF ZIP** includes the robot description and meshes relative to it. Read the warnings and units before using it elsewhere. |
| Files, Save (commit) | Open an editable relative path or choose **New file**. Add a change note and save. Generated results and imported originals can be inspected at their permitted locations. Keep edits across a conflict by copying your draft, reopening the latest source and reconciling it. |
| History, Versions | Expand a History entry for the exact diff. In **Versions → Options**, enter a name and notes and choose **Make version** to identify a complete project checkpoint. |
| Project ZIP, Git bundle | Download the current project snapshot or its Git history when those export choices are offered. These are project backups. The model importer expects its own STEP, URDF or loose-parts input. |
| Analysis, Simulate | Inspect available model checks, frames and numerical evidence. Start a supported simulation mode and distinguish a browser preview from a recorded run. |
| Control, Engineering details | Define a robot function or describe existing control. Inspect components, ports, units, resources and missing model bindings. Changes are reviewed before they become project source. |
| Tests, Run test | Select a named supported test, verify the inputs and run it against the saved architecture. The course's circle and square experiments exercise a servo response model. |
| Experiments, Plots, Logs, Specifications | Open a saved run, inspect target and response, read process output and identify its exact settings. Use optional metrics and parameter columns to compare recorded runs. |
| Controller lab, training, evaluation | Where supported, design controllers, run software-in-the-loop, configure policies and inspect training/evaluation records. They have separate configuration, compute and evidence requirements. |
| Build guide, Firmware, Deploy, My boards | Review physical assumptions, compile supported firmware and inspect board or deployment gates. The course hardware chapter covers what must be measured before physical motion. |
| Lessons and teaching | Work through guided steps, replay checks and inspect permitted progress. Roles and lesson settings control who can review or supply answers. |

## Beitlab AI in a private project

| Action | What you do |
| --- | --- |
| Enhance prompt | Review an optional draft before you send it. Generating or revising a draft uses AI credits. |
| Use answers | Review the answers in the message box and choose Send. For a new Build for me project, agree on the task, first version and acceptance criteria, clear blocking questions and apply the reviewed requirements. |
| Choose Learn, Build for me or Expert | Ask for one hint, a complete reviewable proposal or a narrow technical question. Attach the relevant project stage or saved file context. |
| Add reference images | Paste or attach supported PNG/JPEG references. Inspect the thumbnails, remove unintended images and state the dimensions in your message. |
| Sessions and summary | Switch conversations within the project. Review and update a compacted summary when a long exchange needs corrected context. |
| Watch tool activity | Read the actual try/check outcome and the resulting proposed files. A CAD try uses typed edits and the kernel before the reviewed candidate reaches your saved source. |
| Review, Keep/Reject, Apply what I kept | Read each file and its diff. Keep or reject individual changes or the whole file. Apply the set you chose and run the same checks as on the manual route. |
| Ask Beitlab AI on a diagnostic | Open the failed run, read its output and use the help action to attach the relevant context. Read suggested messages before sending them. |
| Usage, credits and billing | AI and GPU jobs share one balance. Owners can check **Credits left**. If a request is declined, choose **Continue manually**. [Keep costs down](guides/getting-started.md#limits). |

The illustrated review covers proposed files, individual changes, applying and finding the saved commit. [Review an AI proposal](README.md#review-an-ai-proposal)
