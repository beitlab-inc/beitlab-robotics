# Learn beitlab CAD with a two-servo drawing pen

Build a little head that points a pen at a sheet of upright paper. One MG90S servo turns the head left and right. The other tips the pen up and down. By the end of the course you can turn a circle or square on paper into a sequence of angles, run it in Studio, and see how closely the simulated pen follows the outline.

![The pen holder sits between the yoke ears, with two MG90S reference bodies visible in beitlab CAD.](assets/pan-tilt/current-servos.jpg)

**Start with [Create your two projects](01-start.md).** Use the Studio address in your invitation. The documentation is public. Project work happens in your signed-in browser. You can finish the design, control and experiment lessons without buying parts or sending an AI message.

## Follow the same project two ways

In **My robots → Build manually**, choose **beitlab CAD** for both copies. Name one `Pan–tilt pen — manual` and the other `Pan–tilt pen — AI`. In the first, follow the illustrated controls. In the second, give Beitlab AI the brief in the same lesson, inspect what it proposes, then perform the same build or test. Compare bodies, joint motion and the saved experiment results. Equivalent shapes can have different feature histories.

| Lesson | What to look for when you finish |
| --- | --- |
| [1. Open beitlab CAD](01-start.md) | Two independent projects, the editable timeline, and a prepared drawing brief |
| [2. Design the three parts](02-cad.md) | A 64 × 54 mm base, a yoke with a bore through both ears, and a hollow pen holder |
| [3. Assemble and generate the model](03-assembly-model.md) | A grounded base, pan and tilt hinges, and a generated model that moves at both joints |
| [4. Edit project files and add two MG90S references](04-files.md) | A measurable edit, its history diff and a named baseline |
| [5. Export and import CAD](05-import.md) | A STEP round trip, a portable URDF, and an explanation of which information each preserves |
| [6. Create a pan–tilt controller](06-control.md) | Two named position channels, a speed limit and a recorded step test |
| [7. Compare experiments](07-experiments.md) | Evidence of what happens when only the assumed tilt response slows down |
| [8. Trace a circle and square](08-analysis-simulation.md) | A table of paper points and angles, a Studio run for each path, and their plotted traces |
| [9. Practise sketches and features](09-cad-recipes.md) | A dimensioned sketch and extrusion you can reopen and edit |
| [10. Find a Studio tool](10-feature-reference.md) | A reference to CAD, workspace, AI, control and account tools |
| [11. Set up the physical pen](11-hardware.md) | A calibration and contact plan for your own servos, holder, board and paper |
| [12. Compare the two projects](12-teaching.md) | The same acceptance checks and evidence for either learning route |

## Review an AI proposal

This short example adds a sentence to the pen project's README. The screenshots show the real Studio review and save flow using a scripted test-provider reply. A live assistant may phrase its answer differently. The CAD lessons use the same review workflow for the editable model.

1. Open the assisted project's chat. Ask it to add one sentence to `README.md` describing the two MG90S servos, sliding pen holder and upright paper. When the reply lists a proposed file, select **README.md** to see what would change.

   ![The proposed README.md appears as a selectable file in the project conversation.](assets/pan-tilt/current-review-proposal.jpg)

2. Select **Whole file** to read the addition in context. Verify that the new sentence describes your setup and that your existing text is intact. The pictured project already contains a circle requirement. Choose **Keep** for the requested change. If the reply includes something unintended, use **Reject** for that change or **Reject all** to start again.

   ![Whole file highlights the new sentence about the two servos and shows the Keep and Reject controls.](assets/pan-tilt/current-review-diff.jpg)

3. Select **Apply what I kept**. Look for the saved-change entry in the conversation, then open `README.md` in **Files** to read the saved sentence. For a geometry edit, reopen **CAD** and run the lesson's CAD or Model check as well.

   ![Studio records the accepted change in the pen project's conversation after Apply.](assets/pan-tilt/current-review-saved.jpg)

If Studio opens the credit-options dialog, you can inspect the available purchase options or dismiss it and continue manually. Each later spending attempt checks the allowance again. [Account and credit controls](01-start.md).

## How the pen reaches the paper

Imagine a pencil pivoting about one end. Its tip traces a sphere. An upright sheet is flat, so the tip needs a little extra reach near the corners. A sliding insert and light axial spring let the pen move along its own length as the two servos turn. Lift the pen by hand between shapes.

The reference drawing centre is directly in front of the tilt pivot. The paper is 100 mm away. A 10 mm radius circle needs about 0.499 mm more reach at its edge than at the centre. The corners of a 20 × 20 mm square need about 0.995 mm more. The required spring travel also depends on the pen, initial compression and fixture you build. [Drawing geometry and shape lab](08-analysis-simulation.md).

| Reference dimension or setting | Value |
| --- | --- |
| Base | 64 × 54 × 4 mm |
| Yoke | 40 × 36 × 3 mm floor and two ears, each 26 × 3 × 30 mm |
| Ear bore | Ø12 mm across both ears, centred on the tilt axis |
| Holder | 24 × 18 mm back plate, 8 mm deep, plus a 30 mm sleeve with Ø18 mm outside and Ø12 mm through clearance |
| Pan hinge | base → pan_yoke, world (0, 0, 38) mm, +Z, −30° to +30° |
| Tilt hinge | pan_yoke → pen_holder, world (0, 0, 61) mm, −Y, −20° to +20° |
| Paper frame | Origin at the tilt pivot, paper at X = 100 mm, paper U along +Y and V along +Z |
| Test shapes | Circle radius 10 mm and square corners (±10, ±10) mm |
| Controller channels | Pan first, tilt second, both in radians |

## Working files

To keep the course together, download the workbook and open `README.md` after extracting it. The ZIP includes the screenshots, editable models, experiment files and a shape lab you can open directly in a browser. [Download the illustrated Markdown workbook](https://robotics.beitlab.com/assets/studio-tutorial/beitlab-cad-pen-workbook.zip).

| What you need | Download |
| --- | --- |
| The manual design you build from an empty editor | [Three parts](downloads/beitlab-cad/manual-parts.json) · [Parts with both hinges](downloads/beitlab-cad/manual-mechanism.json) |
| An editable sketch-based reference for comparing dimensions | [Practice timeline](downloads/beitlab-cad/practice.json) · [Finished parts](downloads/beitlab-cad/parts.json) |
| Reference poses or purchased servo envelopes | [Assembled two-hinge model](downloads/beitlab-cad/mechanism.json) · [Assembly with two MG90S references](downloads/beitlab-cad/with-servos.json) |
| Import exercises | [STEP assembly](downloads/pan-tilt.step) · [Teaching parts as STL ZIP](downloads/pan-tilt-parts.zip) · [Portable URDF and meshes](downloads/pan-tilt-urdf.zip) |
| The same experiment in both projects | [Baseline controller](downloads/architecture.yaml) · [Slow-tilt comparison](downloads/architecture-slow.yaml) |
| Shape calculations and saved Studio results | [Target points and angles](downloads/shape-targets.csv) · [Circle model run](downloads/circle-model-run.json) · [Square model run](downloads/square-model-run.json) · [Open the interactive shape lab](shape-lab.html) |

The downloadable model and control results are reproducible software exercises. The purchased servo envelopes help with layout. Measure your servo horns, bearings, insert, spring, travel and supply before fabrication. The control bench has no physical servo connection. Actual pen contact and ink traces are **not verified on hardware**. [Physical setup and calibration](11-hardware.md) · [TowerPro MG90S specifications](https://towerpro.com.tw/product/mg90s-3/).

## Studio guides

[Studio overview](guides/index.md) · [Getting started](guides/getting-started.md) · [Stage reference](guides/stages.md) · [CAD import guide](guides/import-cad.md) · [How Studio works](guides/how-it-works.md) · [Teaching with Studio](guides/teachers.md)

## Credits

beitlab CAD, the editor in Studio's CAD stage, is based on [BetterCad](https://github.com/kevinmcaleer/BetterCad) by Kevin McAleer, an open-source CAD tool that runs in the browser. BetterCad is released under the MIT License. Beitlab modified it for Studio and renamed it beitlab CAD, as the MIT License allows. The original copyright and licence notice ships with the editor.
