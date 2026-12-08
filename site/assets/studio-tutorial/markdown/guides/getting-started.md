# Getting started with beitlab CAD

Your first milestone is small. Open an editable robot, find its feature timeline and make one change you can find again. [Follow the illustrated first lesson](../01-start.md).

<h2 id="sign-in">Sign in to your workspace</h2>

Use the Studio link and account from your invitation. This documentation site is public. On a desktop, keep the documentation and your project in separate tabs so the picture and the working controls are both easy to find.

<h2 id="my-robots">Create the pen project</h2>

Choose **Build manually** on **My robots**, give the project a distinctive name, keep **beitlab CAD** as the starting point and create it. Repeat for the assisted copy. Choose **Import a design** instead when your starting point is a complete exported robot. [Import guide](import-cad.md).

![The manual project form shows beitlab CAD as the starting point.](../assets/pan-tilt/current-new-manual.jpg)

<h2 id="workspace">Find the editable geometry</h2>

In **CAD**, the editor shows a grid, tools and feature timeline. Drag with **Shift + left mouse** to orbit, use the middle or right button to pan, and use the wheel to zoom. **Fit** brings the model back into view. **Show built CAD** opens the output of the last build. **Open CAD editor** takes you back to the timeline. [Design the base, yoke and holder](../02-cad.md).

![Fit brings the entire pen back into view in the native beitlab CAD editor.](../assets/pan-tilt/current-camera-fit.jpg)

<h2 id="chat">Review an assisted change</h2>

Open the assisted project's **Beitlab AI** panel. Name the part, dimension, units and change you want. For example, ask for the same base envelope you built by hand. Read the proposed change, use **Keep** or **Reject**, and choose **Apply what I kept**. Then inspect the saved source and its build. [See the review controls in use](../README.md#review-an-ai-proposal).

![Whole-file review shows a requested pen brief change beside Keep and Reject. This example uses the scripted test reply from the course.](../assets/pan-tilt/current-review-diff.jpg)

<h2 id="sessions">Keep a conversation with its project</h2>

Use the session chooser in the project chat to reopen a design conversation or start a separate investigation. Keep the drawing brief with the assisted pen project. When asking about a result, include the experiment name and the parameter you changed.

<h2 id="limits">When credits run out</h2>

Opening a project or typing a draft lets you prepare a request. When a spending action exceeds the allowance, Studio shows a dialog with credit options. Dismiss it to continue by hand, or follow the purchase options shown for your account. Retrying a spending action checks again. [Start and credit-dialog screenshots](../01-start.md).

<h2 id="edit">Save an edit</h2>

**Files** shows the text Studio saved. The native model is stored at `cad/beitlab-cad.json`. In the editor it is called **beitlab CAD**. Use the CAD tools for geometry and **Files** when the lesson calls for a text edit. Write a change note you can recognise in **History**. [Edit and recover a file](../04-files.md).

![History makes the saved pen edit available for inspection.](../assets/pan-tilt/current-readme-diff.jpg)

<h2 id="version">Mark a result you can return to</h2>

A commit identifies one saved change. A named version marks the project revision you want to compare or submit. Give the version a name that explains what it contains and record the relevant model or control results beside it. [Versions and evidence](../12-teaching.md).

<h2 id="next">Build the first part</h2>

Start with the base plate. Its 64 × 54 × 4 mm envelope makes swapped axes and unit mistakes easy to spot. [Open the CAD lesson](../02-cad.md).
