# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This is Nahuel Brandan's GitHub profile repository. The `README.md` renders as the public-facing profile page at github.com/nahuelbrandan. Its primary content is HTML/Markdown with a banner, a typing animation, social links, skill icons, GitHub stats, and the latest blog posts.

## Structure

- `README.md` — the GitHub profile page (rendered by GitHub)
- `resources/` — images for the README (banner, typing animation, and dark/light variants of the logo, LinkedIn icon, GitHub mark, and website icon). `resources/banner_old.png` and `resources/banner_old2.png` are not used by the README; don't delete them unless asked
- `scripts/update_posts.py` — refreshes the list of blog posts in the README
- `.github/workflows/update-posts.yml` — runs that script on a schedule

## Latest blog posts

The block between `<!-- posts:start -->` and `<!-- posts:end -->` in `README.md` is generated: `scripts/update_posts.py` overwrites it with the 3 latest posts from `https://nahuelbrandan.com/feed.xml`.

- Don't edit that block by hand, and don't remove the markers: without them the script exits with an error.
- The workflow runs every day at 12:00 UTC (or manually from the Actions tab), runs the tests first and, if the list changed, commits and pushes directly. Pull remote changes before pushing.
- To run it locally (needs internet, may modify `README.md`; standard library only, no virtualenv needed):

```bash
python3 scripts/update_posts.py
```

- Tests of `render()` (no internet needed): `python3 -m unittest discover -s scripts`

## Typing animation

The animation is a local file, `resources/typing.svg`. To change a phrase:

- Edit its `<text>` element, plus the SVG's `aria-label` and the image's `alt` in `README.md`.
- If the length changes, update `values` and `keyTimes` in both the clip (`width`) and the cursor (`x`) animations. Each letter adds one step of 10.5. Within each animation, `values` and `keyTimes` must have the same number of items.
- The font is embedded and may not include every letter. Check the result in a browser.
- The default colors are for dark mode. The light mode colors are in the SVG's `@media (prefers-color-scheme: light)` rule, so there is no second file. Keep the contrast on white at 4.5:1 or more.

## Key details about the README

- The logo, LinkedIn icon, GitHub mark, and website icon switch between dark and light mode via `<picture>` + `<source media="(prefers-color-scheme: ...)">` — keep both variants when editing them.
- Skills use one `skillicons.dev` icon per technology, each with `width="48"`, `alt`, and `title` (the tooltip).
