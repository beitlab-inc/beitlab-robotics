# 7. Run and compare experiments

**Goal:** keep the test fixed, change one controller parameter, and explain why
one run passes while another fails. Begin after the baseline in lesson 6.
An **experiment** is a named test specification; a **run** is one saved execution
of it with its own inputs, result and output.

## First read the baseline

1. In **Control**, open **Experiments**.

   <!-- step-shot:07-experiments--first-read-the-baseline--1 -->

   ![Experiments lists declared tests and stored results.](assets/steps/07-experiments--first-read-the-baseline--1.jpg)

   <!-- /step-shot -->

2. Choose **Arm tracks 30 degrees**. If it has a saved result, its latest plots
   open directly. A never-run test shows its settings and a review/run action.

   <!-- step-shot:07-experiments--first-read-the-baseline--2 -->

   ![Choose Arm tracks 30 degrees to open its latest saved evidence.](assets/steps/07-experiments--first-read-the-baseline--2.jpg)

   <!-- /step-shot -->

3. On **Plots**, inspect the legend and selected **Recorded signal**. The main
   tracking view overlays target and response. A dashed target is a request;
   the measured response is what the mathematical model produced.

   <!-- step-shot:07-experiments--first-read-the-baseline--3 -->

   ![Select target and measured position response in radians.](assets/steps/07-experiments--first-read-the-baseline--3.jpg)

   <!-- /step-shot -->

4. Find the step at 0.5 s and the eventual position near 0.5236 rad.

   <!-- step-shot:07-experiments--first-read-the-baseline--4 -->

   ![The target steps at 0.5 s; the response approaches 0.5236 rad.](assets/steps/07-experiments--first-read-the-baseline--4.jpg)

   <!-- /step-shot -->

5. Open **Specifications**. Confirm this saved result used 6 s, the same target
   and the criteria from lesson 6. Saved specifications belong to the run;
   they are not necessarily the current editor contents.

   <!-- step-shot:07-experiments--first-read-the-baseline--5 -->

   ![Specifications belongs to this saved execution, including its source settings.](assets/steps/07-experiments--first-read-the-baseline--5.jpg)

   <!-- /step-shot -->

6. Open **Logs** to inspect saved process output. **Open Run output** opens the
   detailed process console when available.

   <!-- step-shot:07-experiments--first-read-the-baseline--6 -->

   ![Logs preserves this run’s process output; detailed output is a separate control.](assets/steps/07-experiments--first-read-the-baseline--6.jpg)

   <!-- /step-shot -->

7. Open **More details: metrics, parameters and files** for metric values,
   saved parameters and output artifacts. You can download a saved artifact.

   <!-- step-shot:07-experiments--first-read-the-baseline--7 -->

   ![More details exposes recorded parameters, metrics and output artifacts.](assets/steps/07-experiments--first-read-the-baseline--7.jpg)

   <!-- /step-shot -->

![A completed control-model run with its pass criteria](assets/08-control-result.png)

*Read the numerical evidence and the stated model scope. A green criterion is
about this declared test; it is not a certificate for a physical robot.*

![Experiment plots with target and response for the tutorial arm](assets/09-experiment-plots.png)

*Use the signal selector and legend to identify the plotted quantity and units.
Do not compare a velocity trace with a position threshold.*

## Do it yourself: make the low-gain run

1. Write down the baseline run date, the proportional gain 4.0 and its two
   criterion values. Keep that run; do not overwrite its evidence.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--1 -->

   ![Keep the baseline and record its date and kp4 parameters before editing.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--1.jpg)

   <!-- /step-shot -->

2. In **Files → control/architecture.yaml**, find component `position_pi`.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--2 -->

   ![Find component position_pi in the saved YAML.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--2.jpg)

   <!-- /step-shot -->

3. Change only its `kp` list from `[4.0]` to `[1.0]`. In the supplied YAML,
   this appears as `kp:` followed by an indented `- 4.0`; change that number.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--3 -->

   ![Change the single kp list value from 4.0 to 1.0.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--3.jpg)

   <!-- /step-shot -->

4. Leave `ki`, velocity limits, `tau_s`, target, duration and criteria unchanged.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--4 -->

   ![Keep integral gain, limits, stimulus, duration and criteria unchanged.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--4.jpg)

   <!-- /step-shot -->

5. Save with note `Lower proportional gain to 1; keep the same test`.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--5 -->

   ![Save the one-parameter change with an explanatory note.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--5.jpg)

   <!-- /step-shot -->

6. Return to **Control → Robot functions → Rotate the arm → Tests**. An older result may now say
   **Result needs a rerun**. Select the same test and choose **Rerun test** (or **Run test** if no result is present).

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--6 -->

   ![The older baseline now needs a rerun for the new inputs.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--6.jpg)

   <!-- /step-shot -->

7. After completion, reopen **Experiments → Arm tracks 30 degrees**.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--7 -->

   ![Open the new low-gain result; failed criteria are preserved as evidence.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--7.jpg)

   <!-- /step-shot -->

8. Open **Saved runs**. Expect two executions with distinct dates/results.
   **View result** opens a particular saved run. **Show parameter and metric
   columns** exposes extra comparison details without replacing the result.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--8 -->

   ![Saved runs retains the passing baseline and failed low-gain run separately.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--8.jpg)

   <!-- /step-shot -->

9. Select both runs using their comparison checkboxes and choose the offered
   **Compare** action. Read the recorded parameters as well as the pass/fail.

   <!-- step-shot:07-experiments--do-it-yourself-make-the-low-gain-run--9 -->

   ![Compare measured errors and the changed position_pi.params.kp(0) value.](assets/steps/07-experiments--do-it-yourself-make-the-low-gain-run--9.jpg)

   <!-- /step-shot -->

![Two saved runs selected for comparison in the experiment library](assets/10-experiment-comparison.png)

*The history retains both the original passing inputs and the changed run. A
new editor value must not rewrite what the older run says it used.*

## Predict before you look

A smaller proportional gain asks for less speed for the same position error.
It can approach more slowly and leave more error by the end of this fixed test.
The integral term still accumulates, so the complete response is not just a
slowed copy. Inspect the trace rather than judging from the gain alone.

These are reference results from the tutorial's checked implementation:

| Run | kp | Assumed tau_s | RMS error (rad) | Final error (rad) | Result |
| --- | --- | --- | --- | --- | --- |
| Baseline | 4 | 0.08 | about 0.1062 | about 0.00173 | Pass |
| Lower gain | 1 | 0.08 | about 0.1547 | about 0.05543 | Fail both criteria |

RMS measures the typical error over the evaluated samples; final absolute error
measures the magnitude at the end. Neither is in degrees here. `0.01 rad` is
about `0.573°`. A process can finish successfully while its control criteria fail:
the experiment ran and found an unsatisfactory response.

## With Beitlab AI

First ask for a prediction without edits:

> Read the saved baseline for Arm tracks 30 degrees. Explain its actual RMS
> and final errors, units and model assumptions. Predict what changing only
> position_pi kp from [4.0] to [1.0] may do. Do not change the target, criteria,
> duration, drive response or other parameters. Do not claim a measured result
> before I run the test.

Then ask for the one-field proposal, review/apply it, and run the test using the
same UI. After it finishes send:

> Compare the saved baseline and low-gain runs of pivot_step. Use their saved
> specifications and actual evidence. Explain which criteria passed or failed
> and what the graph supports. Distinguish the assumed drive model from CAD,
> MuJoCo SIL and a hardware test. Do not weaken thresholds to make it pass.

If the agent cannot access one saved artifact, provide its visible values and
say what you supplied. It should not invent the missing trace.

## Optional third experiment: test an assumption

Restore `kp` to `[4.0]`. Change only the `pivot_drive` simulation parameter
`tau_s` from `0.08` to `0.6`, save and rerun. This asks how sensitive the loop is
to a slower assumed drive. Compare it with the baseline, not the low-gain run
which changed another variable. The checked local model fails its RMS criterion
for this case, while its final criterion can still pass. Read your actual output.

Changing CAD length alone does not change this mathematical `tau_s`. To study
real arm loads you need an appropriate physical plant, actuator binding and
validated dynamics. This lesson makes that missing evidence visible.

## Phone use and missing results

On a phone, use **Change experiment** to choose a test. **What this experiment
tests** expands its purpose. Close other drawers if plots are cramped. Saved
runs and detailed metrics are available without forcing every column on screen.

![The experiment workflow on a phone-width viewport](assets/11-experiment-phone.png)

If there are no plots, first check for a completed run, then the selected signal
and saved output. A missing observation is not zero. A stale result remains
historical evidence; rerun current inputs before treating it as a current check.

## Check your result

You can open two historical runs, name the parameter difference, show the same
criteria in each, and explain the baseline pass and low-gain failure. Both manual
and AI projects reproduce that comparison. Record actual values and input
revisions in your tutorial notes. Restore the baseline only by a new saved edit
and rerun; an old passing run does not automatically qualify new inputs.

Next: [understand the other kinds of simulation evidence](08-analysis-simulation.md).
