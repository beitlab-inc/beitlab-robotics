# 6. Create position control

**Goal:** create a named function **Rotate the arm** and a PI position-control
bench, with the same saved configuration in both tutorial projects. Use the
native project from lessons 1–3. The import exercise is independent.

## Know exactly what this experiment proves

The arm's Model slider checks geometry and kinematics. The experiment in this
lesson runs a mathematical loop: position reference → PI controller → assumed
velocity drive → measured position feedback. The resource `pivot_axis` is deliberately unbound: it represents the same
rotary-axis idea, but has no `joint` binding. This does **not** make the component
bench a live MuJoCo actuator or a physical motor. It does not derive the drive response from the CAD's inertia,
friction, load or electronics.

We assume a provided inner velocity loop with response time 0.08 s. No motor is
selected, purchased or configured. The built-in adapter's manufacturer/provided
label describes the kind of loop being modelled; it is not a manufacturer test
report. You will deliberately change this assumption in lesson 7.

## Understand the three components

| Component ID | Job | Input → output |
| --- | --- | --- |
| `target` | Requests one rotary position | Experiment stimulus → rad |
| `position_pi` | Turns position error into requested velocity | Reference and measured rad → rad/s |
| `pivot_drive` | Models an inner velocity drive | Requested rad/s → measured position and velocity |

The PI controller uses error = reference − measured position. The proportional
term responds to present error; the integral term accumulates error. A velocity
limit keeps its requested speed within ±1 rad/s. This is an assumption to study,
not a qualified hardware limit.

| Setting | Exact baseline value |
| --- | --- |
| Coordinate / channel count | rotary / 1 |
| Component update rate | 100 Hz |
| Proportional / integral gains | `kp: [4.0]`, `ki: [0.2]` |
| Controller velocity limit | `limit: [1.0]` rad/s |
| Resource max velocity | 1.5 rad/s |
| Resource position range | ±1.0471975511965976 rad, or ±60° |
| Assumed drive response | `tau_s: 0.08` s |
| Target step | 0 → 0.5235987755982988 rad (30°) at 0.5 s |
| Experiment duration | 6 s |
| Pass criteria | RMS position error ≤0.15 rad; final absolute error ≤0.01 rad |

## Do it yourself: create the complete source

This first controller lesson uses a supplied source file so every learner gets
identical components, connections and tests without needing a general block editor.
You still author it through the browser and can inspect every setting.

1. Open [architecture.yaml](downloads/architecture.yaml). Download it or open it
   as text. Copy the **whole file**, not just its first screen.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--1 -->

   ![Copy the entire supplied architecture YAML, including components, connections and experiment.](assets/steps/06-control--do-it-yourself-create-the-complete-source--1.jpg)

   <!-- /step-shot -->

2. Open your native tutorial project → **All tools → Files**.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--2 -->

   ![Open the native tutorial project’s Files stage.](assets/steps/06-control--do-it-yourself-create-the-complete-source--2.jpg)

   <!-- /step-shot -->

3. Click **New file**. Enter `control/architecture.yaml` in **Path in the project**
   and choose **Create**. If it already exists, inspect it before replacing it;
   use an empty tutorial project rather than overwriting another controller.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--3 -->

   ![Create control/architecture.yaml at the exact supported path.](assets/steps/06-control--do-it-yourself-create-the-complete-source--3.jpg)

   <!-- /step-shot -->

4. Paste the complete supplied file into the editor.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--4 -->

   ![Paste the complete configuration, preserving YAML indentation.](assets/steps/06-control--do-it-yourself-create-the-complete-source--4.jpg)

   <!-- /step-shot -->

5. Enter `Add tutorial position controller and assumed drive bench` in **Change note**,
   then click **Save (commit)**.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--5 -->

   ![Save the controller configuration as a normal manual commit.](assets/steps/06-control--do-it-yourself-create-the-complete-source--5.jpg)

   <!-- /step-shot -->

6. Open **Control**. You should see **Rotate the arm**. Choose **Open Rotate the arm**.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--6 -->

   ![The saved configuration exposes Rotate the arm as a named function.](assets/steps/06-control--do-it-yourself-create-the-complete-source--6.jpg)

   <!-- /step-shot -->

7. Open **Engineering details** to inspect the components and their interfaces.
   Read declarations and model assumptions. A valid declaration says the graph
   is consistent; it does not say a real drive exists.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--7 -->

   ![Engineering details shows the typed graph and its assumed model support.](assets/steps/06-control--do-it-yourself-create-the-complete-source--7.jpg)

   <!-- /step-shot -->

8. Open **Tests**, select **Arm tracks 30 degrees**, and choose **Run test**.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--8 -->

   ![Choose Arm tracks 30 degrees and run its declared test.](assets/steps/06-control--do-it-yourself-create-the-complete-source--8.jpg)

   <!-- /step-shot -->

9. Wait for completed output. Read both criteria and their values. If the Run
   output panel covers the result, close that panel after checking it.

   <!-- step-shot:06-control--do-it-yourself-create-the-complete-source--9 -->

   ![Read both criterion values after the sandbox test completes.](assets/steps/06-control--do-it-yourself-create-the-complete-source--9.jpg)

   <!-- /step-shot -->

![The exact architecture file open in Studio Files](assets/06-control-file.png)

*The YAML file defines the function, its resource, components, signal connections,
mode and experiment. Saving this source is a normal manual project edit.*

![Control showing the named Rotate the arm function](assets/07-control-function.png)

*Open the named function before its Tests. Other robot examples can show other
functions; this lesson does not require a rover template.*

## Read the source without learning all YAML at once

- `schema` identifies the supported format; leave it unchanged.
- `subsystems` names the function you see in the interface.
- `resources` declares the rotary axis, its units/limits and its model assumptions.
- `components` lists the three executable model adapters and their parameters.
- `ports` names each signal direction, units and freshness requirements.
- `connections` wires the target, velocity command and measured feedback.
- `modes` selects which components participate together.
- `experiments` defines the stimulus, duration and numerical pass criteria.

Indentation matters. `kp` and `ki` are one-element lists because this controller
can have multiple axes. For this lesson, keep one axis and one number per list.
Never connect radians directly to radians per second to bypass an error: that
would connect different physical quantities.

## With Beitlab AI

You can create the same file manually in both projects and use AI to explain it.
To practise AI-assisted creation, open the empty Control stage of the AI project,
open its assistant and send:

> Create the same `control/architecture.yaml` as the supplied tutorial bench.
> Use schema `beitlab.control-architecture/1`, function id `arm_motion`, title
> Rotate the arm; resource `pivot_axis` with no joint binding, rotary, velocity
> interface, ±pi/3 position range, max velocity 1.5 rad/s. At 100 Hz connect
> `reference_axes` target (size 1, rotary) → `axis_position_pi` position_pi
> (kp [4.0], ki [0.2], limit [1.0]) → `axis_velocity_drive` pivot_drive
> (rotary, tau_s 0.08 explicitly an assumption), and feed its position back
> to measured. Define rotate mode and pivot_step / Arm tracks 30 degrees:
> 6 s, target [pi/6] at 0.5 s; position_pi tracking_rms ≤0.15 rad and
> tracking_final_abs ≤0.01 rad. Use typed supported ports. Do not add a
> board, real driver or readiness claim. Explain each component and propose
> the complete file for my review.

Compare the proposed file with the supplied YAML before applying it. IDs, adapters,
ports, units, connections and experiment criteria should agree; comments and
formatting can differ. If exact reproduction is the priority, paste the supplied
file and ask the agent to explain it instead of regenerating it. Then perform
the same Open function → Tests → Run test sequence.

## Check your result

Both projects have the same saved controller parameters and test specification.
A successful baseline is approximately RMS `0.1062` rad and final error `0.00173`
rad in the checked model implementation. Use your saved run's actual values and
SDK version; the next lesson shows where to find them. Both criteria should pass.
No complete robot Control ready or hardware qualification follows from this
scoped model test.

If Control says there are no files, check the exact path, save status and YAML.
If model support is missing, check the adapter and complete ports against the
reference instead of selecting a similarly named unrelated robot family.

Next: [run a comparison that can actually fail](07-experiments.md).

## Complete reference configuration

The download above and the following text are the same starting configuration.
Copy this whole code block when working entirely in the browser.

```yaml
schema: beitlab.control-architecture/1
title: Tutorial rotary arm control bench
subsystems:
- id: arm_motion
  title: Rotate the arm
  presentation:
    visibility: function
    purpose: Track a 30 degree reference in an assumed rotary drive model
resources:
- id: pivot_axis
  subsystem: arm_motion
  kind: rotary
  command_interfaces:
  - velocity
  max_velocity: 1.5
  position_range:
  - -1.0471975511965976
  - 1.0471975511965976
  provenance:
    kind: assumption
    reference: Unbound tutorial rotary axis; not a MuJoCo or hardware actuator binding.
components:
- id: target
  title: Axis position targets
  subsystem: arm_motion
  kind: reference
  adapter: reference_axes
  rate_hz: 100.0
  params:
    coordinate: rotary
    size: 1.0
  ports:
  - id: target
    direction: output
    kind: reference
    units:
    - rad
    frame: joint_space
    max_age_s: 0.1
- id: position_pi
  title: Position control on velocity drives
  subsystem: arm_motion
  kind: controller
  adapter: axis_position_pi
  rate_hz: 100.0
  params:
    coordinate: rotary
    size: 1.0
    kp:
    - 4.0
    ki:
    - 0.2
    limit:
    - 1.0
  ports:
  - id: reference
    direction: input
    kind: reference
    units:
    - rad
    frame: joint_space
    max_age_s: 0.1
  - id: measured
    direction: input
    units:
    - rad
    frame: joint_space
    max_age_s: 0.1
  - id: command
    direction: output
    kind: command
    units:
    - rad/s
    frame: joint_space
    max_age_s: 0.1
- id: pivot_drive
  title: Provided axis velocity loop
  subsystem: arm_motion
  kind: drive
  adapter: axis_velocity_drive
  implementation: manufacturer
  resource: pivot_axis
  interface: velocity
  rate_hz: 100.0
  params:
    coordinate: rotary
  simulation:
    params:
      tau_s: 0.08
    provenance:
      reference: Tutorial assumption; no purchased drive, measured response or hardware
        driver.
  ports:
  - id: reference
    direction: input
    kind: command
    units:
    - rad/s
    frame: joint_space
    max_age_s: 0.1
  - id: position
    direction: output
    units:
    - rad
    frame: joint_space
    max_age_s: 0.1
  - id: velocity
    direction: output
    units:
    - rad/s
    frame: joint_space
    max_age_s: 0.1
  - id: fault
    direction: output
    units:
    - bool
    dtype: bool
    max_age_s: 0.1
connections:
- id: target_pi
  source:
    component: target
    port: target
  target:
    component: position_pi
    port: reference
- id: command_drive
  source:
    component: position_pi
    port: command
  target:
    component: pivot_drive
    port: reference
- id: feedback_pi
  source:
    component: pivot_drive
    port: position
  target:
    component: position_pi
    port: measured
modes:
- id: rotate
  title: Rotate
  components:
  - target
  - position_pi
  - pivot_drive
experiments:
- id: pivot_step
  title: Arm tracks 30 degrees
  scope: arm_motion
  mode: rotate
  duration_s: 6
  stimuli:
  - component: target
    at_s: 0.5
    value:
    - 0.5235987755982988
  criteria:
  - title: RMS position error
    metric: tracking_rms
    component: position_pi
    maximum: 0.15
    unit: rad
  - title: Final position error
    metric: tracking_final_abs
    component: position_pi
    maximum: 0.01
    unit: rad
```
