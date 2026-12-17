# 8. Make the pen follow a circle and a square

Take a sheet of upright paper and mark a point 10 mm to the right of its centre. Your controller accepts two angles. What pair makes the pen point at that mark? You will calculate it, use the same calculation around a whole shape, run the controller in Studio, and inspect where its simulated response points. [Open the 2D shape lab in a second tab.](shape-lab.html)

## Locate the page relative to the pen

In the home pose of the Beitlab CAD model, the pen sleeve points along +X. Its tilt axis crosses the vertical pan axis at **O = (0, 0, 61) mm**. Measure the paper distance **D from O** along +X. At D = 100 mm, the paper centre is at world (100, 0, 61) mm. On the sheet, U runs toward world +Y and V runs upward toward +Z. Mark the positive directions as seen from the mechanism to avoid mirroring the drawing when viewing the back of the sheet.

![Side view of the guided sliding pen, the intersecting axes and the upright paper plane.](assets/pan-tilt/pen-plane.svg)

Looking down on the head gives the pan angle. Once the head has turned, the horizontal distance to the mark is the diagonal from O to (D,U), so use that distance for tilt.

```text
pan  = atan2(U, D)
tilt = atan2(V, sqrt(D² + U²))

U = D × tan(pan)
V = D × tan(tilt) / cos(pan)
```

Use the same unit for D, U and V. The first pair of equations sends a paper point to two angles in radians. The second pair projects two angles back onto the page. The ideal geometry assumes intersecting axes, a centred pen and a perpendicular sheet. Measure any offsets on a physical build.

## Plan the two strokes

1. In the **2D shape lab**, select **Circle**. Set **Paper distance D** to **100 mm**, **Radius / square half-size** to **10 mm**, **Reference speed limit** to **20 degrees/s** and **Seconds between samples** to **0.4**. Press **Play ideal path** to follow the target around the blue line, then **Reset preview** to inspect the start.

   ![The browser lab shows the circular paper target, its starting point and the selected dimensions.](assets/pan-tilt/current-shape-lab-circle.jpg)

2. Read **Current target** at the starting point, (10, 0) mm. The angle pair should be about **[0.099669, 0] rad**, or **[5.7106°, 0°]**. Check the range message. All targets fit within ±30° pan and ±20° tilt. The tip must extend about 0.499 mm beyond its centre reach along the circle.

   ![The first point gives its paper coordinates, two joint angles and extra axial reach.](assets/pan-tilt/current-shape-lab-angles.jpg)

3. Switch to **Square**. With a half-size of 10 mm, each side is 20 mm long. The first point is (10, −10) mm. Six intervals carry the pen straight up the first side to (10, 10). The other three sides use the same spacing. The last point equals the first.

   ![The square is sampled along each straight side before calculating the pan and tilt angles.](assets/pan-tilt/current-shape-lab-square.jpg)

4. Find **point 6** in the table. For (10, 10) mm you should read **5.7106° pan**, **5.6824° tilt** and **0.995 mm** extra reach. Download the target CSV. It gives joint angles in radians. Download the control YAML to see the same commands scheduled in the selected shape test. The separate course CSV includes both shapes and additional degree columns. [Download the combined reference table.](downloads/shape-targets.csv)

   ![Point 6 is the first upper corner, showing the two different angles required for equal U and V.](assets/pan-tilt/current-shape-table.jpg)

Both shapes contain 25 targets including the repeated closing point. The circle is a 24-sided approximation. The square samples in paper coordinates before angle conversion, since interpolating only four pairs of joint angles can curve its sides. In the supplied file, target 0 is set at 0 s, point 1 arrives at 2.4 s, and point 24 arrives at 11.6 s. The test ends at 14 s to allow settling. The lab’s green dot plays the ideal stroke without the approach and final hold.

## Run the controller and inspect its path

1. In your manual project, restore the baseline `control/architecture.yaml` from lesson 7. Open **Control → Robot functions → Move the pen → Tests**. Choose **Circle on upright paper** and **Run test**. If you used custom lab dimensions, save the corresponding exported YAML first and record your D, size, interval and speed limit. [Get the default controller.](downloads/architecture.yaml)

   ![The circle test in Studio uses the project’s committed sequence of two-angle targets.](assets/pan-tilt/current-circle-run.jpg)

2. Read **Test result**. In the default run, pan and tilt RMS errors are about 0.005099 and 0.004089 rad. Both final errors are below 0.01 rad. The criteria measure errors in joint angles. A tolerance in millimetres on the sheet would need a separate paper-space measurement.

   ![The circle result reports modeled tracking for the pan and tilt drives.](assets/pan-tilt/current-circle-result.jpg)

3. Choose **Square on upright paper** and run it under the same assumptions. The default results are about 0.005735 rad pan RMS and 0.005713 rad tilt RMS. Record whether all four criteria pass in your execution.

   ![The square test preserves the controller and changes the requested sequence of paper points.](assets/pan-tilt/current-square-run.jpg)

4. In **Control → Experiments**, open the latest square result. Expand **More details** and choose **Download experiment record**. Keep this JSON together with its test name and source revision. For an independent example, the course provides the recorded model results for both shapes. [Circle result](downloads/circle-model-run.json) · [Square result](downloads/square-model-run.json)

   ![Download experiment record saves the numerical trace and the context for the selected execution.](assets/pan-tilt/current-shape-artifacts.jpg)

5. Back in the lab, keep **Square**, D = 100 mm and the 10 mm half-size. Under **Overlay a saved model run**, select your square JSON. Verify the loaded-sample message, then inspect the blue target and orange model response in the plot. The lab projects recorded `pan_drive.position` and `tilt_drive.position` from 2 s onward. The first approach is excluded.

   ![The orange path was reconstructed from the saved square run and can be compared with the blue plan.](assets/pan-tilt/current-shape-lab-result.jpg)

6. Repeat the square test with the single 0.5 Hz tilt edit from lesson 7. In the reference run, tilt RMS rises to about **0.031313 rad**, over the 0.03 rad limit, and the last position still settles. Download and load this record with the same lab settings. Restore the 4 Hz tilt entry and commit the restoration. [Check the one-change controller.](downloads/architecture-slow.yaml)

   ![With the slower tilt response, the square's tilt tracking criterion fails.](assets/pan-tilt/current-square-slow-result.jpg)

## Inspect the robot behind those commands

1. After checking **CAD → Built model**, open **Analysis → Build analysis**. Read the individual checks. The fixed-base reference with two purchased servo envelopes produced seven **N/A** checks. For example, it has no declared actuator torque limit for the recovery check. A displayed **PASS** for the analysis job cannot supply a missing torque measurement.

   ![The actual fixed-base pen analysis identifies the inapplicable checks and why they were skipped.](assets/pan-tilt/current-analysis.jpg)

2. Open **Simulate → Preview in browser**, wait for the controls to activate and choose **Step**. Read the time and controller indicator, then choose **End simulation**. This MuJoCo preview steps the two passive hinges in the CAD-derived model. The shape experiment drives the assumed position models in **Control**. The physical page, sliding nib, spring force and ink are outside both models.

   ![After one browser physics step the pen simulation is paused, with no controller connected.](assets/pan-tilt/current-sim-preview.jpg)

## Repeat with Beitlab AI

1. In your AI project, give the assistant the same dimensions and convention below. Compare its predicted first point and square corner with the lab before accepting any control-source edit. Run the same two named tests in Studio and load your own square JSON. If you changed the paper distance, use that same distance in the lab when projecting the result.

   ![The drawing brief is typed into the pen project and specifies the expected two-axis convention.](assets/pan-tilt/current-ai-shapes.jpg)

> Use my existing MG90S pen controller. Derive the angle pair for paper points (10, 0) and (10, 10) mm at D = 100 mm, with U along +Y and V along +Z. Check the existing 24-interval circle and square, their limits and their closing point. I will run them and review the saved traces. Explain what the plotted angles can establish about a physical pen.

**Compare the two projects.** Match the first and last coordinates, angle signs, number of samples and four criteria for each shape. Keep the model overlay labelled with its source. If the square is mirrored, check U and the pan sign. If the overlay has the wrong scale, compare the projection distance with the one used to generate the targets. If the orange line is missing, use the full experiment JSON with both recorded position signals.

For actual ink, the tip needs to stay against a flat sheet while its distance from O varies. At a default square corner the required length is `sqrt(100² + 10² + 10²) = 100.995 mm`. With a free tip reach of 102 mm there would be about 1.005 mm of compression there and 2 mm at the centre. The sleeve is a guide envelope. [Lesson 11 covers the spring, calibration and first physical stroke](11-hardware.md). To continue practicing CAD first, open [lesson 9](09-cad-recipes.md).
