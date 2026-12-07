# 7. Find out why a slower tilt axis misses its target

A pen can finish at the correct point and still make the wrong mark on the way there. You will test that idea on the controller from [lesson 6](06-control.md). Keep the desired motion, speed limit and pan drive fixed. Change only the assumed response of the tilt drive.

## Read the baseline

1. Open **Control → Experiments** in your manual project. Choose **Pan 15 and tilt 10 degrees**, then open its latest result. Check that the run belongs to your four-second step experiment. Write down the run identifier or time so you can pick this same baseline again.

   ![Experiments opens the saved two-axis step result for the pen project.](assets/pan-tilt/current-experiments-list.jpg)

2. In the plot, use **Recorded signal** to inspect `path.reference` and then `pan_drive.position` and `tilt_drive.position`. Time runs horizontally in seconds. Find the change at 0.5 s, the rising reference, and the flat region after the move. Compare each drive with its own channel.

   ![The saved plot and signal selector let you inspect the command and modeled response over time.](assets/pan-tilt/current-experiments-plot.jpg)

3. Open **Specifications**. Read the limits beside their units. The 0.03 rad RMS limit applies across the run. The 0.01 rad final-error limit applies at the end. A larger error during a turn can affect the first measure even if the pen eventually points in the right direction.

   ![The specifications identify the tested function, reference signal and acceptance limits.](assets/pan-tilt/current-experiments-spec.jpg)

4. Open **Logs**, then **More details → Saved parameters**. Find `pan_drive` and `tilt_drive`. Both response frequencies should read 4 Hz. These settings belong to this execution and stay available when you edit the current file.

   ![Saved parameters show which drive settings produced the baseline result.](assets/pan-tilt/current-experiments-parameters.jpg)

## Change one assumption

1. In **Files**, open `control/architecture.yaml`. Inside the `tilt_drive` component, change its `simulation.params.frequency_hz` from `4.0` to `0.5`. Keep the pan drive at 4 Hz, both damping ratios at 1, and all other entries intact. Save it with the change note “Slow the tilt response for comparison”. [Compare with the complete one-change file.](downloads/architecture-slow.yaml)

   ![The slower architecture changes the tilt drive in the existing controller source.](assets/pan-tilt/current-slow-edit.jpg)

2. Return to **Control → Robot functions → Move the pen → Tests**. Select **Pan 15 and tilt 10 degrees** and run it again. Reusing the same test is what lets you attribute a change in performance to the tilt response.

   ![Rerun the same four-second step test against the revised source.](assets/pan-tilt/current-slow-run.jpg)

3. Read **Test result**. Check which criterion failed, its measured value and its limit. Tilt RMS should be about 0.046958 rad, while its final error is about 0.000120 rad. Pan should still pass. Explain which part of the motion the final sample misses.

   ![The slow tilt drive exceeds its RMS limit while the final-error criterion still passes.](assets/pan-tilt/current-slow-result.jpg)

4. In **Experiments**, open the step test, expand **Saved runs**, check the baseline and slow runs and choose **Compare selected runs**. Match the frequency change to the two RMS values. Save the comparison for your report. In **Files**, restore the tilt entry to `4.0` and commit before lesson 8. The saved runs remain available.

   ![The comparison pairs the change in saved tilt frequency with its measured consequences.](assets/pan-tilt/current-experiment-compare.jpg)

## Repeat with Beitlab AI

1. In the AI project, run and save its baseline first. Ask for the single change below. In the review, keep only the tilt frequency change, apply it, and rerun the step test yourself. Ask the assistant to interpret the two saved runs once both exist. Finally restore the baseline, checking the reverse change before applying.

   ![The experiment brief asks for one parameter change in the project’s existing controller.](assets/pan-tilt/current-ai-experiments.jpg)

> Propose changing only tilt_drive.simulation.params.frequency_hz from 4.0 to 0.5 in control/architecture.yaml. Predict how this could affect RMS and final error. After I run the same step test, compare my two saved runs using their actual values. Identify what the experiment measured and help me restore 4.0.

**Compare the two projects.** Record these four quantities for each run. Use radians throughout.

| Drive response, pan / tilt | Pan RMS | Tilt RMS | Tilt final error | Expected outcome |
| --- | ---: | ---: | ---: | --- |
| 4 Hz / 4 Hz | 0.009875 | 0.007906 | less than 0.000001 | All four criteria pass |
| 4 Hz / 0.5 Hz | 0.009875 | 0.046958 | 0.000120 | Tilt RMS exceeds 0.03 |

If both RMS values change, inspect the saved settings and verify that both records use the same test. If all four values match, check whether you selected the same run twice or forgot to commit the edit. A slower model response changes the assumed mechanics. It leaves the 50 Hz component rate and the physical driver's calibration unchanged.

Continue to [lesson 8 to drive the same controller around a circle and a square](08-analysis-simulation.md).
