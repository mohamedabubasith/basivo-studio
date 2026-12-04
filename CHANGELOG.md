# Changelog

## [0.2.1] - 2026-12-05

### Added
- Sample output in each new skill's `samples/` folder, shown in the README: 4 logo-design concept sheets
  (Alderpeak, Brightdose, Maison Orvelle, Mothlight) and 4 SanbaoAI boards (Moss Lab, Strix Forge,
  Manta Vale, Aster Koi colourway). The skills show these when asked for an example.

## [0.2.0] - 2026-12-05

### Added
- **logo-design** skill, from [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) (MIT):
  brief and word map, 8-12 concepts narrowed to 3, mark-type guide, SVG construction and optical corrections,
  an SVG audit, a test sheet (16/32 px, one colour, reversed, squint, shelf test), a concept sheet, a client
  presentation board with industry mockups, export variants and web icons, and a brand-guidelines template.
  `/studio-logo` now uses it.
- Its 1,432-logo reference library is **not bundled** (the logos are other companies' trademarks).
  `scripts/get_library.py` downloads it once (about 14 MB) to `~/.basivo-studio/logo-library`.
- **base-logo-generator**, **mascot-logo-generator** and **logo-colorway-generator** skills, from
  [SanbaoAI/logo-generator-skill](https://github.com/SanbaoAI/logo-generator-skill) (MIT): logo directions and
  prompts for image models (GPT Image, Midjourney, Flux, Ideogram), mascot-derived marks, and colourway boards.
  Their example images are not included.

### Changed
- The studio skill no longer designs logos itself; it renders and places them. `references/logos.md` is
  replaced by the logo-design skill.

## [0.1.1] - 2026-09-30

### Fixed
- Images were rendered at 1x and looked soft on retina screens. Everything now
  renders at 2x by default (`--scale 1` for exact pixels).
- Logos looked amateur: the logo guide now requires geometric construction on a
  grid (true arcs, one stroke weight, mirrored symmetry, no floating accents),
  HTML wordmarks with ligatures off, a board with a 64/32/16 px row, and a scored
  critique of every concept at 512 px before the user sees it.
- Colours and fonts now come from the project's theme (Tailwind, CSS variables,
  existing logo) when there's no brand kit, instead of an invented palette.

### Added
- `studio.py zoom <png> x,y,w,h`: a full-resolution crop to check fine detail.
- The finished image is opened for the user.

## [0.1.0] - 2026-09-30

### Added
- `studio.py`: renders HTML/SVG to exact-size PNGs with the local Chrome, Edge,
  Chromium or Brave (headless, transparent backgrounds, `--scale`, and a
  `--check` copy capped at 800 px for cheap visual checks).
- 15 size presets (Open Graph, X, LinkedIn, Instagram, YouTube, Medium, slides,
  GitHub social preview and more).
- `icons`: favicon.ico (PNG entries), favicon.svg, apple-touch-icon, PWA and
  maskable icons, site.webmanifest and the `<head>` tags from one SVG.
- `studio` skill with design rules against the "AI look", and references for
  logos and social images.
- Commands: `/studio-brand`, `/studio-logo`, `/studio-image`, `/studio-icons`.
