# Your first robot in Studio

Make a drawing robot with two small servos. One turns the pen left and right (**pan**). The other points it up and down (**tilt**). Start in your browser with **$0 in parts**. The manual route needs no AI credits, board, printer or GPU job.

**[Try the pen now](../shape-lab.html)** · **[Build without AI](#my-robots)** · **[Build with Beitlab AI](#chat)**

## Try a 20 mm square without an account

Open the [shape lab](../shape-lab.html), choose **Square** and leave the paper distance at **100 mm** and half-size at **10 mm**. Select **Play ideal path**. The green dot follows the blue square back to its first corner.

To compare the plan with a simulation, download the [square experiment record](../downloads/square-model-run.json). In the lab, select **Square** and load the file under **Saved experiment JSON**. Compare the orange simulated stroke with the blue target at the corners.

<h2 id="sign-in">Open a Studio project</h2>

[Open Studio](https://studio.beitlab.com/studio/) and **Log in**. If you need access, choose **Request an invitation**, enter your name and email, then **Send**. The first email confirms your request. After approval, follow the setup link, complete the four steps and select **Create my account**.

On **My robots**, choose **one** route below. Both start with the same flat base. A second project is useful only if you want to compare the two methods.

<h2 id="my-robots">Build without AI</h2>

1. Choose **Build manually** or [open the new CAD project form](https://studio.beitlab.com/studio/?start=cad). Enter `Pan–tilt pen` under **Robot name**, keep **Beitlab CAD** under **Start from** and choose **Create**.
2. Open **CAD → Design**. Select **Library → Box**. Right-click the new body in **Browser**, choose **Rename**, enter `base` and press Enter.
3. Set **Size** to **W 64, D 54, H 4** in millimetres. Set **Position** X, Y and Z to **0** and leave all rotations at zero. Press Tab after each value. Choose **Fit**, then **Save** in the editor.

[Check your base](#workspace) or [follow the illustrated steps](../02-cad.md#build-by-hand-from-an-empty-editor).

![The base is a single thin plate. The Size fields show 64, 54 and 4 mm.](../assets/pan-tilt/current-native-base.jpg)

<h2 id="chat">Build with Beitlab AI</h2>

Beitlab AI uses [shared credits](#limits). Choose where to start before sending the prompt.

- **New project** — On [My robots](https://studio.beitlab.com/studio/), paste the prompt into **What robot do you want to build?** and choose **Send**. You can skip **Enhance prompt**. Generating an enhanced draft also uses credits.
- **Existing pen project** — Open **Beitlab AI** there, omit the first sentence of the prompt and continue at step 2. If you already made the base, [add the other parts](../02-cad.md#build-the-same-solids-with-beitlab-ai) instead.

> Start a blank Beitlab CAD project for a low-cost drawing pen with two MG90S servos. Simulation only. First make just the fixed base. I want one editable rectangular solid named base, 64 mm wide, 54 mm deep and 4 mm high, centred on X and Y, from Z = 0 to 4 mm. Check the dimensions and volume. Leave the yoke, holder, electronics and hardware for later.

![The example brief on My robots, ready to review before sending.](../assets/pan-tilt/current-home-brief.jpg)

1. Answer any questions. **Use answers** puts your reply in the message box for you to review and **Send**. Check that the proposed start is a blank Beitlab CAD design. Choose **Create robot** when the name and starting point are right. This starts another metered AI turn in the project.
2. In **Beitlab AI**, use **Build for me**. Review the proposed `requirements.yaml`. Check the task, first version and acceptance criteria. Resolve any blocking questions and save the agreed brief before asking for geometry.
3. For each proposal, open the changed file. Choose **Keep** or **Reject** for each change. Check any **Then build and record** selections before **Apply what I kept**. Applying can start a follow-up AI request. Use **Reject all** if the proposal misses the brief.

A saved brief is the first step. If the base is still missing, ask “Use the saved requirements to propose just the base in Beitlab CAD.” Review the proposed `cad/beitlab-cad.json` the same way. [See a proposal review](../README.md#review-an-ai-proposal).

<h2 id="workspace">Check your base</h2>

In **CAD → Design**, select `base`. Look for **one solid** measuring **64 × 54 × 4 mm**. The **This part** panel should show **13,824 mm³**. Choose **Build CAD** if the saved design has no current build, then inspect **Parts**. If the plate stands on edge, return to **Design** and check that **4** is the height. Save and rebuild after a correction. A single plate has no moving joints yet.

<h2 id="next">Make the pen move</h2>

- [Add the yoke and holder](../02-cad.md). Continue at manual step 3 or follow the AI instructions for an existing base. You should finish with three bodies.
- [Add the two hinges](../03-assembly-model.md). Save and run **CAD → Parts → Build CAD**. Studio builds the robot model after the parts.
- Open **CAD → Built model**. In **Options → Passive joints**, set pan to **+10°** with tilt at zero. The yoke and holder should turn together while the base stays put. Add **+10°** tilt. Only the holder should tip up. Choose **Zero pose** to return.

![Pan and tilt at +10° in CAD. The sliders are under Passive joints in Options.](../assets/pan-tilt/current-native-model-both.jpg)

The gap above the base leaves room for a servo. The [next lesson](../04-files.md) shows how its case fits. The hinges let you check motion before adding motor details.

[Create the controller](../06-control.md) and [test your own square](../08-analysis-simulation.md) when you’re ready to compare the planned and simulated paths.

<h2 id="limits">Keep costs down</h2>

Manual CAD and the shape lab use no AI credits. Beitlab AI and GPU jobs draw from one shared balance. Owners can check **Credits left** in **Credits**. If you’re a member, ask the account owner. If Studio declines a request, choose **Continue manually**. Keep your saved work and pick up at the first missing part. If you have no project yet, [start manually](#my-robots).

For a physical build, set **Budget for parts** in USD under **Requirements**. Cross off what you already have, then price the rest locally.

| What to count | What you might reuse |
| --- | --- |
| Two MG90S servos, mounts and pivot supports | Servos with matching dimensions and horns |
| A controller with two servo outputs, a compatible driver and power supply | A board and supply you can check against the servo specifications |
| Base, yoke, sliding holder, spring and fasteners | A shared printer or workshop for the three bodies |
| Pen, paper and an upright paper fixture | A lightweight pen and a rigid backing board |

The [hardware lesson](../11-hardware.md) explains what still needs measuring. Fit, motion and ink contact are **not verified on hardware**.

<h2 id="edit">Find a saved change</h2>

Open **History** to check the last saved edit. **Files** holds the native design at `cad/beitlab-cad.json`. [Inspect the project files](../04-files.md).

<h2 id="version">Mark a result</h2>

In **Versions → Options**, choose a name such as `Pen moves on both axes` and select **Make version** to mark the revision you tested.

<h2 id="sessions">Return to a conversation</h2>

Reopen the pen from **My robots**. In **Beitlab AI**, use the session chooser to find the earlier brief. You can keep editing manually in the same project.
