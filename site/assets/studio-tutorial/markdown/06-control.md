# 6. Command two position servos

**Goal:** make a named function with ordered pan/tilt targets, bounded motion and
reproducible results. Use the native tutorial project and its baseline geometry.

## What an MG90S command means

An MG90S is a positional hobby servo with an internal position loop. Your outer
application requests an angle, converted by a calibrated driver to a PWM pulse.
It does not normally receive actual shaft position over the three-wire connector.
Do not add an external velocity PI loop and pretend this servo exposes a velocity
command or encoder feedback. Internal potentiometer feedback is inside the servo.

The Studio bench below **models** two provided internal position loops. Its position
signals are simulated states, not readings from the physical MG90S. The assumed
frequency 4 Hz and damping 1 are teaching values, not measured servo identification.
The graph is intentionally unbound: resource names are not MuJoCo or PWM bindings.

| Component | Job | Units |
| --- | --- | --- |
| target | Desired [pan,tilt] | [rad,rad] |
| path | Limit reference speed to 20°/s independently on each axis | [rad,rad] |
| pan_drive | Assumed internal pan position response | rad |
| tilt_drive | Assumed internal tilt position response | rad |

The provided-drive model is not the servo's firmware implementation. Studio does
not regenerate a proprietary internal loop. Its feedback to path belongs to the
mathematical experiment only. Each axis resource accepts position, with assumed
maximum velocity 30°/s. The components run at 50 Hz; this model rate does not prove
that a physical board generated correctly timed 50 Hz PWM.

## Do it yourself
1. Open the complete architecture.yaml download as text. Read the four components, two resources, five connections, activation mode and three experiments before copying it.

   ![The complete file includes both channels and all experiment definitions.](assets/pan-tilt/control-source.jpg)

2. In **Files**, choose **New file**, enter `control/architecture.yaml` and create it. If it exists, compare it before replacing it; use only your tutorial project.

   ![The control architecture has an exact supported project path.](assets/pan-tilt/control-new-file.jpg)

3. Wait until the new blank file has finished loading, then paste the whole source. Find the target port: its order is [pan,tilt], and both channels use radians in joint_space.

   ![Channel 0 is pan and channel 1 is tilt.](assets/pan-tilt/control-target.jpg)

4. Read the two position resources and their ranges. They deliberately have no `joint` binding; their provenance says unbound model bench.

   ![Declared resource names do not create a hardware or MuJoCo connection.](assets/pan-tilt/control-resources.jpg)

5. Read each drive’s simulation block: frequency_hz 4.0, damping_ratio 1.0, and assumption provenance. Add a meaningful Change note and Save (commit).

   ![The response model is explicitly an assumption rather than identified MG90S dynamics.](assets/pan-tilt/control-model.jpg)

6. Open **Control → Robot functions → Move the pen**. Open Engineering details and follow target → path → pan_drive/tilt_drive, with model-state feedback to path.

   ![The function is discovered from the declared components and typed connections.](assets/pan-tilt/control-graph.jpg)

7. Open Tests, select **Pan 15 and tilt 10 degrees** and choose Run test. Read process output rather than treating a queued job as completed.

   ![The same named test is used in both manual and AI projects.](assets/pan-tilt/control-run.jpg)

8. After completion, read all four criteria. Both axes must follow the limited command and reach their final target. Keep the scope label: control model only.

   ![A completed model experiment can pass or fail performance criteria independently of process success.](assets/pan-tilt/control-result.jpg)

The first test requests (15°, 10°) after 0.5 s. In radians that is approximately
(0.261799, 0.174533). Its command-rate limit ramps the targets rather than stepping
physical servos instantly. With the reference assumptions, pan/tilt limited-command
RMS errors are about 0.009875/0.007906 rad; both final errors are below 0.01 rad.
Read your own saved values and their units. Numerical output is model evidence.

## Repeat with Beitlab AI

> Create control/architecture.yaml from the supplied two-MG90S course reference.
> Use position interfaces and assumed manufacturer internal position models, not
> an external velocity command for a hobby servo. Preserve [pan,tilt] channel order,
> radian units,50 Hz model rates,20-degree/s path limits, course joint ranges,
> frequency 4 Hz/damping 1 assumptions and all three tests. Keep the bench unbound.
> Propose the file; after my apply, run the declared test through supported APIs
> and explain its actual saved criteria. Do not infer real shaft feedback or PWM.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

## Check your result

You can name both target channels, locate the speed limit and explain which signal
is a reference, model response or future physical command. Neither a function name
nor a passing component test means that the simulated CAD moved or a pen drew.

Next: [compare baseline and slow-tilt experiments](07-experiments.md).
