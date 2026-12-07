# 8. Draw a circle and a square on upright paper

**Goal:** understand the complete movement chain and reproduce it in the supported
Studio control experiment. Then use the same mapping when a physical driver and
the mechanical pen fixture have been qualified. The actual ink drawing remains
**not verified on hardware**.

## Set up the geometry before writing a controller

Put the paper upright in a rigid holder,100 mm in front of the pan/tilt axis
intersection O. At joint zero, the sliding pen centreline points along +X to the
paper centre. Let U run along +Y and V along +Z on the page. Thus a point (U,V)
is world (100,U,61+V) mm in the reference CAD.

The picture is an ideal intersecting-axis model. Real horn offsets, a pen that
is not coaxial with the holder, paper tilt and backlash need calibration. If the
axes do not intersect on the pen centreline, use measured forward kinematics;
do not treat a single centre-angle adjustment as a complete offset correction.

![Side-view geometry of the sliding pen against upright paper](assets/pan-tilt/pen-plane.svg)

For pan p and upward-positive tilt t, the pen's unit direction is:

```text
d = (cos(p) cos(t), sin(p) cos(t), sin(t))
```

Intersecting that ray with paper X=D gives the forward map. The inverse map tells
us which two angles to command for a point on the paper:

```text
pan_rad  = atan2(U, D)
tilt_rad = atan2(V, sqrt(D*D + U*U))

U = D * tan(pan_rad)
V = D * tan(tilt_rad) / cos(pan_rad)
```

Keep D,U,V in the same length unit and the trigonometric inputs in radians. This
explains why directly assigning U to pan and V to tilt deforms larger drawings.
For (U,V)=(10, 10) and D 100, pan is about 5.7106° and tilt about 5.6824°, not 10° each.

## Keep a real pen in contact

Required tip reach is `L=sqrt(D*D+U*U+V*V)`. A 10 mm radius circle needs L = 100.499 mm;
a square corner (10, 10) needs L = 100.995 mm. A fixed 100 mm pen cannot reach both.

An illustrative setup uses at least 3 mm of guided axial travel and a free tip
reach of 102 mm. Centre compression is 2 mm; square-corner compression is about
1.005 mm. Those numbers show geometric feasibility, **not a specified spring
force**. Choose and measure a light spring, guide friction, retention, actual
travel and nib behavior. It must neither lose contact nor reach its end stop.
Never add axial preload by stalling a servo against the page.

Two servos leave no independent pen-up axis. Raise/release the pen manually for
approach/repositioning; lower it only when the first drawing point is stationary.
For physical operation, wait for a separate operator start before tracing. The
model's initial settling interval is not a safe replacement for that handshake.

## Do it yourself: plan and test the paths
1. Open the **2D shape lab** link below. Keep paper distance 100 mm and half-size/radius 10 mm; choose Circle. Read the scope label and channel order.

   ![The browser lab previews ideal geometry and assumed response; it is not a physical drawing.](assets/pan-tilt/shape-lab-circle.jpg)

2. Inspect the first point and its angle pair. Check that all target angles lie within pan ±30° and tilt ±20° and note the required axial travel.

   ![The lab shows inverse kinematics, joint ranges and extra pen reach in one place.](assets/pan-tilt/shape-lab-angles.jpg)

3. Choose Square and inspect the corners. The exported path samples each straight side, rather than just jumping between four joint-angle corners.

   ![Square sides use Cartesian samples before conversion to joint targets.](assets/pan-tilt/shape-lab-square.jpg)

4. Download shape-targets.csv and the complete architecture.yaml. Compare columnsU/V in mm, pan/tilt in radians and degrees, plus extra_reach_mm.

   ![The shared target table makes both manual and AI outputs numerically comparable.](assets/pan-tilt/shape-table.jpg)

5. In your tutorial project, restore the baseline control architecture. In Move the pen → Tests select **Circle on upright paper** and run it.

   ![The declared circle is a real bounded Studio model experiment.](assets/pan-tilt/circle-run.jpg)

6. Read the recorded two-axis position response and all criteria. The course circle is a closed 24-segment polygonal approximation, not an analytically continuous circle.

   ![Angle tracking criteria use the actual saved model samples.](assets/pan-tilt/circle-result.jpg)

7. Run **Square on upright paper** with the same baseline. It uses six Cartesian intervals per edge,24 in total, closing at its first corner.

   ![The same mapping commands both channels for every point on the square.](assets/pan-tilt/square-run.jpg)

8. Open its saved result, then More details → **Download experiment record**. Download the structured experiment result. Keep the source revision and parameters with it.

   ![Saved structured output can be inspected separately from an assistant explanation.](assets/pan-tilt/shape-artifacts.jpg)

9. In the shape lab, load that saved experiment JSON. Inspect the reconstructed model-response(U,V) path alongside the requested shape and read the label distinguishing it from measured ink.

   ![The reconstructed line comes from loaded model traces; it is not invented physical feedback.](assets/pan-tilt/shape-lab-result.jpg)

10. Compare the slow-tilt square using the single frequency 0.5 change from lesson 7. Read its failed tilt RMS, then restore the baseline.

    ![A slow axis can round or lag a path even when the last point eventually settles.](assets/pan-tilt/square-slow.jpg)

[Open the interactive 2D shape lab](shape-lab.html). It runs in your browser and
uses no AI request, checkout or hardware connection. A generated path is a plan.
A loaded Studio run is model execution evidence. Neither claims ink on paper.

The reference shape tests start with the first target at time 0 and hold it before
the subsequent 24 point changes. Each change is 0.4 s apart; the total test is 14 s,
with a settling interval at the end. The architecture permits at most 32 stimuli
per test, so do not paste hundreds of points and expect them to execute. Use the
lab's bounded sample count or a separately supported trajectory implementation.

**Why sample the sides?** Equal interpolation of two joint angles generally draws
a curved line on the paper. Sampling the desired Cartesian edge first reduces
that geometric approximation. Independent axis speed limiting and real servo lag
can still alter the stroke; check the reconstructed response and measured drawing.
The lab omits the initial approach from its orange stroke overlay; that display choice does not establish actual pen contact. The current criteria are angle criteria. Passing them is not a paper-space error
bound or a force/contact test.

## Apply the movement to two physical servo channels

A hardware driver needs the same ordered angle targets and an independently
calibrated conversion for each servo:

```text
pulse_us[i] = neutral_us[i] + direction[i] * us_per_degree[i] * angle_deg[i]
```

Determine neutral, direction, usable slope, safe pulse limits and mechanical range
from your own assembled units. Do not copy a universal 1000–2000 or 500–2500 μs range
as if TowerPro had qualified it for every MG90S. The maker page does not provide
those endpoint values. A protocol reference and your calibration must agree.

The physical sequence is an **implementation recipe**, not an existing generic
Studio button that commands an arbitrary board:

```text
keep pen raised; inhibit outputs until the qualified operator enables them
move to the first point with angle and speed clamps
wait for the mechanism to settle; operator lowers the compliant pen
wait for an explicit operator start
for each scheduled Cartesian sample:
    compute [pan, tilt] in radians
    reject unreachable points; apply both-axis speed/range limits
    convert each angle to its calibrated, bounded servo pulse
    update both channels through the board's supported PWM driver
hold the final point; operator raises the pen before repositioning
```

Use a monotonic schedule rather than accumulating variable processing delays.
This simple pair of servos does not report true position; an angle command is
not proof of arrival. A camera or added sensor would be a separate measured
feedback system, with its own calibration and controller.

## Where Model, Analysis and Simulate fit

Model sliders check the two-axis geometry. Analysis can report generic N/A checks
rather than balance-robot LQR feasibility. A live MuJoCo session requires a current
model and supported actuators; the native course model has passive joints. Its
component-model architecture is not automatically attached to those joints, and
no spring/pen/paper contact model or ink renderer has been supplied. Keep those
limits visible rather than claiming the path test simulated contact drawing.

## Repeat with Beitlab AI

> Use the exact pan-tilt pen coordinate conventions: paper X=D 100 relative to the
> intersecting axes, U=+Y, V=+Z, positive tilt about−Y. Explain and verify the inverse
> and forward maps. Generate the same radius 10 circle and ±10 square,24 intervals,
> in [pan,tilt] radians, within the course ranges and bounded stimulus count. Preserve
> the passive axial holder and manual pen-up requirement. Propose only supported
> control-source edits. Read saved model traces; do not fabricate ink, servo feedback,
> PWM calibration, a board driver or a qualified pen-contact simulation.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

Next: [practise CAD tools](09-cad-recipes.md) or [prepare the physical setup](11-hardware.md).
