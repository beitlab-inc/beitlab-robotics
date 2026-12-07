# Learn Studio: a two-MG90S pan–tilt pen

Build one small project yourself, then repeat it with Beitlab AI. The head pans
left/right and tilts up/down. A pen in a **passively sliding, spring-loaded holder**
draws small circles and squares on **upright paper**. There are two servo channels;
you lift the pen manually between strokes. This is not a horizontal XY plotter.

The course teaches browser CAD, purchased-part references, joints, Model, source
edits, imports, position control, saved experiments and the conversion of a 2D
shape into coordinated servo commands. You need a Studio invitation and a desktop
browser for authoring. No CAD software, terminal, Python or Arduino installation
is required to complete the Studio course.

For both course projects, choose **Build manually** and start in **beitlab CAD**.
The manual and AI exercises work on the same editable timeline in `cad/bettercad.json`.
Lesson 2 supplies a practice model with eight positioned sketches. You inspect
the profiles, finish their extrusion dimensions and check the resulting three bodies.

**Checked:** 2026-12-07. Pictures are actual browser captures of the local invited
demo, with orange outlines identifying controls. Click website pictures for full
resolution. Each numbered procedure has an adjacent screenshot.
The documentation website is not the Studio login; use your invitation's address.

**Hardware scope:** this is a CAD teaching layout and an assumed servo-response
bench. MG90S bracket fit, the compliant insert, bearings/horns, wiring, force and
actual ink traces still need qualification. **Not verified on hardware.**

![The three designed bodies and two MG90S references in the beitlab CAD editor](assets/pan-tilt/bc-servos.jpg)

## Why the pen needs a sliding holder

A fixed pen tip at a fixed distance from two intersecting rotary axes stays on a
sphere. A sheet of paper is flat. Tilting a rigid pen therefore loses contact or
pushes too hard. A guided axial slide and light spring let the tip reach the paper
at different distances while the servos set direction. The pen must slide along
its own axis; a flexible bracket that bends sideways changes the geometry.

The first drawing is only 20 mm across, with the paper 100 mm from the axes'
intersection. Extra reach is about 0.499 mm at the circle edge and 0.995 mm at a
square corner. These are geometric values, not measured spring performance.
[Lesson 8](08-analysis-simulation.md) explains preload and calibration.

## Follow the lessons

| Lesson | What you will produce |
| --- | --- |
| [1. Start two projects](01-start.md) | Separate manual and AI copies; a clear drawing brief |
| [2. Design three simple parts](02-cad.md) | A base, U-shaped pan yoke and bored pen-holder envelope |
| [3. Assemble two axes](03-assembly-model.md) | base → pan_yoke → pen_holder, with pan and tilt joints |
| [4. Add MG90S references and edit files](04-files.md) | Two purchased servos, an intentional revision and recoverable history |
| [5. Import and export](05-import.md) | STEP, portable URDF and a loose-parts exercise |
| [6. Make the two-axis control bench](06-control.md) | Position targets, speed-limited commands and assumed internal servo loops |
| [7. Compare experiments](07-experiments.md) | Baseline versus a slower tilt response, with saved evidence |
| [8. Draw circles and squares](08-analysis-simulation.md) | Cartesian points → angles → tested model response → physical command recipe |
| [9. Practise CAD tools](09-cad-recipes.md) | Sketch locks, outlines, slots, patterns and face operations |
| [10. Studio feature reference](10-feature-reference.md) | Where the smaller tools live and what they establish |
| [11. Prepare the physical system](11-hardware.md) | Servo calibration, a paper fixture, wiring requirements and deployment gates |
| [12. Teach and assess](12-teaching.md) | Matching acceptance checks for both learning routes |

Complete the manual route first. In a second private project, use each lesson's
AI brief and review the result. The sources and acceptance criteria are shared;
exact assistant wording is not part of the acceptance test. Reading a prompt costs
nothing. Sending it uses the current account allowance.

## The exact reference project

| Item | Reference |
| --- | --- |
| Base | 64 × 54 × 4 mm, XY, centred at zero |
| Yoke floor | 40 × 36 × 3 mm |
| Yoke ears | 26 × 3 mm at world Y ±16.5, Z 41; extrude 30 mm |
| Ear bores | Nominal diameter 12, XZ at world (0, 18, 61), Forward 36 |
| Holder back plate | YZ 24 × 18 mm, Forward 8 along +X |
| Holder sleeve | YZ diameter 18 at X 8, Forward 30 |
| Holder bore | YZ diameter 12 at X 0, Forward 38 |
| Pan | base → pan_yoke; world origin (0, 0, 38); +Z; ±30° |
| Tilt | pan_yoke → pen_holder; world origin (0, 0, 61); −Y; ±20° |
| Drawing origin O | World (0, 0, 61) mm in the reference zero pose |
| Paper | Upright plane X 100 relative to O; U=+Y, V=+Z |
| First shapes | Radius 10 circle; square corners (±10, ±10), in mm |
| Command order | [pan, tilt], in radians in the control file |

The yoke and holder are teaching geometry. The holder's Ø12 through bore is
clearance for a sliding insert. The yoke's separate Ø12 transverse bore locates
the tilt axis. Measure the actual insert, horn and supporting bearings before fabrication.
The two library servo instances show purchased envelopes and host ownership. They
do not supply missing fasteners, support bearings or electronic control bindings.

## Download the files

- [beitlab CAD practice model](downloads/bettercad/practice.json) with eight editable sketch and extrusion pairs.
- [Finished parts](downloads/bettercad/parts.json) and [assembled mechanism](downloads/bettercad/mechanism.json) for checking your work.
- [beitlab CAD with two MG90S references](downloads/bettercad/with-servos.json), used in [lesson 4](04-files.md).
- [Control architecture](downloads/architecture.yaml): the complete two-axis bench and three tests.
- [Slow-tilt comparison](downloads/architecture-slow.yaml): one model-frequency change.
- [Shape target table](downloads/shape-targets.csv): mm, radians, degrees and extra pen reach.
- [STEP assembly](downloads/pan-tilt.step), [printable teaching parts](downloads/pan-tilt-parts.zip),
  [portable URDF](downloads/pan-tilt-urdf.zip): exports of this course's actual project.
- [Actual Studio circle model run](downloads/circle-model-run.json) and [square model run](downloads/square-model-run.json): load these in the lab to inspect reference model traces.
- [2D shape lab](shape-lab.html): browser drawing preview, YAML export and saved-result inspection.

The lab's preview is labelled as a mathematical illustration. Actual Studio
experiment results can be loaded separately. Neither is a photograph of ink on
paper, a physical feedback measurement or a hardware qualification.

## MG90S sources and honest assumptions

The [TowerPro MG90S maker page](https://towerpro.com.tw/product/mg90s-3/) gives a
22.8 × 12.2 × 28.5 mm envelope, 13.4 g mass and a 4.8 V operating entry. The page's
ratings at other voltages do not, by themselves, establish a permitted supply
range for your particular units. Confirm the units you own before powering them.
The course's simplified CAD, response frequency/damping, pulse calibration and
current allowance are separately identified as measurements or assumptions.
