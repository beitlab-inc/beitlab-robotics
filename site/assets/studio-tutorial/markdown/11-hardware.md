# 11. Prepare the real pen and measure a drawing

The beitlab CAD project gives you a base, a rotating yoke, a holder with a through bore and two MG90S reference bodies. The controller supplies two angles. To make ink on paper you still need working horn couplings, support for both pivots, a retained sliding pen insert, an upright paper holder and a board with two qualified position-servo outputs. The course mechanism and physical drawing are **not verified on hardware**. You can complete all of the preparation in Studio with the board disconnected.

## Document the physical setup in Studio

1. Open **Requirements**. Under **The job → Task**, enter “Draw one 20 mm circle or square on upright paper with two MG90S servos, a guided sliding pen and manual pen lift”. Choose **Save**. Leave unmeasured values such as payload or runtime unknown. Add your actual servo labels and fixture dimensions to the project notes when you have them.

   ![The saved task describes the two-servo pen and identifies measurements still needed.](assets/pan-tilt/current-hardware-requirements.jpg)

2. Open **Electronics → Build electronics**. Read the first actionable check and its source path. In a fresh beitlab CAD project with only the course files, the build reports that `electronics/brain.yaml` lacks a required controller node. A real board profile and two supported channels must be selected for the physical build. The two MG90S bodies in CAD describe their position and size.

   ![The course electronics build identifies the missing controller declaration and links to its source.](assets/pan-tilt/current-hardware-electronics.jpg)

3. Check the library’s MG90S entry against the labels and data for your own units. TowerPro lists a 4.8 V operating entry and an external adapter. Verify the supply, connector polarity, logic level, available current for two moving servos and signal timing against the actual controller and servo documentation. Write down the source for each value. [TowerPro MG90S specifications](https://towerpro.com.tw/product/mg90s-3/)

   ![The MG90S library entry provides a reference envelope and component information for comparison.](assets/pan-tilt/bc-library.jpg)

4. Open **Firmware** and read **Firmware from a controller**. The course pen has no controller that passed software-in-the-loop (SIL) evaluation for this design. The completed component experiments do not produce physical PWM or the board’s firmware. Record the actual qualification that your selected platform requires.

   ![The pen project’s Firmware tab explains the missing SIL-qualified controller.](assets/pan-tilt/current-hardware-firmware.jpg)

5. Open **Deploy** to examine the requirements for a real run. Check the role, claimed and online board, inspection or generated self-test, robot mode, evaluation for the selected design, allowed build profile, actuator limits and stand confirmation. A student can inspect these gates. The qualified teacher or operator controls hardware deployment. Keep your report at **not verified on hardware** while those inputs are missing.

   ![The deployment panel shows the project’s unmet hardware and operator checks.](assets/pan-tilt/current-hardware-blockers.jpg)

For a supported driver, pan and tilt each have a separate signal connection. A suitable external servo supply powers both units, with a common signal ground between the supply, servos and controller. Use the board's documented wiring and verify the return path and supply rating. GPIO pins provide signals. Driver capability, physical pin assignments, pulse endpoints and stall-current requirements depend on the hardware you chose.

## Calibrate the command and the paper

The following worksheet is for the qualified operator with the real fixture. The images show what to record. All observed fields remain blank until someone makes the measurements.

1. Open the **2D shape lab → Prepare a physical calibration sheet**. For **each** MG90S, record a measured neutral pulse, increasing-angle direction, pulse change per degree, usable pulse endpoints and safe joint range. With the pen clear and the mechanism supported, use the driver’s qualified procedure to align the horn at zero and measure small motions in both directions. In the CAD convention, increasing pan goes toward +U and increasing tilt toward +V. Set the pulse sign separately for each servo. [Open the worksheet.](shape-lab.html)

   ![The worksheet gives the independent per-servo angle-to-pulse fit and labels its numerical example.](assets/pan-tilt/current-hardware-calibration.jpg)

2. At **Check the paper and passive slide**, align the sheet perpendicular to the zero-position holder. Mark the centre and the positive U and V directions. Measure D from the axis intersection, not from the bracket face. Check centre and all four corners for continuous, light contact with travel left before the insert bottoms out. Record free reach and usable travel. A measured offset between the real axes or a tilted page requires a measured geometry correction before enlarging the stroke.

   ![The physical worksheet compares centre and corner reach with space for actual fixture measurements.](assets/pan-tilt/current-paper-fixture.jpg)

3. At **Record the first continuous stroke**, use the first square point (10, −10) mm from lesson 8. After the setup qualifies, position with the pen lifted, wait for settling, then lower the pen manually and wait for the operator’s explicit start. Trace the scheduled targets, hold the final point, then lift the pen before repositioning. Measure the width, height, corner offsets and closure gap on the actual sheet. Photograph it with a ruler and labelled page axes.

   ![The stroke worksheet distinguishes the ideal 20 mm square from measurements taken on paper.](assets/pan-tilt/current-paper-stroke.jpg)

**Converting a command.** For each scheduled point, compute the ordered `[pan, tilt]` angles with lesson 8's inverse map. Reject a path that exceeds the proven angle or rate range. Convert radians to degrees once, apply the per-servo fit below, and enforce the driver’s measured safe pulse bounds. If a limit would clip the shape, resize or reposition the drawing before attempting the stroke. Use a calibrated lookup table if the measured angle-to-pulse response is nonlinear.

```text
angle_deg = angle_rad × 180 / π
pulse_us = neutral_us + direction × us_per_degree × angle_deg
```

For example, a worksheet with a 1,500 μs neutral, a slope of 10 μs/degree and negative direction gives 1,400 μs for a +10° command. That is arithmetic practice only. Put your own verified endpoints and timing in the physical driver. Have it update **both** channels against the same monotonic schedule. If the two channels receive their commands at different points in the trajectory, corners can skew. The model’s initial two-second hold cannot tell the operator that the pen is safely in position.

**Diagnosing a measured mark.** A mirrored curve calls for checking page orientation and the affected direction sign. A distorted rectangle calls for rechecking D, page tilt, axis alignment and whether one channel clipped. A break at the corners calls for checking available slide travel and contact force there. Inspect one cause at a time and keep the original drawing for comparison. Two independent rotational axes leave the pen lift to the operator.

## Review the same setup with Beitlab AI

1. In the AI project, provide the actual controller/driver documentation and the calibration measurements you have collected. Mark any unmeasured entry “unknown”. Ask the assistant to review the sign and unit conversion below. Check its arithmetic against the worksheet and reject invented pin assignments, limits or observations. Record the same hardware blockers as in the manual project.

   ![The preparation brief requests a review of known and missing inputs without initiating motion.](assets/pan-tilt/current-ai-hardware.jpg)

> Review my MG90S pan–tilt pen setup using the measurements and board documentation I provide. Identify the missing board, driver, calibration or contact evidence. Check how the angle in radians becomes a pulse for each of my two channels and how I will measure the first square. Keep unmeasured values unknown. Do not deploy or move hardware.

**Compare the two projects.** Each should identify the same joint convention, two calibrated channels, missing or measured contact data and the exact evidence required to report a drawing. An actual paper measurement needs a date, a labelled sheet, the commands used and the physical fixture. A model trace alone supports the statement **not verified on hardware**.

Continue to [lesson 12 to compare and assess both projects](12-teaching.md).
