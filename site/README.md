# Beitlab Robotics website

The static company site and product documentation, published with GitHub Pages.

```sh
make site          # build into build/site/ and check every local link and #anchor
make site-serve    # the same, then serve it on http://localhost:8000
```

## Public pages

The homepage owns the Studio pricing preview and GPU cost calculator. The website
links directly to [Studio](https://studio.beitlab.com/studio/) for invitations and
sign-in. Application pages, Ops, session code and checkout stay in Studio.

The terms and privacy policy live in `pages/docs/legal/`. Both are drafts and stay
out of the sitemap, Markdown copies and agent feeds. Keep the document versions
in sync with the versions Studio records at account setup.

## Layout

| Path | What it is |
| --- | --- |
| `site.json` | Site name, optional `repo_url` (adds a GitHub link to the header) and `base_url`, and the docs sidebar order |
| `_layouts/` | Page shells (`home.html`, `docs.html`) and shared fragments (`head`, `header`, `footer`) |
| `pages/` | One HTML file per page, each starting with a `<!--meta ... -->` block (title, description, layout, section) |
| `assets/` | CSS, JS, the favicon and the video stills (posters) |

The promo film and the assembly guide are hosted on YouTube, not in this repository. The homepage shows
each one's local poster with a play button and adds a `youtube-nocookie.com` player only when the visitor
clicks it, so nothing is requested from YouTube before that click. **The video ids are set in one place:**
the `data-youtube-id` attributes in `pages/index.html`: promo `fuwUwTmv6lM`, assembly guide `KdHs2PJQ8xY`
(uploaded 2026-11-30). An id that is not 11 characters shows the poster with "Film coming soon". The site has
no Content-Security-Policy outside the Studio app, so no CSP change is needed for the embed.

`site/product/` holds the pictures the public pages show: robot renders and photographs of the
board. A local build reads the sibling project's file when it exists, and otherwise uses the copy.
The build puts it in `build/site/files/`. Pages refer to a picture with `{{repo:PATH}}`.
`{{root}}` is the relative path to the site root, so the site works under `user.github.io/<repo>/`
and on a custom domain.

Balance Robot v1 is a product for sale. This repository does not publish the STEP models, printed
parts, hardware list, schematics, circuit drawings, subsystems report or engineering book. Those stay in
the private product projects. The film files are not published here either; the assembly guide is
watched on YouTube.

The video stills in `assets/img/` (`hero-robot.jpg`, `promo-poster.jpg`)
are cut from the promo film, and `assembly-poster.jpg` from the assembly guide: refresh them with
`python3 tools/site/build_site.py --posters` (needs opencv and the renders in
`Balanced_robot/design/body_v1/out/video/`).

The homepage robot is live: `assets/js/robot3d.js` poses the URDF with three.js (vendored in
`assets/js/vendor/`, no CDN). The head pan and tilt servos follow the pointer, and scrolling turns
the camera once around the robot while the four-bar legs squat twice. The model is
`assets/robot/robot.json` and `robot.bin` (2 MB), packed from the ROS 2 description package with
`python3 tools/site/robot_model.py` (numpy only; run it after the URDF or its meshes change).

The 60-frame orbit in `assets/orbit/` (`f00.png`–`f59.png`) is the fallback for browsers without
WebGL or with Save-Data on, and the still shown with reduced motion. It is the same CAD scene as
`make renders`, with the plate and floor removed so the robot sits on the page.
Refresh it with the VTK environment `make renders` uses, after that scene exists:

```sh
uv run --no-project --with vtk==9.4.2 --with pillow --with numpy python tools/site/orbit_frames.py
```

## Publishing

`.github/workflows/pages.yml` builds from this repository alone and deploys website changes on
`main` or `master`. After a published render changes, copy that picture into `site/product/` at the
same path and commit it with the change. The build fails if a copy is missing, so a new reference
needs its copy first. Do not copy manufacturing files into this repository.

1. In the repository on GitHub, open **Settings → Pages** and set **Source** to **GitHub Actions**.
2. Push. The site appears at `https://<user>.github.io/<repo>/`.
3. **Custom domain:** `base_url` in `site.json` is `https://robotics.beitlab.com`. Canonical links,
   `sitemap.xml`, `robots.txt` and the share image all use that absolute address, which LinkedIn
   needs in order to fetch `og:image`. With an Actions deploy no `CNAME` file is needed.

GitHub Pages allows 1 GB per site and 100 MB per file. The films are on YouTube, so the robot model is the largest file published here.
