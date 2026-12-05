# 12. Teacher checklist and glossary

Run the course as paired work: a manual project and a separate AI-assisted
project. Learners should explain decisions in both. The AI project is not a
shortcut around reading source, plotting results or checking units.

## Suggested lesson structure

Use lessons 1–3 for a geometry/assembly session, 4–5 for revision/import, and 6–8
for control and experiment interpretation. The [CAD recipes](09-cad-recipes.md)
are extension work. Course times are estimates; allow for server builds.

Before starting, confirm that the class has invited accounts, can reach Studio,
and has the appropriate allowance if using AI. Keep demo-only data in the local
demo. Do not put a real customer's private design into a demo AI account. Read
any active project/lesson restrictions before requesting solutions from the agent.

## Shared acceptance checklist

| Checkpoint | Evidence to show in both projects |
| --- | --- |
| Start | Two named private projects, reopenable from My robots |
| Sketch | Exact base 60×40, arm 100×18, XY profiles |
| Features | Depths 8/6; 8 mm bores at local zero; editable history |
| Assembly | base→arm, one pivot, parent Z10/child Z0, +Z, ±60° |
| CAD/Model | Saved build outcomes and actual warnings; zero and ±30° poses |
| Edit | 120 mm arm centre X50; left edge/pivot retained; new saved change |
| Import | Correct source rights, fixed base, units, matching zero pose; imported joints reviewed |
| Controller | Three components, typed feedback, kp4/ki0.2, 100 Hz, assumed tau0.08 |
| Baseline | Actual saved RMS/final values; both declared criteria pass |
| Comparison | kp1 run with other settings fixed; older baseline still readable |
| Explanation | Why low gain can fail; what the assumed drive excludes |
| Source review | Smallest intended diff; no unrelated replacements |
| Limits | No claim of hardware qualification; no complete readiness claim from the scoped test |

For AI work, add the prompt, the proposed diff and which changes the learner
kept or rejected. Do not grade by exact phrasing of an agent reply. Compare IDs,
geometry, units, links and observed results. If the agent proposes a different
robot, ask the learner to identify the mismatch before applying it.

## Questions that reveal understanding

1. Why is the arm sketch centred at X40 while its hole is at X0?
2. Why do parent Z10 and child Z0 create a 2 mm gap?
3. How can CAD build successfully while Model reports disconnected parts?
4. What changes if you lengthen the arm to 120 but leave its centre at X40?
5. Does an 8 mm modelled bore guarantee an 8 mm shaft will fit after printing?
6. Why does naming a resource `pivot_axis` not connect this unbound bench to a MuJoCo motor?
7. How can a test process complete successfully and still report failed criteria?
8. Why does an old saved run keep kp4 after you change the current file to kp1?
9. What information does STEP omit compared with the editable feature source?
10. What would you have to measure before treating tau0.08 as identified drive data?

Expected reasoning: centred profiles and local coordinates; different local
anchors; connected model tree; fixed left-edge arithmetic; fabrication tolerances;
explicit runtime/actuator binding; process status versus performance; historical
input snapshots; sketch/joint semantics; actual step response and measurement setup.

## A fair manual/AI comparison

Keep dimensions, controller source, stimuli and thresholds identical. Let the
manual group use this course and supplied files. Let the AI group use prompts,
source comparison and normal review. Record time as an observation with build/AI
waiting time, not a universal productivity claim. Give both groups the same
final check and explanation questions.

When AI is unavailable, learners can complete the full core project manually and
annotate where they would have asked for help. That is different from an executed
AI-assisted session. Similarly, prompts printed in these docs are examples, not
claimed transcripts. The documentation's verification record distinguishes the
manual browser run from unexecuted paid AI paths.

## Compact glossary

| Term | Meaning in this course |
| --- | --- |
| Profile / sketch | Closed 2D shape used by a solid feature |
| Feature | Ordered operation adding, cutting or treating material |
| Offset | Profile location in the part's local coordinates |
| Extrusion | Depth along a sketch plane's normal |
| Part | Authored solid or purchased geometry instance |
| Link | Group of geometry that moves rigidly together |
| Joint | Allowed motion between parent and child links |
| Anchor | Connection point expressed in one part's own frame |
| Axis | Direction of a joint's rotation or translation |
| Zero pose | Assembly state when moving-joint values are zero |
| Mate | Placement relation used to assemble imported parts |
| URDF | Robot description of links, joints, geometry and inertial data |
| MJCF | MuJoCo model description used by supported physics simulation |
| PI | Proportional plus integral feedback controller |
| Reference / target | Requested position or other signal |
| Measured response | Recorded model or hardware output; read which source produced it |
| RMS error | Root mean square error over evaluated samples |
| Final absolute error | Magnitude of tracking error at the final evaluated sample |
| rad / rad/s | Angular position / angular velocity in SI units |
| Stimulus | Scheduled input change in a test |
| Criterion | Numerical condition used to evaluate a result |
| Experiment | Named test definition |
| Run | One execution with saved inputs, outputs and results |
| Assumption | A chosen value awaiting measurement or another source |
| Provenance | Where geometry, parameters or evidence came from |
| Sandbox | Isolated execution environment for supported project code |
| SIL | Software-in-the-loop test; read the named plant/scenario and scope |
| Commit | Saved source change with history |
| Version | Named checkpoint of the whole project |
| Stale | Result was made from inputs different from the current saved design |
| Readiness | Recorded supported stage qualification, not a claim from a screenshot |

## Where to go next

Use the [feature reference](10-feature-reference.md) for smaller tools, the
[hardware chapter](11-hardware.md) for next-stage prerequisites, and the actual
project's diagnostics when a lesson differs from the screen. For help, collect
its stage, source revision, exact error and intended result. Do not include
passwords, API keys or claim secrets in a screenshot or support note.
