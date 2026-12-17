# How Studio keeps a design and its results together

<h2 id="current-tutorials">Follow one change</h2>

Suppose you enlarge the bore in a pen holder. The editable CAD changes first. Building CAD produces fresh solids. The model can then be regenerated and inspected. A control run belongs to a specific definition and set of assumptions. The [pen course](../README.md) gives you files and checks for each handoff.

<h2 id="pieces">The workspace and its outputs</h2>

| Place | What it contains |
| --- | --- |
| Beitlab CAD | The editable feature timeline, component relationships and joint definitions |
| CAD build | Built geometry, part checks and exportable solids for a saved revision |
| CAD → Built model | Generated robot links, frames, joint limits and model checks |
| Control and Experiments | The controller definition, test inputs, criteria, saved samples and comparisons |
| Files, History and Versions | Sources, individual changes and named project revisions |

![The built CAD view shows the result of the saved pen geometry.](../assets/pan-tilt/current-built-cad.jpg)

<h2 id="projects">Where the project files live</h2>

The Studio browser stores a save in your private project. For native CAD the source is `cad/beitlab-cad.json`. For the two-axis control bench the source is `control/architecture.yaml`. Imported robots use the files and model definitions created by their import route. Open **Files** on the project you mean to change. [Project files](../04-files.md) · [Import formats](import-cad.md).

<h2 id="pipeline">What a build proves</h2>

After saving, build the stage that consumes the change. Inspect its result and the revision it used. A green CAD result establishes that the parts built. Move each joint in **CAD → Built model** to check its axis and parent. A saved controller step test adds evidence about the specified response. These are separate observations. [Assemble and generate a model](../03-assembly-model.md) · [Compare experiments](../07-experiments.md).

<h2 id="contract">Inputs and outputs of a controller</h2>

In the pen example the input is an ordered pair of targets in radians, pan first. A path component limits the reference speed. Two assumed internal servo models produce simulated angular positions. A saved experiment records those positions and its pass conditions. The bench is unbound, so sending a target here moves no physical servo. [Build the controller](../06-control.md).

![The control graph connects the two target channels to the assumed servo responses.](../assets/pan-tilt/current-control-graph.jpg)

<h2 id="ai">What Beitlab AI can change</h2>

Beitlab AI works on the same saved project that you open in the browser. Ask it to read the native CAD and use the CAD editing tool for geometry. Review the proposed model under its saved filename. Accept the intended edit, then run the same geometry and model checks you would use after a manual edit. [How to review a proposal](../README.md#review-an-ai-proposal).

<h2 id="boards">Where physical motion begins</h2>

A physical drawing requires a measured pen assembly, two calibrated servos, a suitable supply and a board-specific driver. Boards using Studio's device service connect out to Studio. A saved model experiment supplies no wiring, PWM output or proof of contact. [Physical setup](../11-hardware.md) · [Teacher deployment checks](teachers.md#deploy).
