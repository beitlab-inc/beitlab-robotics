# 4. Add two MG90S references and make a controlled revision

**Goal:** preserve editable CAD while learning Files, purchased-part ownership,
change notes, history and versions. The complete reference is a teaching layout;
missing bracket interfaces stay listed as measurements.

## Do it yourself: inspect and add the servo references
1. Open CAD Options and the **Parts library**. Search `mg90s`; open the TowerPro MG90S entry and read its simplified-envelope and source notes.

   ![The library entry identifies the purchased servo and its actual provenance.](assets/pan-tilt/library-mg90s.jpg)

2. Open **Files → cad/features.json**. Compare the saved three-part/two-joint source with features-mechanism.json before replacing anything.

   ![Files shows the authored features and explicit Save (commit) action.](assets/pan-tilt/files-cad.jpg)

3. In this tutorial-only project, paste the complete features.json reference, including `hardware` and `mechanical`. Add the change note “Add two purchased MG90S teaching references” and save.

   ![The hardware list hosts pan_servo on base and tilt_servo on pan_yoke.](assets/pan-tilt/files-hardware.jpg)

4. Return to CAD, build, and inspect the actual report and purchased-part list. The two MG90S entries are purchased geometry, excluded from printable parts. Read the MEASURE notes rather than treating the layout as fabricated.

   ![The completed assembly includes two purchased MG90S references and three designed parts.](assets/pan-tilt/cad-servos.jpg)

5. Build Model again and inspect both joint controls. The tilt-servo case follows the yoke; the pen holder alone tilts around its output axis. Hardware host ownership does not bind the controller bench.

   ![Purchased geometry follows its declared host link in Model.](assets/pan-tilt/model-servos.jpg)

| Purchased instance | Library ID | Host | Position in host, mm | Rotation, degrees |
| --- | --- | --- | --- | --- |
| pan_servo | mg90s | base | (0,0,24) | (0,0,0) |
| tilt_servo | mg90s | pan_yoke | (0,26.5,23) | (90,0,0) |

The maker envelope is not a complete mounting drawing. Servo support below the
yoke, outboard tilt mounting, horn attachment, fasteners and pen insert remain
unqualified. Do not print these educational parts expecting an assembled, tested
plotter without completing those measurements.

## Do it yourself: revise the holder
1. Open Part workshop, select pen_holder and edit its second feature. Change its sleeve depth from30 to34; its start stays X 8.

   ![The sleeve length changes without moving the pen centreline or either joint.](assets/pan-tilt/edit-sleeve.jpg)

2. Edit its cut feature and change bore depth from38 to42 so it still cuts all the way through. Apply, Save and build CAD/Model.

   ![A longer sleeve requires a longer through bore; changing only the outside can close the end.](assets/pan-tilt/edit-bore.jpg)

3. Open History. Read your change note and compare the new commit with the earlier30/38 pair. History is saved source evidence, not the workshop Undo stack.

   ![History retains the original and revised source checkpoints.](assets/pan-tilt/history.jpg)

4. Restore the supplied features.json for the later lessons, save with a clear note and rebuild. In Versions, review the form for a named checkpoint only after the actual intended checks.

   ![A version names a complete project checkpoint; a title alone does not qualify hardware.](assets/pan-tilt/version.jpg)

## Repeat with Beitlab AI

> Inspect the current pan-tilt source. First propose the two exact purchased MG90S
> placements from the course, preserve their provenance and unresolved mechanical
> measurements, and keep them nonprintable. Separately propose a minimal holder
> revision: sleeve depth 30→34 and bore depth 38→42, without changing the axes, back
> plate or controller. Explain why both lengths change. Leave each edit for review;
> restore the baseline before the next lesson. Do not replace unrelated files.

Use the same dimensions, sources and checks as the manual route. Read the proposed
file in the central review, compare the whole file as well as the diff, keep only
the intended changes, and use **Apply what I kept** yourself. Then perform the
same saved build or test. A reply alone is not an executed result.

## More Files tools

New file creates a path in the project; Delete file is an explicit saved source
change. Change note explains why. Save (commit) records source; Build makes derived
outputs. A red/stale result means its inputs differ from current source. Generated
or imported originals may be read-only. Use the declared editable source rather
than trying to overwrite a generated artifact. The feature reference covers the
remaining explorer, log and review controls.

Next: [export and import the same project](05-import.md).
