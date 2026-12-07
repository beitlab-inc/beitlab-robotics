# 11. Prepare the two MG90S servos and real pen

**Goal:** understand the remaining hardware work without mistaking the Studio
bench for a working physical plotter. The course is **not verified on hardware**.
The real board must be selected and supported; do not copy a balance-robot board,
pin map or driver merely because a template contains one.

## What the physical assembly needs

Use two actual MG90S positional servos, a rigid pan/tilt structure with supported
horn and shaft interfaces, a measured guided spring-loaded pen insert, a rigid
upright paper fixture and a suitable separately powered servo rail. Retain the
pen mechanically so spring force cannot eject it. Neither the native CAD holder
nor the MG90S library envelope supplies all those interfaces.

The maker's [MG90S page](https://towerpro.com.tw/product/mg90s-3/) lists external
power and a 4.8 V operating entry. Verify your units and their permitted supply
before connecting them. Do not power two moving servos from a GPIO or assume a
USB/board regulator can supply them. Use a documented, suitably rated external
supply, common signal ground and the supported board driver. Stall-current
allowances in a board design are not a measured MG90S datasheet current.

```text
supported PWM channel for pan  ── pan servo signal
supported PWM channel for tilt ── tilt servo signal
external verified servo supply ── both servo V+
common ground                 ── supply, servos and controller GND
```

The diagram deliberately names signals rather than guessing physical pins. Confirm
connector polarity, logic level, board pin capability and supply isolation using
the actual board documentation. Servo PWM duty must be derived from the calibrated
pulse duration and frame period, not copied from an unrelated motor example.

## Review the prerequisites in Studio
1. Open Requirements. Record two MG90S servos, upright paper, a 20 mm drawing window, passive axial contact travel and manual pen lift. Record actual remaining dimensions and loads as unknowns.

   ![Requirements states the physical task and unresolved measurements.](assets/pan-tilt/hardware-requirements.jpg)

2. Open Electronics and inspect the actual brain and two servo declarations. Select a real supported controller; if it is not configured, keep the missing-input diagnostic visible.

   ![A device declaration and a supported physical pin/driver binding are separate requirements.](assets/pan-tilt/hardware-electronics.jpg)

3. Inspect the MG90S device/library provenance. Confirm what is a maker value, a board allowance or an assumption; do not turn an estimate into an identified measurement.

   ![The purchased servo entry gives scoped source notes, not universal calibration.](assets/pan-tilt/bc-library.jpg)

4. Use the shape lab calibration worksheet to understand neutral/sign/slope and clamped pulse conversion. Replace illustrative values only with measurements from your own qualified setup.

   ![The worksheet is an explanation of calibration, not a command to connected hardware.](assets/pan-tilt/hardware-calibration.jpg)

5. Open Firmware and read its actual missing prerequisites. Generate/build only when the board, driver, source ownership and supported execution profile are valid.

   ![A blocked firmware path must be resolved rather than treated as ready.](assets/pan-tilt/hardware-firmware.jpg)

6. Open Deploy and read the current blockers: role, board check/self-test, robot mode, evaluation for this design, stand/operator confirmation and current faults.

   ![The software-only tutorial does not satisfy physical deployment gates.](assets/pan-tilt/hardware-blockers.jpg)

## Calibrate before attempting ink

Begin without pen/paper contact and with the mechanism supported. Establish a
neutral for each servo, install/align its horn using the qualified procedure,
identify increasing-command direction, and measure a conservative usable angular
range without driving against a stop. Record actual safe pulse limits and the
angle-to-pulse fit. If the fit is nonlinear, a single slope may be insufficient.
Use a documented physical driver and an immediate way to inhibit power/motion.

Then measure the axis intersection, pen centreline and paper pose. Place the
paper at D = 100 mm in the reference frame only if the actual mechanism matches it.
Check centre and corner reach with the compliant holder, its spring preload and
stroke. Use light contact and a small motion window. Capture and measure an actual
ink trace before claiming a drawing error or increasing speed/size.

The three-wire MG90S does not report actual position through that connector. Its
internal sensor is not a Studio telemetry channel. A camera-based image-error
controller would be a separate sensing/calibration/control lesson, not something
the existing angle-model plot already implements.

## Run one continuous stroke

Follow lesson 8's physical implementation recipe only after the specific board and
motion path qualify. Position with the pen raised, stop at the first point,
manually engage the compliant pen, then start the stroke explicitly. Hold the last
point and raise the pen before repositioning. Multiple disconnected letters need
manual pen-up handling or a redesigned system with another independent actuator.
Do not run centre→corner travel with the pen down and call the connecting mark a
shape-generation bug.

Boards connect outbound to Studio's device hub. Studio does not reach into a home
network. Browser flashing/setup is available only for supported board protocols;
this course adds no local tool installation or general command job. A current
Control-model pass is not firmware, SIL or hardware qualification for this device.

## Repeat with Beitlab AI

> Review the actual controller, two MG90S declarations and this pan–tilt pen task.
> Separate known pin/driver capabilities, maker facts, measurements and missing
> inputs. Preserve position-command semantics and manual pen-up handling. Explain
> calibrated bounded PWM conversion and why physical shaft feedback is absent.
> Propose only supported source edits; do not flash, deploy, move hardware or
> bypass a blocked requirement. Do not claim my pen or bracket was tested.

## Submission wording

“Native CAD/Model and two-axis assumed-servo experiments checked in Studio;
2D target conversion and reconstructed model paths examined; physical electronics,
compliant contact and ink drawing not verified on hardware.”
