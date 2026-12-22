# Prussian Blossom · 蓝晒杏花

Paired **Dark** & **Light** UI theme plugin for **Antigravity**, inspired by Prussian-blue Almond Blossom cyanotype art and blue-and-white porcelain ink washes on archival rice paper.

| Dark Mode (Night Cyanotype) | Light Mode (Porcelain on Rice Paper) |
| :---: | :---: |
| ![Prussian Blossom Dark Preview](../../docs/previews/antigravity-prussian-blossom-dark.jpg) | ![Prussian Blossom Light Preview](../../docs/previews/antigravity-prussian-blossom-light.jpg) |

<details>
<summary>View standalone 16:9 Home wallpaper artwork</summary>

| Dark Wallpaper | Light Wallpaper |
| :---: | :---: |
| ![Dark Home Wallpaper](assets/home-dark.webp) | ![Light Home Wallpaper](assets/home-light.webp) |

</details>

## Features

- **Paired Dark & Light Presets** — Registers both modes under one preset label (`Prussian Blossom`):
  - **Dark (`prussian-blossom-dark`)**: Deep Prussian-blue canvas (`#071e36`), airy lightly translucent sapphire composer & cards (`#0e2f50e8`), crisp ice-blue hairlines (`#9fd8f566`), and warm chalk-white body text.
  - **Light (`prussian-blossom-light`)**: Warm archival rice-paper canvas (`#f5f3ee`), matching warm ivory stationery composer & cards (`#fbf9f4eb`), soft Prussian-ink borders (`#234f7547`), and deep slate-indigo typography.
- **Separate Home & Chat Wallpapers** — Full-bleed `1920×1080` WebP artwork on **Home** seamlessly fading into the canvas bottom; calm **center-vignetted** variants (`chat-dark.webp` / `chat-light.webp`) in **Chat** so long prose and code remain crisp and effortless to read.
- **Zero-Clip Drifting SVG Petals** — Subtle slow-drifting almond petals and miniature 5-petal blossoms (`petals-dark.svg` / `petals-light.svg`) with `xMidYMid meet` safe-zone framing, smooth fade-in/out paths, and full `@media (prefers-reduced-motion: reduce)` support.
- **Bespoke Syntax Highlighting & WCAG Contrast** — Custom Prism token palettes verified against both background and composited card surfaces.

## Installation

### Option 1: Antigravity CLI (Recommended)

```bash
git clone https://github.com/humilities/themes.git
agy plugin install ./themes/antigravity/prussian-blossom
```

### Option 2: Manual Copy

Copy this folder (`prussian-blossom/`) into your global Antigravity plugins directory:

- **Windows**: `%USERPROFILE%\.gemini\config\plugins\prussian-blossom`
- **macOS / Linux**: `~/.gemini/config/plugins/prussian-blossom`

### Applying the Theme

1. Open **Settings > Appearance > Preset** (or the **Prussian Blossom** plugin page in **Plugins > Installed**).
2. Select **Prussian Blossom** for Dark and/or Light mode and click **Apply**.
3. Open a new chat (**Home**) or any conversation to enjoy the wallpapers and drifting petals.

## Files

```text
prussian-blossom/
├── plugin.json
├── README.md
├── assets/
│   ├── logo.svg
│   ├── home-dark.webp
│   ├── chat-dark.webp
│   ├── home-light.webp
│   ├── chat-light.webp
│   ├── petals-dark.svg
│   └── petals-light.svg
└── themes/
    ├── prussian-blossom-dark.json
    └── prussian-blossom-light.json
```

## Notes

- All themes include **Strong Contrast** surface overrides (`sidebarStrong`, `cardStrong`, `borderStrong`, `cardBorderStrong`).
- If you modify any files locally, run `agy plugin validate --strict .` inside this directory to verify manifest and asset compliance.
