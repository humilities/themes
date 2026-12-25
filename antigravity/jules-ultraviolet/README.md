# Jules Ultraviolet · 紫电像素

Paired **Dark** & **Light** alternate UI theme plugin for **Antigravity**, inspired by the retro ultraviolet pixel-terminal aesthetic of **Jules** (deep violet canvas, Bayer-dithered pixel borders, subtle ASCII matrix canopy, wavy dividers, and arcade-calibrated syntax highlighting).

> **Note**: This theme lives separately from the repository's flagship theme, **[Prussian Blossom](../prussian-blossom/)**, and follows its own independent design spec in [`DESIGN.md`](./DESIGN.md).

| Dark Mode (Ultraviolet Terminal) | Light Mode (Lavender Lab Paper) |
| :---: | :---: |
| ![Jules Ultraviolet Dark Preview](../../docs/previews/antigravity-jules-ultraviolet-dark.jpg) | ![Jules Ultraviolet Light Preview](../../docs/previews/antigravity-jules-ultraviolet-light.jpg) |

<details>
<summary>View standalone 16:9 Home wallpaper artwork</summary>

| Dark Wallpaper | Light Wallpaper |
| :---: | :---: |
| ![Dark Home Wallpaper](assets/home-dark.webp) | ![Light Home Wallpaper](assets/home-light.webp) |

</details>

## Highlights

- **Paired Dark & Light Presets** — Registers both modes under one preset label (`Jules Ultraviolet`):
  - **Dark (`jules-ultraviolet-dark`)**: Iconic deep ultraviolet canvas (`#1d0245`), recessed terminal cards (`#130826eb`), glowing violet rims (`#8657d98a`), lavender-chalk prose (`#f1e9ff`), and royal-violet primary actions (`#7c47d9`).
  - **Light (`jules-ultraviolet-light`)**: Calm lavender-vellum canvas (`#f2edf9`), crisp translucent cards (`#fbf9ffeb`), deep iris ink (`#200e3d`), and arcade-inspired ink accents calibrated for daylight reading.
- **Bayer-Dithered Home & Sanctuary Chat Wallpapers** — Crisp `1920×1080` WebP artwork featuring `8×8` ordered pixel dithering, notched wing frames, ASCII matrices, wavy dividers, and a tiny 8-bit pixel octopus cameo on **Home**; serene **center-vignetted** corridors on **Chat** (`chat-dark.webp` / `chat-light.webp`) so long prose and code stay effortless to read.
- **Zero-Clip Ambient Pixel Sprites** — Subtle pixel sparkles, cursor squares, and a mini octopus emblem in outer safe bands (`ambient-dark.svg` / `ambient-light.svg`) using `preserveAspectRatio="xMidYMid meet"`. Defaults to calm static positions and opts into slow compositor-only motion only under `@media (prefers-reduced-motion: no-preference)`.
- **Arcade-Calibrated Prism Syntax & WCAG Verified** — Magenta keywords, electric-cyan functions/builtins, amber-gold strings, lavender classes, and lifted muted-violet comments — every token verified `>= 5.2:1` against composited card surfaces via [`scripts/verify_theme.py`](../../scripts/verify_theme.py).

## Installation

### Option 1: Antigravity CLI (Recommended)

```bash
git clone https://github.com/humilities/themes.git
agy plugin install ./themes/antigravity/jules-ultraviolet
```

### Option 2: Manual Copy

Copy `jules-ultraviolet/` into your global Antigravity plugins directory:

- **Windows**: `%USERPROFILE%\.gemini\config\plugins\jules-ultraviolet`
- **macOS / Linux**: `~/.gemini/config/plugins/jules-ultraviolet`

### Applying the Theme

1. Open **Settings > Appearance > Preset** (or **Plugins > Installed > Jules Ultraviolet**).
2. Select **Jules Ultraviolet** for Dark and/or Light mode and click **Apply**.

## Files

```text
jules-ultraviolet/
├── plugin.json
├── DESIGN.md                       # Dedicated design spec (separate from root DESIGN_LANGUAGE.md)
├── README.md
├── assets/
│   ├── logo.svg                    # Stepped pixel-terminal octopus badge
│   ├── home-dark.webp              # 1920×1080 Home artwork (Dark)
│   ├── chat-dark.webp              # 1920×1080 Center-vignetted Chat sanctuary (Dark)
│   ├── home-light.webp             # 1920×1080 Home artwork (Light)
│   ├── chat-light.webp             # 1920×1080 Center-vignetted Chat sanctuary (Light)
│   ├── ambient-dark.svg            # Zero-clip ambient pixel sprites (Dark)
│   └── ambient-light.svg           # Zero-clip ambient pixel sprites (Light)
└── themes/
    ├── jules-ultraviolet-dark.json
    └── jules-ultraviolet-light.json
```

## Verification

From the repository root:

```bash
python3 scripts/verify_theme.py antigravity/jules-ultraviolet
```

*Note: Preview screenshots in `docs/previews/antigravity-jules-ultraviolet-*.jpg` are high-fidelity mockups rendered directly from the theme's live JSON tokens and WebP/SVG assets.*
