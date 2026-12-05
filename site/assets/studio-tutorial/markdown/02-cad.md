# 2. Design the base and arm

**Goal:** make two editable solids with matching bores. Start in your empty manual
project from [lesson 1](01-start.md). Use millimetres in the workshop. We are
teaching geometry; an 8 mm hole here does not guarantee a fit for an 8 mm shaft.

## Learn the four CAD actions

- **Finish sketch** moves from the flat profile to the solid feature settings.
- **Preview feature** builds a temporary solid for inspection. It does not save
  the project. A part preview can say **Isolated · base**: it shows that part.
- **Apply** changes the workshop draft. You can still undo it before saving.
- **Save and build** saves the authored source, then runs the real CAD build.

A rectangle is centred on its offset. Width is along the first axis of the chosen
plane, height along the second. On **XY**, positive depth goes along +Z. Keep the
plane at XY throughout this lesson.

## Do it yourself: make the base

1. In **CAD → Part workshop → Parts**, click **Add part**.

   <!-- step-shot:02-cad--do-it-yourself-make-the-base--1 -->

   ![Add part opens the sketch editor.](assets/steps/02-cad--do-it-yourself-make-the-base--1.jpg)

   <!-- /step-shot -->

2. Enter **Part name** `base`. Use lowercase names without spaces for source IDs.

   <!-- step-shot:02-cad--do-it-yourself-make-the-base--2 -->

   ![Name the first part base.](assets/steps/02-cad--do-it-yourself-make-the-base--2.jpg)

   <!-- /step-shot -->

3. Select **Profile → Rectangle** and **Sketch plane → XY**.

   <!-- step-shot:02-cad--do-it-yourself-make-the-base--3 -->

   ![Choose Rectangle on XY.](assets/steps/02-cad--do-it-yourself-make-the-base--3.jpg)

   <!-- /step-shot -->

4. Set **Width (mm)** `60`, **Height (mm)** `40`.

   <!-- step-shot:02-cad--do-it-yourself-make-the-base--4 -->

   ![Enter exact base width 60 mm and height 40 mm.](assets/steps/02-cad--do-it-yourself-make-the-base--4.jpg)

   <!-- /step-shot -->

5. Set **Offset X (mm)** `0`, **Offset Y (mm)** `0`, **Offset Z (mm)** `0`.
   The profile runs from X = −30 to +30 and Y = −20 to +20.

   <!-- step-shot:02-cad--do-it-yourself-make-the-base--5 -->

   ![All three offsets are zero; the base profile is centred.](assets/steps/02-cad--do-it-yourself-make-the-base--5.jpg)

   <!-- /step-shot -->

6. Click **Finish sketch**. Set **Tool → Extrude**, **Operation → Add material**,
   **Direction → Forward**, **Depth (mm)** `8`.

   <!-- step-shot:02-cad--do-it-yourself-make-the-base--6 -->

   ![Finish sketch, then extrude forward by 8 mm.](assets/steps/02-cad--do-it-yourself-make-the-base--6.jpg)

   <!-- /step-shot -->

7. Choose **Preview feature** if you want to inspect the temporary solid, close
   that preview, then click **Apply** to add it to the workshop draft.

   <!-- step-shot:02-cad--do-it-yourself-make-the-base--7 -->

   ![Preview the actual temporary native base solid before Apply.](assets/steps/02-cad--do-it-yourself-make-the-base--7.jpg)

   <!-- /step-shot -->

![The base sketch with exact width and height fields and Finish sketch](assets/02-base-sketch.png)

*Set numbers in the inspector; the sketch shows their position. Finish sketch
opens the feature settings. Drawing by eye is optional when exact dimensions
are already known.*

## Cut the base bore

1. Select `base` in Parts.

   <!-- step-shot:02-cad--cut-the-base-bore--1 -->

   ![Select base before adding its bore feature.](assets/steps/02-cad--cut-the-base-bore--1.jpg)

   <!-- /step-shot -->

2. Click **Add feature**. Select **Operation → Cut material**, **Profile → Circle**.

   <!-- step-shot:02-cad--cut-the-base-bore--2 -->

   ![Add a Cut material feature with a Circle profile.](assets/steps/02-cad--cut-the-base-bore--2.jpg)

   <!-- /step-shot -->

3. Use XY, **Diameter (mm)** `8`, and all three offsets `0`.

   <!-- step-shot:02-cad--cut-the-base-bore--3 -->

   ![Set diameter 8 mm and reset all offsets to zero.](assets/steps/02-cad--cut-the-base-bore--3.jpg)

   <!-- /step-shot -->

4. Click **Finish sketch**, set depth `8` and direction Forward, then **Apply**.

   <!-- step-shot:02-cad--cut-the-base-bore--4 -->

   ![Cut forward through the 8 mm thickness, then Apply.](assets/steps/02-cad--cut-the-base-bore--4.jpg)

   <!-- /step-shot -->

5. Read the feature history: an additive rectangle comes before a cut circle.
   Removing material from an empty part cannot work, which is why order matters.

   <!-- step-shot:02-cad--cut-the-base-bore--5 -->

   ![The ordered base history contains Add rectangle, then Cut circle.](assets/steps/02-cad--cut-the-base-bore--5.jpg)

   <!-- /step-shot -->

## Make the arm

Repeat **Add part**, this time with these values:

| Field | Value | Why |
| --- | --- | --- |
| Part name | `arm` | Will be the child of the pivot |
| Profile / plane | Rectangle / XY | Same flat manufacturing direction |
| Width | 100 mm | Overall arm length |
| Height | 18 mm | Arm width |
| Offset X | 40 mm | Keeps the bore 10 mm from the left end |
| Offset Y / Z | 0 / 0 mm | Bore stays on the local origin |
| Depth | 6 mm | Thickness of this part |

Finish the sketch, use Add material / Forward / Extrude, and Apply.
Select `arm`, add a cut circle of diameter `8`, all offsets `0`, depth `6`.
Apply the cut. Do not put the bore at X = 40: the rectangle's centre and the pivot
are deliberately different points.

<!-- step-shot:extra-02-arm-profile -->

![Arm profile: width 100 mm, height 18 mm, centre X40 mm.](assets/steps/extra-02-arm-profile.jpg)

<!-- /step-shot -->

<!-- step-shot:extra-02-arm-bore -->

![Arm bore: diameter 8 mm at the local origin, separate from the rectangle centre.](assets/steps/extra-02-arm-bore.jpg)

<!-- /step-shot -->

The parts can overlap before assembly because both loose origins start at zero.
The next lesson raises and attaches the arm. Do not guess a different sketch
position to hide that temporary overlap.

## With Beitlab AI: reproduce the same feature source

Open the AI project and its assistant. Choose **Learn** for explanations or
**Build for me** for a complete reviewed proposal. Send:

> Teach me to reproduce the tutorial arm in `cad/features.json`, schema
> `beitlab.feature-cad/2`, keeping it editable in the manual Part workshop.
> Make exactly two parts, with zero loose positions and rotations. `base`:
> XY additive rectangle 60 × 40 mm at (0,0,0), forward depth 8 mm, then a
> circular cut diameter 8 mm at (0,0,0), forward depth 8 mm. `arm`: XY
> additive rectangle 100 × 18 mm at (40,0,0), forward depth 6 mm, then a
> circular cut diameter 8 mm at (0,0,0), forward depth 6 mm. For this step
> leave joints empty. Do not change other files or create a Python CAD entry
> point. Explain the centred profiles and propose the file for my review.

<!-- step-shot:extra-02-ai-prompt -->

![Send the tutorial’s exact CAD brief in the separate AI project.](assets/steps/extra-02-ai-prompt.jpg)

<!-- /step-shot -->

1. Open the proposed `cad/features.json` in the central file review.

   <!-- step-shot:02-cad--with-beitlab-ai-reproduce-the-same-feature-source--1 -->

   ![Open the actual agent-proposed CAD file in the central review.](assets/steps/02-cad--with-beitlab-ai-reproduce-the-same-feature-source--1.jpg)

   <!-- /step-shot -->

2. Compare the four features with the tables above. Reject unrelated changes.

   <!-- step-shot:02-cad--with-beitlab-ai-reproduce-the-same-feature-source--2 -->

   ![Compare the actual proposed feature values before keeping the file.](assets/steps/02-cad--with-beitlab-ai-reproduce-the-same-feature-source--2.jpg)

   <!-- /step-shot -->

3. Keep the intended changes and choose the review's explicit Apply action.

   <!-- step-shot:02-cad--with-beitlab-ai-reproduce-the-same-feature-source--3 -->

   ![Apply only the reviewed, kept file; no physical action is involved.](assets/steps/02-cad--with-beitlab-ai-reproduce-the-same-feature-source--3.jpg)

   <!-- /step-shot -->

4. Open CAD after applying. Leave the full CAD build until the joint is added
   in lesson 3: these two loose parts deliberately start at the same origin.
   If an automatic try reports overlap now, inspect the geometry and add the
   intended joint next; do not move the bore or change the part dimensions.

   <!-- step-shot:02-cad--with-beitlab-ai-reproduce-the-same-feature-source--4 -->

   ![The applied source is saved; add the joint before the full assembly build.](assets/steps/02-cad--with-beitlab-ai-reproduce-the-same-feature-source--4.jpg)

   <!-- /step-shot -->

5. Open **Edit parts** to confirm you can still select `base` and `arm` and edit
   their sketches. An image of the right shape alone is not the checkpoint.

   <!-- step-shot:02-cad--with-beitlab-ai-reproduce-the-same-feature-source--5 -->

   ![The actual AI-authored part source reopens in the same editable workshop.](assets/steps/02-cad--with-beitlab-ai-reproduce-the-same-feature-source--5.jpg)

   <!-- /step-shot -->

AI can propose the source, but cannot click your approval for you. If it proposes
arbitrary Python instead, ask it to use the editable feature schema above.

## Check your result

Each project has exactly two parts, each with two ordered features. Base dimensions
are 60 × 40 × 8 mm; arm dimensions are 100 × 18 × 6 mm. Both bores are 8 mm at their
local origins. You can reopen and numerically edit the profiles.

The complete [reference feature file](downloads/features.json) also includes the
joint from lesson 3. Use it for comparison now; pasting it would skip the assembly
exercise. Save and build after that exercise so the final pose is meaningful.

## If a feature fails

- **No material was removed:** check operation Cut material, centre and depth.
- **Arm became two disconnected solids:** an added feature must connect to the
  current part. Make a new part for a separate object.
- **Bore is at the far end:** check its own offset; it does not inherit the
  rectangle's offset of 40 mm.
- **Draft disappeared after reload:** Apply only updates the draft. Save before
  leaving the page. A native preview is also unsaved.

Next: [connect the two parts and build their model](03-assembly-model.md).
