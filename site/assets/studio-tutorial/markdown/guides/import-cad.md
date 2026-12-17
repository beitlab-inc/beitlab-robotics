# Choose a CAD import route

<h2 id="current-tutorials">Bring the right kind of file</h2>

Start with what you want to do next. To change the sketch or an extrusion dimension, work in the original Beitlab CAD project. To exchange geometry or a robot with another project, use an export. [Follow all three illustrated import exercises](../05-import.md).

<h2 id="formats">Formats and what survives</h2>

| Input | Entry point | What to expect |
| --- | --- | --- |
| A native pen checkpoint | **Files** in a dedicated Beitlab CAD practice project, following the file lesson | Editable features and any component and joint definitions in that checkpoint |
| A STEP solid or STL mesh to add to a design | The native editor's import controls | The supplied geometry becomes an imported object. Its original sketches and construction history travel separately |
| A STEP robot assembly | **My robots → Import a design** | Placed solids and a joint review. STEP geometry alone does not describe how the two servos move |
| A URDF ZIP with local meshes | **My robots → Import a design** | Declared links, frames, joint types, axes and limits, with geometry from its meshes |
| Separate part files for a new assembly | The loose-parts choice in the Studio import workflow | Individual pieces you identify and place before declaring the intended motion |

![The imported base STL appears as a body and an Import step in Beitlab CAD.](../assets/pan-tilt/current-editor-import.jpg)

<h2 id="export">Export from Beitlab CAD</h2>

Save and build the design. Use the CAD result to download a STEP assembly or the teaching parts. Generate the model before downloading its URDF bundle. Keep the original project for future feature edits. [STEP reference](../downloads/pan-tilt.step) · [STL parts](../downloads/pan-tilt-parts.zip) · [URDF reference](../downloads/pan-tilt-urdf.zip).

<h2 id="import">Give each import a separate project</h2>

For a complete robot, open the import dialog on **My robots** and pick the matching format. Inspect the reported contents before creating the project. The course pen has a fixed base and uses Z up. When prompted, select the actual source orientation and confirm the rights for the files you supplied. [Screenshots and example files](../05-import.md).

![The robot import dialog lists the links, joints and meshes found in the exported URDF package.](../assets/pan-tilt/current-import-urdf.jpg)

<h2 id="checks">Read the report</h2>

Check units against the 64 mm base width. A missing mesh, missing link, unexpected part count or scale error is worth resolving before assembly work. For a URDF ZIP, the named mesh paths must resolve inside the package. Read any blocking diagnostic and re-export the corrected package.

<h2 id="joints">Review pan and tilt</h2>

Identify the stationary base, the yoke that moves with pan, and the holder that moves with tilt. Confirm proposed STEP joints against the native source. Look for nested motion and the intended limits, pan ±30° and tilt ±20°. In URDF, the displayed axis is relative to the joint frame. Check actual motion and frame orientation before changing a sign. [Model and motion checks](../03-assembly-model.md).

![The imported robot exposes the pan and tilt controls in CAD → Built model.](../assets/pan-tilt/current-import-model.jpg)

<h2 id="mass">Mass and reference frames</h2>

An inferred density gives an estimated part mass. Note material assumptions, measured masses and servo references separately. Imported solid volume alone cannot tell you the mass of the actual spring, hardware or motor assembly.

<h2 id="next">Keep an editable master</h2>

Name the imported project so you can distinguish it from both native course copies. Compare a pose or measurement in the import against its original. Continue manual geometry and assisted CAD edits in a native project with its feature timeline. [Inspect the two versions](../04-files.md).
