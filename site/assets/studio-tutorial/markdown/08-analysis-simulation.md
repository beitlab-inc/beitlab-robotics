# 8. Understand analysis and simulation

**Goal:** choose a check that answers your question, and describe its limits.
A moving 3D object, a mathematical response curve and a physics simulation
answer different questions. Use the same distinction in both tutorial projects.

## Four kinds of evidence

| Tool | Question it can answer | What it does not establish |
| --- | --- | --- |
| CAD build and checks | Are the solids valid and the authored assembly geometrically consistent? | Strength, printed fit, payload, a functioning mechanism |
| Model sliders / motion preview | Does this joint tree move as intended within the tested geometry? | A motor's ability to follow that motion |
| Control-model experiment | Does the declared mathematical loop meet its criteria? | Automatic whole-body physics or hardware qualification |
| Live MuJoCo / supported SIL | What happens under the configured model, contacts, actuators and scenario? | A measured physical robot result |

A trajectory preview is especially useful for detecting the wrong joint axis.
A physics run is useful when the model includes the dynamics relevant to your
question. Neither makes missing drive data or electronic wiring appear.

## Do it yourself: inspect the arm

1. Build the current **Model** before entering Simulate. Check whether its result
   is current and whether it has warnings, such as passive joints/no actuators.

   <!-- step-shot:08-analysis-simulation--do-it-yourself-inspect-the-arm--1 -->

   ![The current arm model is built; review the actual model checks and passive-joint warning.](assets/steps/08-analysis-simulation--do-it-yourself-inspect-the-arm--1.jpg)

   <!-- /step-shot -->

2. Move `pivot` in Model. Confirm fixed base, travel and clearance as in lesson 3.

   <!-- step-shot:08-analysis-simulation--do-it-yourself-inspect-the-arm--2 -->

   ![Pose pivot at +30° to inspect the joint geometry; this slider does not execute the PI bench.](assets/steps/08-analysis-simulation--do-it-yourself-inspect-the-arm--2.jpg)

   <!-- /step-shot -->

3. Open **Analysis** from All tools. Review available settings and supported
   checks. Choose its build/run action only after reading what it will analyse.

   <!-- step-shot:08-analysis-simulation--do-it-yourself-inspect-the-arm--3 -->

   ![Read the analysis scope and settings before choosing Build analysis.](assets/steps/08-analysis-simulation--do-it-yourself-inspect-the-arm--3.jpg)

   <!-- /step-shot -->

4. Read every PASS/WARN/FAIL and its scope. An unsupported analysis should remain
   explicit; do not expect a custom arm to inherit balance-robot controllability
   or a ready LQR controller.

   <!-- step-shot:08-analysis-simulation--do-it-yourself-inspect-the-arm--4 -->

   ![Read the actual analysis outcome for this generic arm; balance-specific checks must remain explicitly unsupported.](assets/steps/08-analysis-simulation--do-it-yourself-inspect-the-arm--4.jpg)

   <!-- /step-shot -->

5. Open **Simulate** and its start action for the current model. Read the session
   mode and controls. A live session uses server computation after you start it.

   <!-- step-shot:08-analysis-simulation--do-it-yourself-inspect-the-arm--5 -->

   ![Start the current arm model in the actual server MuJoCo session and review its mode.](assets/steps/08-analysis-simulation--do-it-yourself-inspect-the-arm--5.jpg)

   <!-- /step-shot -->

6. Choose **Play**, observe the simulation clock, then pause. With this course's
   passive joint and no bound actuator, do not expect the PI bench to drive the
   arm in this session. A Z-axis flat arm may remain still without a disturbance. Imported descriptions
   can receive simulation-only position drives; these are separate from our PI bench
   and are not physical motor drivers.

   <!-- step-shot:08-analysis-simulation--do-it-yourself-inspect-the-arm--6 -->

   ![The real simulation clock has advanced, then paused. This passive arm has no bound PI drive.](assets/steps/08-analysis-simulation--do-it-yourself-inspect-the-arm--6.jpg)

   <!-- /step-shot -->

7. Use **End simulation** when finished, especially before leaving the computer.
   Keep any useful recorded output or notes about the exact model revision.

   <!-- step-shot:08-analysis-simulation--do-it-yourself-inspect-the-arm--7 -->

   ![End simulation closes the server session; the stopped state remains visible.](assets/steps/08-analysis-simulation--do-it-yourself-inspect-the-arm--7.jpg)

   <!-- /step-shot -->

If the interface refuses to start, read the actual diagnostic in Run output.
A current model, appropriate scenario and supported compute path are prerequisites,
not things to bypass. A warning can be informative without being a solid failure;
state what remained untested.

## An optional reference simulation

To explore a richer existing model, open **Try the Balance Robot** on My robots.
Read whether you are watching the labelled recorded replay or running a live
session on a private copy. A replay does not execute your new arm controller.
You may make your own copy explicitly, read its licenses and run its supported
check. Keep it separate from your tutorial arm so its hardware and controllers
do not quietly become part of the arm project.

Simulator reference models such as SO-101 and TurtleBot3 Burger use pinned
upstream models and have their own import and deployment restrictions. TurtleBot's
LiDAR demo is model-specific; it does not add a scanner to an arbitrary project.

## Task previews and custom simulation tools

The Simulate workspace can expose task controls based on the actual loaded model,
including joint movement and supported manipulation/navigation exercises. Choose
only tasks that show valid bindings for your robot. A plan or path drawn in a
browser is a kinematic preview unless the result explicitly names its physics
or SIL execution. Do not report a waypoint preview as autonomous navigation.

Advanced users can edit the supported declarative simulation configuration
through **Edit in Files**. Tool entries must bind to actual joints, actuators,
bodies and signals. Unsupported or absent bindings should be reported; inventing
a joint name does not add a physical actuator. User-authored calculations run
through Studio's fixed sandbox entry points, not a general agent shell.

## With Beitlab AI

> Inspect this project's current Model, Analysis and simulation capabilities.
> For the tutorial arm, explain what is passive, which physical actuators are
> absent, and which checks can actually run. Distinguish the Model slider,
> the control/architecture.yaml assumed-drive experiment, a kinematic task,
> and live MuJoCo. Use saved diagnostics. Recommend one useful next check;
> do not copy the Balance Robot's controller, infer a board or claim that
> the PI bench is already bound to the MuJoCo model.

If you run a simulation, ask the assistant to explain that actual run afterward.
Keep the same standard of evidence you used in the manual route.

## Check your result

You can name the source revision, mode and limits of each result. Your notes say
which check ran, what it observed and what remains unknown. End any active
simulation. All course results remain **not verified on hardware**.

Next: [practise the smaller CAD tools](09-cad-recipes.md) or use the
[feature reference](10-feature-reference.md).
