# 6. Build a position controller for the pan–tilt pen

Start with your assembled **Beitlab CAD** pen project. In **CAD → Built model**, the `pan` hinge turns the yoke and holder together around +Z. The `tilt` hinge raises the holder around −Y. In this lesson you will ask for +15° pan and +10° tilt and measure how a model of each servo follows. The same controller will later receive a sequence of positions for a drawing.

An MG90S accepts a position request through its driver. The servo closes a position loop internally. The ordinary three-wire connection carries power, ground and an input signal. Studio gets no shaft-angle measurement through that connector. Here the two feedback signals come from mathematical models running in the experiment.

## Build the function manually

1. Open the complete course YAML in another browser tab. Find `title: Move the pen`. Its subsystem groups a target, a trajectory generator and two drives. Copy the whole file, including the three experiments at the end. [Open the baseline control file.](downloads/architecture.yaml)

   ![The source editor shows the Move the pen subsystem, followed by its rotary resources.](assets/pan-tilt/current-control-source.jpg)

2. Open **Files → New file** in your manual project. Enter `control/architecture.yaml` and choose **Create**. If the file already exists in your tutorial copy, open it and inspect its contents first. Wait for that exact path to appear above the editor, then paste the YAML.

   ![The New file dialog shows control/architecture.yaml in the project containing the pen CAD.](assets/pan-tilt/current-control-new-file.jpg)

3. Find the component `id: target` and its output port. Both channels are in radians in `joint_space`. Channel 0 is pan and channel 1 is tilt. Find `velocity_limits` under `path`. Each value is approximately 0.349066 rad/s, which is 20°/s. At a 50 Hz update rate, each command can move by up to 0.4° per update.

   ![The two-axis target component defines the position reference used by the path generator.](assets/pan-tilt/current-control-target.jpg)

4. Find `pan_axis` and `tilt_axis` under `resources`. Both accept `position`. Convert the ranges to degrees and compare them with the joint ranges in **Built model**. Pan runs from −30° to +30°, tilt from −20° to +20°. The blank joint bindings keep this experiment independent of the project's passive CAD hinges.

   ![The pan and tilt resources list radian limits and the unbound model assumption.](assets/pan-tilt/current-control-resources.jpg)

5. Find the `simulation` block inside each drive. Both use `frequency_hz: 4.0` and `damping_ratio: 1.0`. These are teaching assumptions about response to motion. Enter a change note such as “Add the two-axis pen position bench” and choose **Save (commit)**. Wait for the saved-commit message.

   ![The drive’s simulation block records the assumed response frequency and damping.](assets/pan-tilt/current-control-model.jpg)

6. Open **Control → Robot functions → Move the pen → Engineering details**. Follow `target.target` to `path.target`. The two channels of `path.reference` feed the two drives. Each drive returns its modeled `position` to the matching channel of `path.measured`. You should be able to trace five connections in total.

   ![Move the pen shows how the target, trajectory generator and position drives connect.](assets/pan-tilt/current-control-graph.jpg)

7. Open **Tests**, select **Pan 15 and tilt 10 degrees** and choose **Run test**. For the first 0.5 s both targets are zero. The test then requests `[0.261799, 0.174533]` rad. Expect the requested target to jump, the limited reference to ramp, and the modeled position to follow.

   ![The selected two-axis step test is ready to run on the saved architecture.](assets/pan-tilt/current-control-run.jpg)

8. Wait for **Test result**. For each axis, find both criteria. RMS error over the run compares position with the speed-limited reference, with a maximum of 0.03 rad. Final absolute error compares the last position with the requested target, with a maximum of 0.01 rad. Record all four values and the saved run.

   ![The completed step test reports separate tracking and final-position criteria for pan and tilt.](assets/pan-tilt/current-control-result.jpg)

## Repeat with Beitlab AI

1. Open your assisted pen project. Use **Files → New file** to save the same downloaded YAML as `docs/pen-control-reference.yaml`. This gives the agent the complete source inside your project. Enter the prompt below in project chat. When it proposes changes, open the proposed file, compare the full version with the reference, keep the intended change and select **Apply what I kept**. Open **Move the pen → Tests** and perform the same step test.

   ![The control brief is typed in the Studio project chat. Sending it uses shared credits.](assets/pan-tilt/current-ai-control.jpg)

> Read docs/pen-control-reference.yaml and propose its complete contents as control/architecture.yaml. Preserve the ordered pan and tilt channels, radian units, ranges, velocity limits, assumed 4 Hz drive responses and all three tests. Leave cad/beitlab-cad.json alone. Identify where the two position signals come from so I can review the proposal.

**Compare the two projects.** Each should show the same four components, three tests and five connections. In the saved baseline, pan RMS is about 0.009875 rad and tilt RMS about 0.007906 rad. Both axes reach their final targets within 0.01 rad. These values describe an assumed servo response. The CAD model, the physical servo and the paper have not moved during this experiment.

Continue to [lesson 7 to compare a slower tilt axis](07-experiments.md).
