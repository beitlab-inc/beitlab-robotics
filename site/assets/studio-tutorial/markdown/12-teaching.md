# 12. Teach and assess the two-MG90S pen project

Give each learner the same brief. “Make a two-servo head point a sliding pen at a 20 mm circle and square on upright paper, 100 mm from the axis intersection. Show how you know which direction each joint moves.” The core course ends with a saved model trace. A physical drawing requires the separate setup and measurement in [lesson 11](11-hardware.md).

## Run two comparable projects

In the **manual** project, learners build the parts in Beitlab CAD, assemble the mechanism, create the control source and run the tests. In the **AI-assisted** project they give Beitlab AI the same dimensions and targets, review each proposed edit and run the same checks. Use the manual route whenever AI credits are unavailable. Label a typed or discussed prompt as practice until it has actually been sent, reviewed and applied.

| Session | What learners do | What to collect |
| --- | --- | --- |
| Design and assemble | Build the base, yoke and holder. Connect pan and tilt. Add the two purchased MG90S references. | Sources and home, pan-only and combined-pose images from each project |
| Revise and exchange | Change the sleeve and its bore together. Inspect history. Import and verify the project export in a separate copy. | Old and new dimensions, one saved revision and a two-joint import check |
| Control and experiment | Create the two-channel position function, record a baseline and slow only the tilt response. | Two saved runs per project, settings, units and a one-sentence diagnosis |
| Draw and interpret | Convert paper samples to angles, run circle and square tests, inspect the saved square overlay and record outstanding physical measurements. | Target CSV, square experiment JSON, labelled overlay and calibration worksheet |

## Check the work in each project

1. Open the assembly in **CAD → Built model**. From zero, set pan +10° and watch the yoke and holder turn together. Add tilt +10° and watch the holder rise. Return both to zero. Ask the learner which body stays fixed and which direction the pen points. The same geometry and motion can come from different editable feature sequences in Beitlab CAD.

   ![The course model shows the combined pan and tilt pose used for the mechanical check.](assets/pan-tilt/bc-model-both.jpg)

2. In **Files** and **History**, ask the learner to identify the revision that extends the sleeve from 30 to 34 mm and the through bore from 38 to 42 mm. Ask what would obstruct the sliding insert if only the sleeve grew. Check that the baseline source or version remains available for the drawing exercise.

   ![The saved project history preserves the CAD revision and lets learners locate its source.](assets/pan-tilt/bc-history.jpg)

3. Open **Control → Experiments** and compare the saved step runs. The learner should identify pan at 4 Hz in both runs, tilt changing from 4 to 0.5 Hz, and tilt RMS rising from about 0.007906 to 0.046958 rad. Ask why the 0.01 rad final-error threshold can still pass.

   ![The actual two-run comparison ties a single changed assumption to a failed tracking criterion.](assets/pan-tilt/current-experiment-compare.jpg)

4. In the **2D shape lab**, ask for the corner (10, 10) mm at D = 100 mm. Check +5.7106° pan, +5.6824° tilt and 0.995 mm extra reach. Have the learner convert one angle to radians and explain how the reference speed limit is applied to both channels.

   ![The upper-right square corner provides the same check for both versions of the project.](assets/pan-tilt/current-shape-table.jpg)

5. Ask the learner to load their own saved **Square on upright paper** result. Have them identify the blue plan, the orange model response and the approach period omitted from the overlay. Request the source and run record used. A paper drawing would require a separate observation.

   ![A recorded model stroke is projected onto the chosen page geometry for comparison.](assets/pan-tilt/current-shape-lab-result.jpg)

6. Open the physical stroke worksheet. Ask why a rigid tip cannot maintain contact across a flat page, where the extra reach comes from, and why the operator must lift before repositioning. If no real stroke was recorded, leave the measurement fields blank and report **not verified on hardware**.

   ![The worksheet provides the measurements to take on a physical square when hardware is available.](assets/pan-tilt/current-paper-stroke.jpg)

## Review the AI-assisted submission

1. In the AI project, use the prompt below after the learner has collected the evidence. Keep the original prompt, the file or diff offered, what was accepted or rejected, the saved commit and the resulting test. Compare the assistant’s explanation with the underlying values. When no model was called, assess the manual project and grade the written AI brief as a separate exercise.

   ![The review prompt requests evidence from the saved project and identifies unresolved physical measurements.](assets/pan-tilt/current-ai-teaching.jpg)

> Review my pan–tilt pen report against my actual project. Locate the three designed bodies, the two joint conventions, the baseline and slow-tilt step results, and the recorded square. List the evidence for each conclusion and one remaining physical measurement. Flag discrepancies for me to investigate without changing files.

**Use this acceptance sheet for both routes.**

| Check | Evidence that meets it |
| --- | --- |
| Geometry | Three designed solids with the specified dimensions and through bores. Two purchased references belong to the correct moving or fixed bodies. |
| Articulation | Fixed base → yoke → holder. Pan +Z, ±30°. Tilt −Y, ±20°. Pen points +X at zero in the Beitlab CAD world frame. |
| Files and interchange | A saved revision and a recoverable baseline. Export/import keeps units and the inspected articulation. |
| Controller | `[pan, tilt]` in radians, 20°/s reference limits, 50 Hz component updates, explicit assumptions and four criteria per experiment. |
| Drawing | Matching 25 targets per shape, closed path, correct first point and corner, recorded model response displayed with matching paper distance. |
| Physical evidence | Per-axis calibration, contact-travel allowance and manual pen-lift sequence. Any claimed physical dimensions include the actual measured sheet. |

A concise learner report can read “At D = ___ mm our first square corner required ___ / ___ rad. Slowing tilt changed its RMS from ___ to ___ rad. Our plotted stroke uses ___. We would need ___ before claiming that the pen drew this shape on paper.” Both routes should fill those blanks from independently inspectable evidence.

Return to the [course index and reference downloads](README.md).
