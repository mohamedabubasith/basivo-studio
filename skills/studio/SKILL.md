---
name: studio
description: Make icons, favicons, blog covers, social images (Open Graph, X, LinkedIn, Instagram, YouTube thumbnails), quote cards, banners, carousels and simple diagrams as real files, by writing HTML/SVG and rendering it to exact-size PNGs with a local headless browser. Use when the user asks for an icon set, favicon, cover, thumbnail, banner, social card or any designed image with text. A new logo is designed with the logo-design skill; this skill renders it and makes its icons and images. Not for photographs or realistic scenes.
---

# basivo-studio

You design with code: SVG for logos and icons, HTML/CSS for everything else, then
`studio.py` renders pixel-exact PNGs. Text is always spelled right, logos stay vector,
and the result is editable.

`S='sh "${CLAUDE_PLUGIN_ROOT}/scripts/run" studio.py'`

## Workflow

1. **Brand first.** `$S brand`. If there's a kit, use its colours, fonts and logo on
   every image. If not, take them from the project: the app's theme (Tailwind `@theme`,
   CSS variables, `tailwind.config`), an existing logo or favicon, the README. Only if
   there's nothing, pick a small palette and say which (and offer `/studio-brand`).
2. **Workspace.** Put sources and outputs in `studio/<slug>/` in the current project
   (or where the user asks). Keep the `.html`/`.svg` source next to the PNG so it can
   be edited later.
3. **Write one self-contained file.** Inline CSS. Web fonts only from Google Fonts
   (`<link>`), images by relative path or data URI. Size the root element to exactly
   the preset (`$S sizes`), `margin:0`.
4. **Render with a check copy:** `$S render in.html out.png --preset og --check`.
   Output is 2x (sharp on retina screens); `--scale 1` only when a platform needs exact
   pixels.
5. **Look before you hand over.** Read the `check` PNG (max 800 px wide, cheap) for the
   layout, and `$S zoom out.png x,y,w,h` for small text and fine detail. Fix clipping,
   overflow, low contrast, cramped margins, widows, floating or misaligned accents, and
   anything that looks templated. At most 2 fix rounds, then show the user.
6. **Hand over:** open the PNG for the user (`open` / `start ""` / `xdg-open`), give its
   path, say what you made in one line, and offer one change.

## Design rules (the "not AI-looking" part)

- **One idea per image.** One headline (≤ 8 words), an optional line under it, and one
  visual. Cut everything else.
- **Real typography.** A clear hierarchy of 2-3 sizes, one or two families, tight
  headline line height (1.05-1.15), comfortable body (1.4-1.6). The headline is readable
  at thumbnail size: ≥ 64 px on a 1200-wide canvas.
- **Restrained colour.** Brand colours, or 1 accent on a neutral. Contrast ≥ 4.5:1 for
  text. Avoid the tells: purple-to-blue gradients, glowing orbs, glassmorphism blobs,
  random sparkles, neon on black, rainbow meshes, emoji as decoration.
- **Space and grid.** Margins ≥ 6% of the width; align to a grid; leave real empty space.
  Asymmetric layouts beat everything-centred.
- **Texture over gloss.** Flat colour, a subtle grain or paper tone, a crisp shape, a
  real screenshot or chart. Soft shadows only if they mean something.
- **Safe zones.** Keep text out of the outer 5% (platform crops); YouTube thumbnails:
  nothing important bottom-right (timestamp); banners: centre-weight for mobile crops.
- **No fake UI or fake logos** of real companies, and no real people's likeness.

## Details per job

- Logos, marks, wordmarks: use the **logo-design** skill (brief, concepts, tests, kit). This skill renders its
  files (`$S render`, `$S icons`) and puts the logo on covers and social images.
- Logo prompts for an image model (GPT Image, Midjourney, Flux), mascot marks and colourway boards: the
  **base-logo-generator**, **mascot-logo-generator** and **logo-colorway-generator** skills.
- Covers, social images, thumbnails, quote cards, carousels, diagrams:
  read `references/social-images.md`.

## Tokens

Write the file once, then make targeted edits; don't re-read your own source. Look at
`check` copies and `zoom` crops, never the full-size export, and only after a change. Use
`$S icons` for icon sets instead of rendering sizes one by one.

## Can't do

Photographs, realistic people, products or scenes. Say so, and offer a designed
alternative (type-led, shapes, a chart, the user's own photo placed in a layout).
