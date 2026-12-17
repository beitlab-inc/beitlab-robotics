# 1. Start the MG90S pen project and learn to move the camera

Two MG90S servos aim a pen at an upright sheet of paper. The base stays on the table. The first joint turns the yoke left and right (pan). The second tips the pen holder up and down (tilt). A spring-loaded slide lets the pen move along its own axis as the tip follows the paper. Each shape is one continuous stroke. A person lifts the pen between strokes.

You can design the mechanism and check its motion in a browser before you have any parts. Choose one route. Follow the steps below to start without AI, or [start with the Beitlab AI prompt](guides/getting-started.md#chat). If you already made a base in the [first robot guide](guides/getting-started.md), keep that project and [continue with the yoke](02-cad.md).

## Open your first project

1. [Log in to Studio](https://studio.beitlab.com/studio/) and open **My robots**. If you need an invitation, [follow the account setup steps](guides/getting-started.md#sign-in). Choose **Build manually**, below the idea box. This begins a project without sending an AI message.

   ![My robots with the Build manually button outlined below the idea box.](assets/pan-tilt/current-home.jpg)

2. Enter **Pan–tilt pen — manual** under **Robot name**. Leave **Start from** set to **Beitlab CAD** and choose **Create**. Use this project for the parts that you design yourself.

   ![New robot dialog with the manual pen project name and Beitlab CAD selected.](assets/pan-tilt/current-new-manual.jpg)

3. Find **Sketch** and **Extrude** above the grid and the timeline below it. You’re in **CAD → Design**. The editor’s **Model** ribbon contains the tools for making solids. After a build, stay in **CAD** and choose **Parts** to inspect solids or **Built model** to move the joints.

   ![Empty Beitlab CAD workspace with Sketch outlined and both levels of navigation visible.](assets/pan-tilt/current-empty.jpg)

**Staying manual?** [Start the base now](02-cad.md#build-by-hand-from-an-empty-editor). Come back for the camera controls once you have a solid to look at.

## Start the assisted copy

This optional exercise shows how to ask for an explanation inside an existing project. For the AI route from scratch, use the [first robot guide](guides/getting-started.md#chat).

1. If you’re comparing both methods, return to **My robots**, choose **Build manually** and create **Pan–tilt pen — AI** with **Beitlab CAD** selected. Otherwise, stay in your project.

   ![The second New robot dialog names the separate AI practice project.](assets/pan-tilt/current-new-assisted.jpg)

2. Open **Beitlab AI** in the project toolbar. Enter the brief below. Read the project name and the draft before choosing **Send**. Use **Learn** for guided explanations or **Build for me** when you want to inspect a proposed edit. The screenshot shows the unsent draft.

   ![The Beitlab AI panel contains a draft about the fixed base, yoke and holder.](assets/pan-tilt/current-brief.jpg)

> Teach me to build the MG90S pan–tilt pen. Read the saved project. Explain how the fixed base, pan_yoke and pen_holder move on upright paper. Wait for my review before editing.

An explanation can help you predict the motion. A change to the saved project requires reviewing the proposal and applying the changes you kept. The course introduction shows the buttons and the resulting project revision. [Review an AI proposal](README.md#review-an-ai-proposal)

## Try orbit, pan and zoom on a visible model

Do this exercise with a solid on the screen. You can come back after making the base in chapter 2. To practise immediately with the illustrated assembly, open the separate inspection copy described at the start of chapter 4. Keep your new manual project for chapter 2. [Make the first parts](02-cad.md) · [Open the inspection copy](04-files.md)

1. In the **Beitlab CAD** editor, finish any open sketch, close the outer chat or Options panel if it covers the model, and choose **Fit**. Look for the flanges of the yoke and the circular end of the pen sleeve. Use these landmarks to see what the camera does.

   ![The complete pan–tilt mechanism is framed on the grid, with the Fit control outlined.](assets/pan-tilt/current-camera-fit.jpg)

2. Hold **Shift** and drag with the **left mouse button** across the model. Release both. The far face comes into view and the view cube turns. Shift lets you orbit even when you begin on a jointed part. On a touchscreen, drag one finger from an empty patch of grid to orbit.

   ![The pen mechanism from a rotated viewpoint with the changed orientation cube outlined.](assets/pan-tilt/current-camera-orbit.jpg)

3. **Right-drag** or **middle-drag** to slide the assembly across the canvas. Its orientation stays the same. On a touchscreen, slide two fingers together in the same direction. With a focused desktop viewport, **Shift + arrow keys** also pans.

   ![The same faces remain visible after the pan shifted the mechanism across the grid.](assets/pan-tilt/current-camera-pan.jpg)

4. Point near the pen holder and **roll the wheel** to bring it closer or farther away. On a touchscreen, spread or pinch two fingers. Choose **Fit** again to recover the whole assembly. While a sketch is open, the editor keeps its plane square to the screen and ordinary orbit drags pan across it.

   ![The wheel zoom brings the pen sleeve closer while preserving the viewing direction.](assets/pan-tilt/current-camera-zoom.jpg)

## When credits run out

Choose **Continue manually**. Check **History** to see which changes you saved, then follow the manual instructions from that point. Beitlab AI and GPU jobs share the account’s available credits. Public checkout is closed. [Read about credits](guides/getting-started.md#limits).

![The credit message offers Continue manually or View credits.](assets/pan-tilt/current-credit-dialog.png)

[Design the three printable parts](02-cad.md)
