# basivo-studio

![basivo-studio](assets/social.png)

**Logos, icons and social images for Claude Code, designed rather than generated.**
Claude writes SVG and HTML, and the headless Chrome or Edge already on your machine
renders them into exact-size PNGs.

- **Text is always spelled right.** It's real type, not pixels an image model guessed.
- **Logos are real vectors**, so they're sharp at any size and you can edit them.
- **Exact sizes** for every platform, plus a full favicon and app-icon set from one SVG.
- **One brand kit** of colours, fonts and logo, so every image matches.
- **Free and offline.** Standard-library Python, with no API keys, no image model and no npm.

## Commands

| Command | What you get |
|---|---|
| `/studio-brand [name]` | `studio/brand.json` (colours, fonts, logo, style) and a swatch board |
| `/studio-logo <name> [idea]` | Brief, 3 distinct SVG concepts tested at 16-32 px; pick one and get the kit: colour, lockups, mono and reversed versions, icons, presentation board, guidelines |
| `/studio-image <type> "<headline>"` | A cover, Open Graph card, banner, thumbnail, quote card, carousel or diagram at the right size |
| `/studio-icons <logo.svg>` | favicon.ico and .svg, apple-touch-icon, PWA 192/512, maskable icon, site.webmanifest and the `<head>` tags |

You can also just ask: *"make a YouTube thumbnail for my video about MCP servers"*.

Claude looks at a small check copy of every image before handing it over. It fixes
clipping, contrast and cramped layouts, and follows design rules that avoid the usual
"AI look" (purple gradients, glowing blobs, everything centred).

## Skills

| Skill | What it does |
|---|---|
| `studio` | Covers, social images, thumbnails, quote cards, carousels, diagrams, icon sets; renders everything to PNG |
| `logo-design` | A logo from brief to kit, built as clean SVG, tested at 16 px, presented with mockups |
| `base-logo-generator` | Logo directions and ready prompts for image models (GPT Image, Midjourney, Flux, Ideogram) |
| `mascot-logo-generator` | A logo from the most recognisable feature of an animal, character or object, as image-model prompts |
| `logo-colorway-generator` | Colour systems and colourway boards for an existing logo, as image-model prompts |

The logo-design skill can compare your mark with 1,432 real logos. They are other companies' trademarks, so
they are not included: `python3 skills/logo-design/scripts/get_library.py` downloads them once (about 14 MB,
to `~/.basivo-studio/logo-library`), for study only.

## Samples

From the original projects, kept in each skill's `samples/` folder.

**logo-design** (concept sheets for fictional brands)

| | |
|---|---|
| ![Alderpeak](skills/logo-design/samples/alderpeak-concepts.png) | ![Brightdose](skills/logo-design/samples/brightdose-concepts.png) |
| ![Maison Orvelle](skills/logo-design/samples/maison-orvelle-concepts.png) | ![Mothlight](skills/logo-design/samples/mothlight-concepts.png) |

**base-logo-generator, mascot-logo-generator, logo-colorway-generator** (image-model boards)

| | |
|---|---|
| ![Moss Lab, base logo](skills/base-logo-generator/samples/moss-lab-brand-system-board.jpg) | ![Strix Forge, mascot logo](skills/mascot-logo-generator/samples/strix-forge-brand-system-board.jpg) |
| ![Manta Vale, mascot logo](skills/mascot-logo-generator/samples/manta-vale-brand-system-board.jpg) | ![Aster Koi, colourway](skills/logo-colorway-generator/samples/aster-koi-colorway-board.jpg) |

## Sizes

`studio.py sizes` lists them all: `og` 1200×630, `medium-cover` 1400×788, `blog-cover`
1600×900, `youtube-thumb` 1280×720, `x-post`, `x-banner`, `linkedin-post`,
`linkedin-banner`, `instagram-post`, `instagram-portrait`, `story`, `youtube-banner`,
`slide`, `logo`, `github-social`. You can also give any `--size WxH`, and `--scale 2`
for retina.

## Install (any OS)

You need Claude Code, Python 3.8+ and Google Chrome, Microsoft Edge, Chromium or
Brave. Windows always has Edge.

```
claude plugin marketplace add mohamedabubasith/basivo-plugins
claude plugin install basivo-studio@basivo
```

Restart Claude Code. If your browser is somewhere unusual, set `BASIVO_STUDIO_BROWSER`
to its path. `studio.py doctor` shows which browser it will use.

## Where files go

Sources and images go in `studio/<name>/` in your project (`.html`/`.svg` next to the
`.png`), so you can ask for changes later. Icons go in `public/` when the project has
one.

## Limits

No photographs or realistic scenes: that needs an image model. Studio can place your
own photos and screenshots into layouts.

Works well with [basivo-operator](https://github.com/mohamedabubasith/basivo-operator):
make the cover here, then have the operator upload it to Medium.

## Credits

- `logo-design`: [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill), MIT, © 2026 kaankiziltug.
- `base-logo-generator`, `mascot-logo-generator`, `logo-colorway-generator`:
  [SanbaoAI/logo-generator-skill](https://github.com/SanbaoAI/logo-generator-skill), MIT, © 2026 SanbaoAI.

Each keeps its licence file in its folder. basivo-studio changed their trigger descriptions so they don't
compete, made the logo library an optional download, and kept 4 example images from each project
(the SanbaoAI boards converted to JPEG to keep the plugin small).

## Tests

```
python3 tests/test_studio.py
```

Part of the [Basivo plugins](https://github.com/mohamedabubasith/basivo-plugins).
Made by [Basivo](https://basivo.in).
