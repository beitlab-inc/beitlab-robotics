# 7. Read and compare the actual experiments

**Goal:** change one assumed response parameter and explain the saved result.
A process can complete normally while its performance criteria fail.

## Do it yourself: read the baseline
1. Open **Control → Experiments** and choose the latest result for **Pan 15 and tilt 10 degrees**.

   ![Experiments opens the saved execution rather than an unsaved current configuration.](assets/pan-tilt/experiments-list.jpg)

2. Select the recorded pan and tilt position signals and compare them with the limited command. Check rad versus degrees and the time axis.

   ![The saved response plot uses actual experiment samples.](assets/pan-tilt/experiments-plot.jpg)

3. Open Specifications and read the scope, RMS 0.03 rad and final-error 0.01 rad criteria. These are axis-error tests, not ink-path criteria in millimetres.

   ![A declared numerical criterion says precisely what was evaluated.](assets/pan-tilt/experiments-spec.jpg)

4. Open Logs and then More details → Saved parameters. Check the process output and both saved frequency values of 4.0.

   ![A historical run retains its input settings even after the project changes.](assets/pan-tilt/experiments-parameters.jpg)

## Do it yourself: slow only tilt
1. In Files, locate the simulation block for `tilt_drive`. Change only frequency_hz 4.0 to 0.5. Keep pan, damping, target, duration, rate and criteria unchanged.

   ![One assumed tilt response parameter changes; this is not an MG90S PWM frequency.](assets/pan-tilt/slow-edit.jpg)

2. Save with an explanatory note, return to Move the pen → Tests and rerun the same step test.

   ![A new saved run uses the new source revision.](assets/pan-tilt/slow-run.jpg)

3. Read the completed result. The slow tilt has approximately 0.046958 rad limited-command RMS, above the 0.03 threshold, although it nearly reaches the final position.

   ![The process completed but the tilt tracking criterion failed.](assets/pan-tilt/slow-result.jpg)

4. Open **Saved runs**, select this run and the earlier baseline, and **Compare selected runs**. Verify the changed tilt frequency alongside the measured values.

   ![Saved comparison preserves both results and identifies the actual changed parameter.](assets/pan-tilt/experiment-compare.jpg)

| Case | Pan RMS, rad | Tilt RMS, rad | Final tilt, rad | Outcome |
| --- | --- | --- | --- | --- |
| Assumed 4 Hz / 4 Hz | 0.009875 | 0.007906 | less than 0.000001 | All four criteria pass |
| Assumed 4 Hz / 0.5 Hz | 0.009875 | 0.046958 | about 0.000120 | Tilt RMS fails |

These are reference mathematical results; your saved execution is the evidence
for your project. Reaching the end eventually does not establish good tracking
along the path. Conversely, an angle criterion can pass while paper contact,
backlash or pen friction still spoils a physical drawing.

Restore the baseline architecture.yaml and save it before lesson 8. Keep both runs;
restoring source should not erase the comparison. A run's date, source and settings
matter more than matching a screenshot's timestamp.

## Repeat with Beitlab AI

> Explain the latest baseline and slow-tilt step results using their saved
> parameters and criterion values. Change only tilt_drive.simulation.params.frequency_hz
> from 4 to 0.5 for the comparison; preserve all other inputs. Explain why this response
> frequency is not PWM repetition frequency, and why small final error can coexist
> with failed RMS tracking. After my review, help restore the baseline. Do not
> claim an observed ink trace or a physical servo measurement.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

Next: [convert 2D shapes into coordinated motion](08-analysis-simulation.md).
