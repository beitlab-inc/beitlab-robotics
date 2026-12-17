# Studio stage reference

<h2 id="current-tutorials">Find the tool for your next check</h2>

The pen course uses the same parts, axes and paper for every stage. Open the stage on the project page. **All tools** helps you reach a stage outside the visible tab strip. [Illustrated feature reference](../10-feature-reference.md).

<h2 id="pipeline">The path through the pen project</h2>

| Question | Stage or tool |
| --- | --- |
| Does the bore pass through both ears? | Edit or inspect **CAD**, then build the saved design |
| Does the pen tilt independently of pan? | Open **CAD → Built model** and move one joint at a time |
| Does the servo model follow a given target? | Run the named test in **Control**, then inspect **Experiments** |
| What was different last time? | Compare the saved run inputs, the source in **Files** and the project **History** |

<h2 id="requirements">Requirements</h2>

Write down the intended drawing size, paper position, zero pose and two servo channels. Leave physical measurements open until you can take them. The pen project uses a 20 mm-wide reference drawing. [Start the drawing brief](../01-start.md).

<h2 id="electronics">Electronics</h2>

Use the inventory, brain, pin map and power views to document the hardware you actually have. A purchased MG90S body in CAD is a mechanical reference. It does not assign a physical channel or validate the supply. [Prepare the pen hardware](../11-hardware.md).

<h2 id="self-test">Board checks</h2>

A supported carrier uses its inspection. A custom board configuration uses its applicable generated self-test and operator confirmations. A test that reads an ID or sensor does not calibrate the servos. Check the results for the actual board and configuration.

<h2 id="cad">CAD</h2>

Use **Beitlab CAD** to create bodies, change features, and locate joints. Save in **Design** and choose **Build CAD**. Inspect the resulting solids in **Parts**. Return to **Design** to make changes. The native saved file is `cad/beitlab-cad.json`. [Build the pen from an empty editor](../02-cad.md) · [Sketch and feature tools](../09-cad-recipes.md).

![The three authored solids are visible together in the native CAD editor.](../assets/pan-tilt/current-native-three-solids.jpg)

<h2 id="model">Built model in CAD</h2>

Studio builds the robot model after the parts. Open **CAD → Built model**, inspect the links and frames, then try a positive pan and a positive tilt separately. Return both to zero. An initial pose that looks right can still hide a reversed axis. [Assemble and inspect both joints](../03-assembly-model.md).

<h2 id="analysis">Analysis</h2>

Inspect the quantities the generated model can support. Check units and the reference frame. The pen lesson also calculates the two required angles from a point on a flat sheet. [Drawing geometry and model comparison](../08-analysis-simulation.md).

<h2 id="simulate">Simulate</h2>

Open the simulation tools to inspect motion and model setup. The browser preview is a separate activity from the saved control experiments that produce the pen's tracking traces. Record which tool produced an observation. [Simulation and the shape lab](../08-analysis-simulation.md).

<h2 id="control">Control and Experiments</h2>

Create the control architecture, declare the two targets and run the named tests. In **Experiments**, compare the baseline against one deliberate change to tilt response. Read the units and criteria on both results. [Create the control](../06-control.md) · [Run the comparison](../07-experiments.md).

![The comparison view puts recorded experiment results side by side.](../assets/pan-tilt/current-experiment-compare.jpg)

<h2 id="firmware">Firmware</h2>

Choose firmware for the board you own and check the build diagnostics. The pen course supplies a software control bench and real-world calibration procedure. A board-specific output implementation is a separate deliverable. [Hardware preparation](../11-hardware.md).

<h2 id="flash">Browser flashing</h2>

Supported board starters have board-specific build and flash actions. Verify the board choice, target connection and physical setup before following that board's instructions. Flashing firmware can change what happens at power-up.

<h2 id="deploy">Deploy</h2>

A real-robot deployment requires a teacher, a checked board, robot mode, a passed evaluation for the current design and stand confirmation. The pen model's passing step test is evidence about its unbound bench. [Deploy checks](teachers.md#deploy).

<h2 id="lessons">Lessons</h2>

Class lessons record their own criteria and progress. Use the same acceptance checks for manual and assisted pen projects, and identify which observations are CAD, simulation or physical evidence. [Teaching exercise](../12-teaching.md).

<h2 id="files-history">Files, History and Versions</h2>

**Files** holds editable sources, **History** lists commits and **Versions** marks revisions for comparison. Check the project and path before saving a replacement. [File editing walkthrough](../04-files.md).
