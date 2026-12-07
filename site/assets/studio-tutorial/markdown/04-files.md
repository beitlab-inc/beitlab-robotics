# 4. Add the MG90S references and revise the pen sleeve

The two MG90S models show where the purchased servos sit in the assembly. You will add their source, check which component carries each case, then revise two dimensions without disturbing the hinge axes.

## Add the purchased references

1. In Studio's CAD **Options**, open **Parts library**, search for `mg90s`, and inspect the maker, nominal dimensions and source notes. The simplified model locates an envelope. Measure the actual horn, spline, screw holes and output axis before making the mount.

   ![The Studio library records the MG90S and its source.](assets/pan-tilt/bc-library.jpg)

2. Open the [beitlab CAD checkpoint with both servos](downloads/bettercad/with-servos.json) in your browser. Copy the entire JSON. In your **own tutorial project**, replace the contents of **Files → cad/bettercad.json**, write “Add purchased pan and tilt MG90S references” in **Change note**, then choose **Save (commit)**. The file includes the reference geometry so the exercise works without finding or downloading a third-party model.

   ![The beitlab CAD project source can be reviewed and replaced in Files.](assets/pan-tilt/bc-file-edit.jpg)

3. Return to beitlab CAD. Open **Browser** and expand the bodies and components. Find `pan_servo` on the base and `tilt_servo` on `pan_yoke`. Both are reference bodies. Save in beitlab CAD with **Ctrl+S** (⌘S on macOS) before continuing, so Studio stores the two imported reference files with the project.

   ![Two MG90S references sit alongside the three editable designed bodies.](assets/pan-tilt/bc-servos.jpg)

4. Choose **Show built CAD** and **Build CAD**. In CAD Options inspect the designed and purchased lists. Expect **three printable bodies** and **two purchased references**. The latter stay out of the printable-parts ZIP.

   ![The saved beitlab CAD assembly builds with separate printable and purchased parts.](assets/pan-tilt/bc-cad-result.jpg)

5. Build **Model**, set pan to +10° and tilt to +10°. The yoke carries the tilt servo case as it pans; the holder changes elevation relative to that case. The base carries the pan servo case.

   ![The model poses the two hinges and their component-owned geometry.](assets/pan-tilt/bc-model-both.jpg)

| Purchased body | Owner | Position relative to owner, mm | Rotation in owner frame |
| --- | --- | --- | --- |
| pan_servo | base | (0, 0, 24) | (0°, 0°, 0°) |
| tilt_servo | pan_yoke | (0, 26.5, 23) | (90°, 0°, 0°) |

## Change the sleeve and bore together

1. In beitlab CAD double-click **Extrude pen_holder 2** in the timeline. Set **Distance** to **34 mm** and choose **OK**. The unchanged start at X 8 puts the new sleeve end at X 42.

   ![The revised sleeve extends 34 mm from the backing plate.](assets/pan-tilt/bc-revise-2.jpg)

2. Edit **Extrude pen_holder 3**, set **Distance** to **42 mm**, choose **OK** and save in beitlab CAD. The bore starts at X 0 and must reach the new end. Inspect the opening before rebuilding.

   ![The matching 42 mm cut opens the revised sleeve all the way through.](assets/pan-tilt/bc-revise-3.jpg)

3. Open **History**. Compare the beitlab CAD save with the reference you committed in Files. Locate the two depth changes. Undo inside a sketch and a saved project revision address different points in the editing process.

   ![The project history includes the beitlab CAD model revision.](assets/pan-tilt/bc-history.jpg)

4. For the rest of the course, return those two distances to **30 mm** and **38 mm**, then save and rebuild. Open **Versions** and name a checkpoint after reading the build results.

   ![A version can record the complete project checkpoint.](assets/pan-tilt/bc-version.jpg)

## Repeat with Beitlab AI

Load and save the same purchased-reference checkpoint in the AI project. Use the existing geometry as the input for this brief.

> Read cad/bettercad.json. Identify the two purchased MG90S references and the links that carry them. Use cad_edit to update only the holder sleeve extrusion from 30 to 34 mm and its bore from 38 to 42 mm. Preserve the imported reference files, component ownership, joint axes, base and yoke. Show the two changed feature IDs and the CAD check result before I decide what to apply.

After applying the reviewed change, compare the same two distances in beitlab CAD. Restore the baseline before the import and control lessons. Motor currents, fixture stiffness, pen contact and the mechanical interface still require measurement. **Not verified on hardware.**

Next: [export and import the project](05-import.md).
