# Beitlab Studio

[Build your first robot](getting-started.md) with a pen and two small servos. Design it [without AI](getting-started.md#my-robots) or [with Beitlab AI](getting-started.md#chat). Both routes use the same dimensions and motion checks. You can start in a browser before buying any parts.

![The assembled pen and two purchased reference servos in the Beitlab CAD workspace.](../assets/pan-tilt/current-servos.jpg)

<h2 id="current-tutorials">Your first session</h2>

[Try a square in the public shape lab](../shape-lab.html) while you wait for an invitation. In [Studio](https://studio.beitlab.com/studio/), start with a single base plate. Follow the [illustrated course](../README.md) to add a turning bracket and a tilting pen holder, then compare the simulated stroke with your target.

<h2 id="guides">Find your starting point</h2>

| You already have | Where to go |
| --- | --- |
| An empty workspace | [Make your first part](getting-started.md) |
| A part to sketch, extrude or assemble | [Design the pen parts](../02-cad.md) and [assemble two hinges](../03-assembly-model.md) |
| A STEP assembly, an STL part or a URDF package | [Choose an import route](import-cad.md) |
| A model and a motion to try | [Create the two-axis control](../06-control.md) and [draw in two dimensions](../08-analysis-simulation.md) |
| A class comparing manual and AI work | [Teacher guide](teachers.md) and [assessment exercise](../12-teaching.md) |
| An AI app of your own | [Connect your own AI](https://robotics.beitlab.com/docs/studio/connect-your-ai.html) |

<h2 id="project">What stays with the robot</h2>

The project keeps its editable CAD, files, build records, control definitions and versions together. A copy has its own history. That makes two copies a practical way to compare approaches and return to an earlier design decision. [Edit files and make a version](../04-files.md).

<h2 id="stages">Move through the stages</h2>

Use **CAD → Design** for geometry and joints. After **Build CAD**, inspect solids in **Parts** and move the joints in **Built model**. Use **Control** for commands and experiment results. The other stages hold requirements, electronics, analysis, simulation and deployment. [Stage reference](stages.md).

<h2 id="ways">Work by hand or with Beitlab AI</h2>

A manual save and an accepted AI proposal both update the project. For assisted work, ask for one change, read its proposed file changes, and apply what you want to keep. Run the same downstream check after either route. [Illustrated review example](../README.md#review-an-ai-proposal).

<h2 id="principles">What the result establishes</h2>

A successful model run tells you how the assumptions in that run behaved. The drawing lesson saves the requested path and simulated servo positions. The physical build needs calibration and a pen that can slide into contact with the paper. [Physical setup](../11-hardware.md).

<h2 id="boards">Connect a board</h2>

For the [Milk-V Duo S](https://robotics.beitlab.com/docs/board/index.html), start with the Robotics Board overview or [set up its SDK](https://robotics.beitlab.com/docs/board/sdk.html). For an [Arduino UNO Q](https://robotics.beitlab.com/docs/board/uno-q.html), install the Linux link, claim the board and run a saved Python file from Firmware.

<h2 id="credits">Credits</h2>

Beitlab CAD, the editor in Studio's CAD stage, is based on [BetterCad](https://github.com/kevinmcaleer/BetterCad) by Kevin McAleer, an open-source CAD tool that runs in the browser. BetterCad is released under the MIT License. Beitlab modified it for Studio and renamed it Beitlab CAD, as the MIT License allows. The original copyright and licence notice ships with the editor.
