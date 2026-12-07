# 12. Teach the same project with and without AI

**Goal:** learners explain how a paper-space shape becomes two coordinated angle
commands, and separate CAD/model evidence from a real drawing.

## Suggested sessions

Session 1: start, complete eight beitlab CAD extrusions, assemble two joints and pose both axes.
Session 2: add purchased servo references, revise a bore/length pair and import an
export. Session 3: run the two-axis bench and slow-axis comparison. Session 4: derive
the paper map, run circle/square experiments and assess contact/driver prerequisites.
No hardware or AI allowance is needed to complete the core Studio exercises.

| Shared checkpoint | Evidence in manual and AI projects |
| --- | --- |
| Private source | Two named, separately reopenable projects |
| CAD | Three designed parts, eight ordered features, exact reference planes/offsets |
| Assembly | base → pan_yoke → pen_holder; pan +Z; tilt −Y; world origin Z = 61 mm |
| Purchased references | Two mg90s instances, correct hosts, excluded from printable parts |
| Revision | Sleeve 30→34 and bore 38→42 together; old source/history remains readable |
| Import | Source rights, correct units/base; articulation reviewed rather than inferred from appearance |
| Control | [pan,tilt], position interfaces,50 Hz model rate, bounded speed and assumption provenance |
| Step test | Actual saved four-criterion baseline, compared with one slow-tilt change |
| Shape | Same 24-interval targets, bounded ranges and actual model execution |
| Contact | Required variable reach, passive slide, preload/travel limits and manual pen lift explained |
| Physical commands | Calibrated neutral/sign/slope, clamped pulses, known board/driver prerequisites |
| Limits | No invented encoder feedback, ink trace or hardware qualification |

For AI work collect the prompt, proposed file/diff, what the learner kept/rejected
and the actual source/test result after apply. Grade the shared numerical and
mechanical checkpoints, not an assistant's wording. Prompts in these docs are
instructional text unless the verification record explicitly identifies an
executed AI turn. Screenshots never stand in for actual physical drawing evidence.

## Questions to check understanding
1. Explain why a rigid pen on a pan–tilt head cannot remain on a flat sheet, and which passive movement solves that contact geometry.

   ![Reach changes across a flat page even when two rotation axes intersect.](assets/pan-tilt/shape-lab-angles.jpg)

2. For (U,V)=(10, 10) mm and D 100 mm, explain why the two target angles are approximately 5.7106° and 5.6824°, not equal to the coordinates.

   ![Length coordinates must be converted through the inverse geometry.](assets/pan-tilt/shape-table.jpg)

3. Explain why tilt about−Y gives upward-positive movement in this course, and why servo wiring/horn orientation may still require a separate pulse sign.

   ![Joint geometry and physical PWM calibration are distinct conventions.](assets/pan-tilt/bc-joint-tilt.jpg)

4. Explain how the slow-tilt process can finish and reach its last point while failing the RMS tracking requirement.

   ![Saved metrics describe tracking over time, not just the final pose.](assets/pan-tilt/experiment-compare.jpg)

5. Identify which line is a Cartesian plan, which is a loaded model response, and what extra evidence would be required to call either an observed ink trace.

   ![The lab labels planned and executed model data separately from physical measurements.](assets/pan-tilt/shape-lab-result.jpg)

6. Explain why two servos cannot also supply independent pen-up motion and why the operator must raise the pen before approach or repositioning.

   ![A software path must respect the actual mechanical degrees of freedom and deployment gates.](assets/pan-tilt/hardware-blockers.jpg)

## Glossary

| Term | Meaning here |
| --- | --- |
| Pan / tilt | Vertical-axis azimuth / upward-positive elevation |
| Frame | A declared origin and axis convention |
| World hinge origin | Point on the rotation axis in beitlab CAD at the home pose |
| Inverse map | Paper(U,V) → ordered pan/tilt targets |
| Forward map | Two angles → intersection with the declared paper plane |
| Passive travel | Unpowered sliding displacement required to keep the pen in contact |
| Preload | Spring compression before tracing; must not bottom out or vanish |
| Position servo | A provided internal position loop, requested through its driver |
| Model state | Simulated response; not a physical encoder reading |
| PWM pulse width | Driver command duration within each frame, calibrated per servo |
| Response frequency | Assumed model dynamic parameter; not PWM repetition frequency |
| Reference rate limit | Bound on how fast requested joint position changes |
| RMS / final error | Error over samples / error at the final evaluated sample |
| Commit / version | Saved source change / named complete project checkpoint |
| Stale | A result's inputs differ from current saved source |

**Lesson submission:** show CAD and Model checks, the two-axis baseline/comparison,
planned and reconstructed model paths, and a list of remaining physical work.
Say **not verified on hardware** unless you separately performed and recorded the
real drawing with the actual board, units, fixture and calibration.
