# 5. Export the pen, import it again and check what travelled

The same pen can travel as editable construction history, exact solid geometry, printable mesh triangles or a robot description with joint relationships. Pick the file by what the recipient needs.

| Recipient needs to… | Give them… | What they can recover |
| --- | --- | --- |
| Change the original sketch or extrusion | The native project and its referenced files | Editable timeline, dimensions, components and joints |
| Machine or inspect the solid assembly | STEP | Solid geometry and placements, including the servo envelopes |
| Print the three designed parts | Printable parts ZIP | Individual STL meshes in millimetres |
| Pose the mechanism in another robot project | URDF ZIP | Three links, two joints, limits, mesh paths and a README identifying the build |

Follow the round trip with the **inspection copy** from chapter 4 at the 30/38 mm baseline. Each import starts a **new** robot project. The course downloads are available alongside the export steps.

## Export the three representations

1. In the outer **CAD** stage choose **Show built CAD → Build CAD**. After the checks finish, open **Options** and choose **Download STEP**. Keep the original native project for future dimension changes. [Course STEP assembly](downloads/pan-tilt.step)

   ![The Download STEP action is available on the completed CAD build.](assets/pan-tilt/current-export-step.jpg)

2. From the same result choose **Download printable parts (ZIP)**. Open the ZIP in your system's file viewer. You will find `base.stl`, `pan_yoke.stl`, `pen_holder.stl` and a README. The purchased servo cases belong in the complete STEP assembly. [Course printable parts](downloads/pan-tilt-parts.zip)

   ![Download printable parts (ZIP) is outlined beside the designed-part results.](assets/pan-tilt/current-export-parts.jpg)

3. In the outer **Model** stage, build the model and choose **Download URDF ZIP**. Keep this ZIP intact for Studio import. Inside it, `robot.urdf` refers to meshes under `meshes/`. The README identifies the source build and its check status. [Course URDF and meshes](downloads/pan-tilt-urdf.zip)

   ![Download URDF ZIP is available in Model after the build.](assets/pan-tilt/current-export-urdf.jpg)

## Import the articulated robot

1. Go to **My robots → Import a design**, select **A CAD assembly** and choose the URDF ZIP. Wait for the file check. For this download, expect **3 links, 2 joints, 3 meshes** and two warnings about missing effort or velocity limits. Those warnings describe unbounded values in simulation. The stated travel limits still exist.

   ![The URDF import report shows the mesh count, joint count and the two limit warnings.](assets/pan-tilt/current-import-urdf.jpg)

2. Name it **Pan–tilt pen — URDF copy**. Choose **Fixed base** because the mechanism is attached to a table. Read the rights statement and confirm only when you are entitled to use and change the files. Choose **Create robot**.

   ![URDF creation form showing the independent name, fixed base and source-rights declaration.](assets/pan-tilt/current-import-create.jpg)

3. In the new **Model** project open **Options**. Move pan alone, return it to zero, then move tilt and try both together. The yoke carries the holder while panning. Tilt rotates only the holder relative to the yoke. Compare the model with the measurements below.

   ![The reimported robot exposes both joint sliders and a nonzero test pose.](assets/pan-tilt/current-import-model.jpg)

| Joint | Parent → child | CAD axis and world height | URDF joint axis and origin in the parent | Limits |
| --- | --- | --- | --- | --- |
| pan | base → pan_yoke | +Z, 38 mm | (0, 0, 1) at (0, 0, 0.038) m | ±30° or ±0.523599 rad |
| tilt | pan_yoke → pen_holder | −Y, 61 mm | (−1, 0, 0) at (0, 0, 0.023) m | ±20° or ±0.349066 rad |

The second origin is **23 mm above its parent**, giving 38 + 23 = 61 mm in the assembled home pose. The export maps CAD coordinates into URDF coordinates as (Y, −X, Z − root height), then converts millimetres to metres. Consequently the CAD tilt axis −Y appears as URDF −X. The CAD paper plane at X = 100 mm becomes Y = −0.100 m in the portable frame.

## Import the STEP assembly

1. From **My robots → Import a design**, stay on **A CAD assembly** and choose the course STEP. Read the geometry and inference report. For this file select **+Z** as up, choose **Fixed base**, name the separate copy and complete the rights declaration. Choose **Create robot**.

   ![The STEP import panel reports what Studio could infer from the supplied solids.](assets/pan-tilt/current-import-step.jpg)

2. Open **Files → cad/joints.yaml** on the STEP copy. Compare each parent, child, axis, origin and travel limit against the two-row table above. STEP describes geometry. A relationship that Studio inferred from the shapes needs human review. Leave unresolved joints unconfirmed and use the URDF copy when you need the original articulation.

   ![The STEP copy's joint source shows the inferred arrangement that requires review.](assets/pan-tilt/current-import-step-review.jpg)

## Work with individual parts

1. To study one mesh **inside beitlab CAD**, create a spare empty CAD project. Extract **base.stl** from the printable ZIP. Drag it onto the inner editor canvas and choose **Fit**. The Browser gains a body and the timeline gains an **Import** feature. The source mesh gives you triangles, while the native reference in chapter 4 gives you the dimensioned features.

   ![The actual course base STL appears as a body and an Import feature in the editor.](assets/pan-tilt/current-editor-import.jpg)

2. To assemble all three files as a **Studio loose-parts project**, start again at **My robots → Import a design**, select **Loose parts** and choose the whole printable ZIP. The importer accepts STEP, STL or OBJ parts. For these STLs check **mm** and read the density used for the mass estimate. Choose **Fixed base**, give the copy a separate name, complete the rights declaration and choose **Create robot**.

   ![The loose-parts import report lists the three course parts and their import assumptions.](assets/pan-tilt/current-import-loose.jpg)

3. In the new project's **CAD** stage inspect the **Assemble** tree in **Options**. Keep the base in the root link. For an articulated rebuild the yoke and the holder would each need their own link and one parent. The imported parts begin with their staging arrangement.

   ![The loose-parts project has a placement tree for the three imported STLs.](assets/pan-tilt/current-assemble-tree.jpg)

4. Select **pen_holder**. Inspect its available features and residual move before creating any mate. A concentric mate aligns two real axes and may still allow sliding or turning. A residual move acts after the mates. For this study, stop at inspection. Use the known native or URDF joint origins for the course movement tests.

   ![The selected imported pen holder exposes its features and residual placement controls.](assets/pan-tilt/current-assemble-part.jpg)

## Repeat the import review with Beitlab AI

1. Repeat the same file import in a separately named project and open **Beitlab AI** in the imported copy. Use the prompt below. Compare the reply with the actual report, source and sliders. If the agent proposes a correction, inspect the diff, keep only verified changes, apply and rebuild **Model**. As the file owner, make the source-rights declaration and joint-confirmation decisions yourself. [Review an AI proposal](README.md#review-an-ai-proposal)

   ![A draft asks the agent to audit the URDF copy's saved joints and mark inferred values.](assets/pan-tilt/current-import-brief.jpg)

> Read the import report and the saved model. List each link, joint, parent, child, axis and limits. Compare pan and tilt with the course URDF. Flag any inferred value. Leave source rights, fixed base and joint confirmation for me.

Import succeeds when the checks finish and you can explain the dimensions or joint behavior the chosen format preserved. A simulation pose exercises a mathematical model. Servo commands, pen pressure and the physical drawing still need hardware qualification.

[Make the two-servo control bench](06-control.md)
