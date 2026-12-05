# 11. Electronics, firmware and deployment

The tutorial arm stops at geometry and a mathematical control experiment. This
chapter explains the next decisions for a real robot; it is not an instruction
to power a motor from the model you just made. **Not verified on hardware.**

## Declare the actual hardware

In **Requirements**, describe the task, load, travel and environment. In
**Electronics**, use the actual brain, actuator, sensors, pin/voltage compatibility
and power budget. Unknown part numbers, ratings and dimensions stay unknown until
measured or supported by a cited source. A visible purchased servo in CAD is not
a wired, tested actuator.

For this arm, real design work would include a supported shaft/bearing arrangement,
fasteners and retention, measured running clearance, drive torque/speed and thermal
limits, end stops, feedback, wiring and a power supply. The 8 mm bores in the course
are nominal geometry. The course's `tau_s` is an assumption, not identification
of an actual drive.

A custom device needs its supported descriptor and generated self-test path.
A generic ESP32 and a particular robotics carrier are not interchangeable because
they share a processor family. Keep all declared compute nodes, interfaces,
signal units and ownership consistent.

## Generate and build firmware only with supported inputs

**Do it yourself:** open Firmware for an appropriate hardware project, read missing
requirements and the controller/design it will use, review supported generated
files, then explicitly build. Edit only user-owned sources; generated read-only
files come from their declared inputs. Inspect the compiler output and the
result's source revision.

**With Beitlab AI:** ask it to explain the blockers and propose narrowly scoped
source edits. Apply reviewed changes yourself. Do not ask it to assume a board,
select a superficially similar family adapter or bypass a missing driver.

> Review firmware prerequisites for this robot. List the actual selected
> hardware, validated driver and controller evidence, plus each missing input.
> Do not generate or deploy firmware until those prerequisites are supported.
> Keep the tutorial's assumed model evidence separate from hardware evidence.

A successful compilation establishes that supported source compiled; it does not
establish valid wiring, real-time timing or safe mechanical behavior. Current
shadow paths are explicitly motor-off and do not become real motor control just
because a build succeeded.

## Connect and deploy through the normal gates

Boards connect outbound to Studio's device hub. Studio does not connect into a
user's home network. Follow the supported claim/setup path in **My boards** for
the actual board. Browser flashing is available only for supported targets and
browser protocols. If making an SD card is part of your supported setup, the
opt-in standard flasher is a separate operator task.

Real-robot deployment requires all of the following under the current policy:

1. A teacher/operator role with permission to deploy.

   <!-- step-shot:11-hardware--connect-and-deploy-through-the-normal-gates--1 -->

   ![Deploy is blocked for this student tutorial: the required operator permission is a separate prerequisite.](assets/steps/11-hardware--connect-and-deploy-through-the-normal-gates--1.jpg)

   <!-- /step-shot -->

2. The relevant board inspection, or required generated self-test on custom hardware.

   <!-- step-shot:11-hardware--connect-and-deploy-through-the-normal-gates--2 -->

   ![This arm has no inspected or self-tested real board. Read the actual blocked deployment state.](assets/steps/11-hardware--connect-and-deploy-through-the-normal-gates--2.jpg)

   <!-- /step-shot -->

3. Robot mode enabled.

   <!-- step-shot:11-hardware--connect-and-deploy-through-the-normal-gates--3 -->

   ![No robot mode is enabled for this software-only tutorial; do not bypass its deployment blockers.](assets/steps/11-hardware--connect-and-deploy-through-the-normal-gates--3.jpg)

   <!-- /step-shot -->

4. A passed evaluation for this actual design, controller and supported path.

   <!-- step-shot:11-hardware--connect-and-deploy-through-the-normal-gates--4 -->

   ![The assumed-drive bench pass does not qualify a real controller or satisfy the deployment evaluation.](assets/steps/11-hardware--connect-and-deploy-through-the-normal-gates--4.jpg)

   <!-- /step-shot -->

5. The required stand confirmation and current fault/E-stop checks.

   <!-- step-shot:11-hardware--connect-and-deploy-through-the-normal-gates--5 -->

   ![No stand or E-stop check has been performed. This screenshot illustrates blocked prerequisites only.](assets/steps/11-hardware--connect-and-deploy-through-the-normal-gates--5.jpg)

   <!-- /step-shot -->

Read Deploy's actual blockers. A different project's passing result, an old build,
a component-model pass or an imported simulation-only design does not satisfy
these gates. If a gate refuses the action, resolve its cause with the instructor.

## Other features you may encounter

- **Build guide** collects manufacturing, purchased parts, assembly and bring-up
  work. Verify BOM counts and open mechanical qualifications before ordering.
- **Training** separates setup, an executed run, checkpoint and evaluation. A
  configured policy is not a trained policy. Real GPU training needs the normal
  owner approval; it is unnecessary for this course.
- **ROS 2** integration in Studio is planned. Portable URDF download is useful
  interchange, not evidence of a working Studio ROS 2 bridge. The optional future
  local ROS mode is separate from the browser-only course.
- **Billing** reflects your environment and account. A page marked Paddle sandbox
  uses test transactions/test credits. Public signup grants and production wallet
  enforcement should not be inferred from the local demo interface.
- **Example licenses** are specific to their sources. Some original Beitlab
  examples have no declared redistribution terms yet. Do not assume that a private
  copy grants permission to republish every included asset.

## Check your result

For a lesson submission, state: “CAD and model checked in Studio; scoped assumed-drive
control experiments completed; not verified on hardware.” Then list real-hardware
work still needed. This is a complete and accurate outcome for this course.
