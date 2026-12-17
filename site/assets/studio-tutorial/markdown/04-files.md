# 4. Edit a project file, add the MG90S references and compare revisions

The assembly you made in chapters 2–3 and the supplied sketch-based reference take different paths to the same designed solids. Your hand-built model records primitives and Combine operations. The reference used here records eight planar sketches and eight extrusions and includes the two servo envelopes. You will edit that reference in a **separate project**, so you can compare both design histories later.

## Open the reference and inspect the purchased parts

1. From **My robots → Build manually**, create **Pan–tilt pen — inspection copy** with **Beitlab CAD** selected. For the assisted repeat, create another copy named **Pan–tilt pen — AI inspection**. Use these copies for the remainder of this chapter.

   ![The start form identifies the inspection copy and native Beitlab CAD starting point.](assets/pan-tilt/current-new-viewer.jpg)

2. In this new project, save the empty design first if `cad/beitlab-cad.json` is missing. Open the downloadable reference below and copy the **entire JSON document**. In the inspection copy, choose **All tools → Files** if Files is outside the stage row. Open **Options** to see the file tree, select `cad/beitlab-cad.json`, click the text editor, select all its text and paste. Enter **Add purchased pan and tilt MG90S references** in **Change note** and choose **Save (commit)**. Wait for **Saved as commit**. Only this inspection copy's CAD file is replaced. [Download the five-body reference](downloads/beitlab-cad/with-servos.json)

   ![The inspection copy’s Files editor contains the reference with its change note ready to save.](assets/pan-tilt/current-checkpoint.jpg)

3. Return to the outer **CAD** stage. In the inner **Browser**, look for `base`, `pan_yoke`, `pen_holder`, `pan_servo` and `tilt_servo`. Expand the component entries as needed. The pan servo case belongs to the fixed base. The tilt servo case travels with the yoke. Click inside the editor and use **Ctrl+S** (or **⌘S**) to save the native model and the referenced part data.

   ![The five-body model in Beitlab CAD shows both purchased servo cases around the designed parts.](assets/pan-tilt/current-servos.jpg)

4. Open outer **Options → Parts library**, search for **MG90S** and select the result. Read the maker, nominal envelope and source notes. Use this record to identify the purchased part. Measure the actual spline, horn, mounting holes and fasteners before cutting or printing hardware.

   ![The MG90S library record shows the manufacturer's part and nominal body envelope.](assets/pan-tilt/current-bc-library.jpg)

5. Choose **CAD → Parts → Build CAD**. When the run finishes, inspect **Options** for the designed and purchased parts. The complete reference should resolve to **three printable bodies and two purchased servo references**. The CAD check reads the source that you saved.

   ![The built result for the saved inspection model and the CAD check status are visible.](assets/pan-tilt/current-built-cad.jpg)

6. Choose **CAD → Built model**. In **Options → Passive joints**, set **pan** and **tilt** to approximately **+10°**. The base and its servo case stay still, the yoke carries the other case, and the sleeve changes elevation. Restore both sliders to zero before comparing another build. The five-body reference flags both hinges as proposed. Check their parent, child, axis and limits against [lesson 3](03-assembly-model.md#place-the-two-hinge-frames).

   ![Both joint controls and the five-body assembly at a positive pan and tilt pose.](assets/pan-tilt/current-ownership.jpg)

## Save a file and read its history

1. Open **Files → README.md** in the inspection copy. Leave the existing text in place and append a heading **Pen setup** with this sentence: “Two MG90S servos, upright paper, spring-loaded pen holder, manual pen lift.” Enter **Record the pen setup** as your change note and choose **Save (commit)**. A README records the intended setup without changing the geometry.

   ![The note about the two servos has been appended and the change note identifies the edit.](assets/pan-tilt/current-edit-readme.jpg)

2. Open **History** and choose the **Record the pen setup** entry. Expand it to read the file path and the added lines. The change note tells you why this revision exists. The diff tells you exactly what the file gained or lost.

   ![The expanded project history entry shows the added README heading and pen description.](assets/pan-tilt/current-readme-diff.jpg)

## Revise the sleeve and keep its bore open

1. Open the native CAD editor. In the bottom timeline double-click **Extrude pen_holder 2**. The reference sleeve begins at X = 8 mm and extends 30 mm. Set **Distance** to **34 mm** and accept with **OK** or **Enter**. The outer sleeve now reaches X = 42 mm.

   ![The sleeve extrusion panel shows the new 34 mm distance.](assets/pan-tilt/current-sleeve.jpg)

2. Double-click **Extrude pen_holder 3**. This cut starts at X = 0 mm. Set **Distance** from **38 mm** to **42 mm**, accept and save with **Ctrl+S** or **⌘S**. Look down the opening. Extending only the outside would have left 4 mm of material blocking the newly lengthened end.

   ![The cut extrusion has been lengthened to 42 mm so the bore reaches the sleeve end.](assets/pan-tilt/current-bore.jpg)

3. In **History**, select the latest saved CAD edit. Read the changed distances in `cad/beitlab-cad.json`. Open older entries if you saved after each extrusion. The CAD timeline records how the geometry is constructed. History records what you saved and when.

   ![The expanded CAD revision shows the two extrusion distance changes in the saved source.](assets/pan-tilt/current-diff.jpg)

4. Return the two distances to **30 mm** and **38 mm** in the editor, save, then choose **Build CAD** and check **Built model**. Open **Versions → Options**, name the checkpoint **Five-body pen baseline**, enter a short note and choose **Make version**. The new entry identifies a revision you can cite alongside a later experiment.

   ![The named Five-body pen baseline appears in the project’s Versions list.](assets/pan-tilt/current-saved-version.jpg)

## Repeat the same edits with Beitlab AI

1. In **Pan–tilt pen — AI inspection**, load the same five-body reference and save it as above. Reproduce the README edit by asking the agent to append the exact **Pen setup** sentence without changing other files. Inspect and apply the proposed README change, then find the same added lines in **History**. The illustrated review is a scripted-provider example using the real review and save controls. [Walk through Keep and Apply](README.md#review-an-ai-proposal)

   ![Studio's review shows the README addition before the reader decides what to keep.](assets/pan-tilt/current-review-diff.jpg)

2. Enter the brief below in project chat. When you send it, inspect each proposed change, the CAD check and the two distances. Keep the intended changes, choose **Apply what I kept**, then reopen the two extrusions in CAD. Perform the same restore, rebuild and named-version check as in the manual copy. The screenshot shows the prompt before sending.

   ![The two-distance modification is ready for review as a draft in Beitlab AI.](assets/pan-tilt/current-revision-brief.jpg)

> Read cad/beitlab-cad.json. Change the pen_holder sleeve extrusion from 30 to 34 mm and its through-bore cut from 38 to 42 mm. Preserve both MG90S references and both joints. Show the two feature IDs, old and new distances and the CAD check before I apply.

Both routes finish at the original 30/38 mm baseline with three designed parts, two purchased references and two joints. The servo cases in CAD describe their envelope. Fit, pen contact and movement on a real mechanism are **not verified on hardware**.

[Export or import the pen project](05-import.md)
