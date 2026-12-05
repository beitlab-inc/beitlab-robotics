# 4. Change files and recover mistakes

**Goal:** lengthen the arm from 100 to 120 mm while holding the pivot and left
end fixed. You will understand how a graphical edit and a source edit describe
the same change. Start from the successfully built project in lesson 3.

## Know what is saved

`cad/features.json` stores the workshop's ordered features and joints. A manual
workshop save writes this source to the project history. Files lets you read or
edit it directly. Keep one active editing path at a time: save/close the workshop
before changing the same file in Files, and reload the workshop after a file edit.

A saved change is a **commit**. A build is a separate result made from saved
inputs. A **version** names a checkpoint of the whole project. None of those is
the same as an unsaved preview.

## Do it yourself: edit the sketch

1. In CAD open **Edit parts**, select `arm`, then its first rectangle sketch.

   <!-- step-shot:04-files--do-it-yourself-edit-the-sketch--1 -->

   ![Edit the first arm rectangle sketch, not the circular bore.](assets/steps/04-files--do-it-yourself-edit-the-sketch--1.jpg)

   <!-- /step-shot -->

2. Change **Width (mm)** from `100` to `120`.

   <!-- step-shot:04-files--do-it-yourself-edit-the-sketch--2 -->

   ![Change the arm length to 120 mm.](assets/steps/04-files--do-it-yourself-edit-the-sketch--2.jpg)

   <!-- /step-shot -->

3. Change **Offset X (mm)** from `40` to `50`.

   <!-- step-shot:04-files--do-it-yourself-edit-the-sketch--3 -->

   ![Move the rectangle centre to X50 to hold the left edge at −10 mm.](assets/steps/04-files--do-it-yourself-edit-the-sketch--3.jpg)

   <!-- /step-shot -->

4. Keep height `18`, depth `6`, the bore at zero and the pivot unchanged.

   <!-- step-shot:04-files--do-it-yourself-edit-the-sketch--4 -->

   ![Keep height 18 mm, depth 6 mm, the bore and pivot unchanged.](assets/steps/04-files--do-it-yourself-edit-the-sketch--4.jpg)

   <!-- /step-shot -->

5. Apply and **Save and build**. Rebuild **Model** too if its result is stale.

   <!-- step-shot:04-files--do-it-yourself-edit-the-sketch--5 -->

   ![Save and rebuild CAD and Model for the revised source.](assets/steps/04-files--do-it-yourself-edit-the-sketch--5.jpg)

   <!-- /step-shot -->

6. Pose the arm at zero and at ±30°. Its left end remains X = −10 mm in the
   arm frame, while the right end moves from +90 to +110 mm.

   <!-- step-shot:04-files--do-it-yourself-edit-the-sketch--6 -->

   ![The longer arm still pivots about its original bore.](assets/steps/04-files--do-it-yourself-edit-the-sketch--6.jpg)

   <!-- /step-shot -->

Why two values? A centred rectangle's left edge is `centre − width/2`.
Before: `40 − 100/2 = −10`. After: `50 − 120/2 = −10`.
Changing only width gives `40 − 120/2 = −20`: the wrong left end.

## Do the same edit in Files

You can use this route instead of the sketch editor. To practise both, restore
the baseline through the normal editor first; do not lengthen it twice.

1. Open **All tools → Files** and select `cad/features.json`.

   <!-- step-shot:04-files--do-the-same-edit-in-files--1 -->

   ![Open Files and select cad/features.json.](assets/steps/04-files--do-the-same-edit-in-files--1.jpg)

   <!-- /step-shot -->

2. Find the part whose `id` is `arm`, then its first additive rectangle.

   <!-- step-shot:04-files--do-the-same-edit-in-files--2 -->

   ![Find the arm and its first additive rectangle.](assets/steps/04-files--do-the-same-edit-in-files--2.jpg)

   <!-- /step-shot -->

3. Change only its `size_mm` and first `offset_mm` number:

   <!-- step-shot:04-files--do-the-same-edit-in-files--3 -->

   ![Change only the rectangle size to (120,18) and offset to (50,0,0).](assets/steps/04-files--do-the-same-edit-in-files--3.jpg)

   <!-- /step-shot -->

```json
"size_mm": [120, 18],
"offset_mm": [50, 0, 0]
```

4. Enter `Lengthen arm; keep pivot and left end fixed` in **Change note**,
   then click **Save (commit)**.

   <!-- step-shot:04-files--do-the-same-edit-in-files--4 -->

   ![Write the change note, then Save (commit).](assets/steps/04-files--do-the-same-edit-in-files--4.jpg)

   <!-- /step-shot -->

5. Open **History** and inspect that saved change. It should contain two numeric
   edits, not a new unrelated robot.

   <!-- step-shot:04-files--do-the-same-edit-in-files--5 -->

   ![History records the manual arm edit with its note.](assets/steps/04-files--do-the-same-edit-in-files--5.jpg)

   <!-- /step-shot -->

6. Return to CAD, reload the saved source if asked, and rebuild CAD and Model.

   <!-- step-shot:04-files--do-the-same-edit-in-files--6 -->

   ![Rebuild the saved file change; earlier results retain their original inputs.](assets/steps/04-files--do-the-same-edit-in-files--6.jpg)

   <!-- /step-shot -->

**New file** creates a path in the project. Use it for a note such as
`docs/tutorial-notes.md`, then save its content. To discard an unsaved file edit, reopen the file and confirm the
**Discard your unsaved changes** prompt. This does not undo an already saved commit. For a saved mistake, edit the
values back and save a new corrective change, or use a restore action only when
its review shows exactly what will be restored.

<!-- step-shot:extra-04-version -->

![Versions names a checkpoint; read readiness independently of the name.](assets/steps/extra-04-version.jpg)

<!-- /step-shot -->

## With Beitlab AI

Save any manual draft before asking the assistant to read it. Send:

> In `cad/features.json`, lengthen only `arm` from 100 to 120 mm. Keep the
> pivot and the arm's left edge fixed. Change its first rectangle's size_mm
> to [120,18] and offset_mm to [50,0,0]. Preserve the bore, depth, base,
> hardware fields if present, all joints and the control files. Show the
> smallest diff and explain the left-edge calculation before I apply it.

Open the file listed in the proposal. Use Keep/Reject at the change or file level
as needed, then the explicit Apply action for the intended changes. If the agent
proposes changing both parts, reject those extra changes. Build and inspect the
same two end positions. The agent's temporary tries do not replace your saved
project result.

![The revised feature source saved in the Files editor](assets/15-file-revision.png)

*Inspect the arm feature: length 120 mm, centre X50. The joint definition remains unchanged.*

![An AI assistance prompt typed in Studio, before Send](assets/12-ai-prompt-draft.png)

*This is an unsent prompt, not an AI reply. Sending is a separate action using your AI allowance.*

## Handle stale results and conflicts

- **Stale** means a result was made for different saved inputs. It is useful
  historical evidence, but is not a fresh check of your edit. Rerun the affected
  CAD, Model and later tests.
- If another session saved the same source, Studio may refuse your old draft.
  Copy your unsaved text to a personal note, inspect the current saved version,
  reload and reapply the intended change. Do not force old content over new work.
- Do not edit `records/`, imported originals or generated read-only files. Change
  the editable source that produces them.

## Make a checkpoint

Open **Versions**, enter a name such as `Tutorial arm geometry v1`, add a note
with your dimensions, and choose **Make version**. Read the reported readiness
and blockers. A named version is still useful even when the project has no
qualified controller, electronics or firmware; do not expect this geometric
exercise to earn a complete robot readiness level.

## Check your result

The manual and AI project diffs express the same geometry change. Both arm bores
stay at local (0,0), and both zero-pose left ends stay at −10 mm. History explains
what you changed. You can export the project ZIP for current files or a git bundle
for history without installing git to complete the lesson.

For the following import and control exercises use the original 100 mm baseline,
or clearly note the 120 mm revision. The downloadable exports are the 100 mm
baseline; comparing them with a 120 mm project would mix revisions.

Next: [import the same robot](05-import.md).
