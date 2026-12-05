# Learn Beitlab Studio

Build the same little robot twice: once yourself, once with Beitlab AI.

This illustrated course starts with a plate and an arm, connects them with a pivot,
builds a robot model, edits the design, imports it into another project, and creates
and compares position-control experiments. You need an invited Studio account and
a browser. A computer is easiest for CAD; no programming experience is required for
the first three lessons. File-based control lessons explain the source you paste.

**Version:** Studio interface checked 2026-12-05. Screenshots show the local demo.
Use the Studio address from your invitation; the public documentation is not a login.
These lessons use a geometric demonstrator and an assumed mathematical drive model.
**Not verified on hardware.**

## Choose your route

| Lesson | You will make or learn | Suggested time |
| --- | --- | --- |
| [1. Find your way and start twice](01-start.md) | Two private projects with the same brief | 10–15 min |
| [2. Design the base and arm](02-cad.md) | Exact sketches, extrusions and bores | 25–40 min |
| [3. Assemble and generate the model](03-assembly-model.md) | A pivot with a −60° to +60° range | 20–30 min |
| [4. Change files and recover mistakes](04-files.md) | A 120 mm arm that keeps its pivot fixed | 15–25 min |
| [5. Import the same design](05-import.md) | STEP, URDF ZIP and loose-parts routes | 20–35 min |
| [6. Create position control](06-control.md) | A named function and a reproducible PI bench | 25–40 min |
| [7. Run and compare experiments](07-experiments.md) | A passing baseline and a failing low-gain run | 20–30 min |
| [8. Understand analysis and simulation](08-analysis-simulation.md) | Kinematic, live physics and model-test evidence | 15–25 min |
| [9. CAD tools in small exercises](09-cad-recipes.md) | Slots, patterns, face features, fillets and more | Optional practice |
| [10. Feature reference](10-feature-reference.md) | Where each tool lives and when to use it | Look up as needed |
| [11. Electronics, firmware and deployment](11-hardware.md) | What is needed after a simulation lesson | Read before hardware |
| [12. Teacher checklist and glossary](12-teaching.md) | Checkpoints for both routes | Use throughout |

Times are teaching estimates; server builds and AI responses add variable time.
At each lesson, follow **Do it yourself**, then repeat **With Beitlab AI** in the
second project. Both finish at the same **Check your result**. Keep the projects
separate so the second route does not overwrite your first one.

## The project you will reproduce

Imagine a flat pointer turning above a mounting plate. Looking down from above,
its pivot stays at the origin and its tip sweeps left and right. The two 8 mm bores
show where a shaft might go. This lesson does not design that shaft, its bearings,
a motor, mounting fasteners or their tolerances. It is a small mechanism to learn
Studio's workflow.

| Item | Exact starting value |
| --- | --- |
| Base | Rectangle 60 × 40 mm, depth 8 mm, centred at (0, 0) |
| Base bore | Diameter 8 mm, centre (0, 0), cut depth 8 mm |
| Arm | Rectangle 100 × 18 mm, depth 6 mm, sketch centre X = 40 mm |
| Arm bore | Diameter 8 mm, centre (0, 0), cut depth 6 mm |
| Parent/child | `base` → `arm` |
| Pivot anchor on base | (0, 0, 10) mm; leaves 2 mm above the 8 mm plate |
| Pivot anchor on arm | (0, 0, 0) mm in the arm's own coordinates |
| Axis and travel | +Z, −60° to +60° |
| First controller test | Target 30° after 0.5 s; total duration 6 s |

The arm extends from X = −10 to +90 mm, so its bore is 10 mm from the left end.
The later 120 mm arm uses centre X = 50 mm and extends from −10 to +110 mm.
This is why simply changing the length without changing the centre moves the
wrong end.

## Download the lesson files

- [Exact starting CAD source](downloads/features.json): compare with your saved `cad/features.json`.
- [Position-control bench](downloads/architecture.yaml): paste into `control/architecture.yaml` in lesson 6.
- [Exported STEP assembly](downloads/rotary-arm.step): use for lesson 5's geometry import.
- [Printable parts ZIP](downloads/rotary-arm-parts.zip): the two designed STLs for loose-parts practice.
- [Portable URDF ZIP](downloads/rotary-arm-urdf.zip): use for lesson 5's articulated import.

The STEP and ZIP are exports of this tutorial project. Keep the editable feature
source too: exchanging geometry does not preserve the sketch history.

## How to read the pictures and AI prompts

The course includes 158 actual Studio screenshots, including one directly below
each of its 137 numbered instructions and teaching checkpoints. Captions explain
what to inspect.
Click a picture on the website to open its full resolution. The AI text blocks
are prompts to send yourself. The CAD proposal/review screenshots now show a real
Beitlab AI turn on a disposable demo project; its applied feature file was checked
against the same manual reference. Other prompts remain instructional examples.
Orange outlines identify the control or value discussed in a step. Each numbered
action has its own screenshot directly below it; click to inspect full resolution.
Exact AI replies can vary, so compare the proposed file and shared checkpoints
instead of expecting word-for-word responses.

Reading this course sends no AI requests. Sending a message uses your account's
AI allowance. Previewing, applying, saving, building and making a version are
different actions; the next lessons show where each one happens.
