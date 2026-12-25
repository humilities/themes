# themes

A personal collection of crafted UI and editor themes across **Antigravity**, **Typora 2.0**, and future apps.

> **Flagship Design System**: The **Prussian Blossom** design language paradigm is documented in **[`DESIGN_LANGUAGE.md`](./DESIGN_LANGUAGE.md)** — *"Painted Atmosphere, Living Restraint."*

## Antigravity

### Flagship · [Prussian Blossom](./antigravity/prussian-blossom/)

Paired **Dark & Light** UI theme plugin inspired by Prussian-blue Almond Blossom cyanotype art and blue-and-white porcelain watercolor washes on warm archival rice paper. Includes widescreen `16:9` Home wallpapers, calm center-vignetted Chat wallpapers, zero-clip drifting SVG petals, bespoke Prism syntax highlighting, and WCAG-verified palettes.

| Dark Mode (Night Cyanotype) | Light Mode (Porcelain on Rice Paper) |
| :---: | :---: |
| ![Prussian Blossom Dark Preview](docs/previews/antigravity-prussian-blossom-dark.jpg) | ![Prussian Blossom Light Preview](docs/previews/antigravity-prussian-blossom-light.jpg) |

```bash
git clone https://github.com/humilities/themes.git
agy plugin install ./themes/antigravity/prussian-blossom
```

### Alternate Series · [Jules Ultraviolet](./antigravity/jules-ultraviolet/)

Standalone **Dark & Light** retro pixel-terminal theme kept visually and structurally distinct from **Prussian Blossom** (own spec in [`antigravity/jules-ultraviolet/DESIGN.md`](./antigravity/jules-ultraviolet/DESIGN.md)). Inspired by the deep ultraviolet aesthetic of **Jules**, featuring `8×8` Bayer-dithered pixel borders, subtle ASCII matrix canopies, wavy dividers, an 8-bit octopus badge, and arcade-calibrated syntax highlighting.

| Dark Mode (Ultraviolet Terminal) | Light Mode (Lavender Lab Paper) |
| :---: | :---: |
| ![Jules Ultraviolet Dark Preview](docs/previews/antigravity-jules-ultraviolet-dark.jpg) | ![Jules Ultraviolet Light Preview](docs/previews/antigravity-jules-ultraviolet-light.jpg) |

```bash
agy plugin install ./themes/antigravity/jules-ultraviolet
```

---

## Typora 2.0

Custom `theme.toml` + `theme.css` themes with bundled variable fonts and interactive theme variants. See [`typora/README.md`](./typora/README.md) for full details.

| Theme | Version | Style | Variants |
| :--- | :---: | :--- | :--- |
| **[Prism Glass](./typora/prism-glass/)** | `2.0.0` | Restrained frosted glass frame around a calm reading sheet (`Inter` + `JetBrains Mono`) | Window Tint (`Frost` / `Dusk` / `Mist`), Sidebar (`Open` / `Framed`) |
| **[Newsprint Editorial](./typora/newsprint-editorial/)** | `1.0.0` | Modern editorial serif typography for light & warm-lamplight dark reading (`PT Serif` + `Noto Serif SC` + `JetBrains Mono`) | Column Width (`840px` / `720px` / `1040px`), Paper Tone (`Newsprint` / `Warm Ivory` / `Vintage Sepia`) |

```powershell
# Windows: copy Typora 2.0 themes into your user config directory
Copy-Item -Recurse .\typora\prism-glass, .\typora\newsprint-editorial "$env:USERPROFILE\.config\Typora\Themes\"
```

```bash
# macOS / Linux
cp -r ./typora/prism-glass ./typora/newsprint-editorial ~/.config/Typora/Themes/
```

---

## Repository Structure

```text
themes/
├── antigravity/
│   ├── prussian-blossom/       # [Flagship] Antigravity UI theme plugin (Dark & Light)
│   └── jules-ultraviolet/      # [Alternate] Retro ultraviolet pixel-terminal plugin + DESIGN.md
├── typora/
│   ├── prism-glass/            # Typora 2.0 theme (auto light/dark)
│   └── newsprint-editorial/    # Typora 2.0 theme (auto light/dark)
├── docs/
│   └── previews/               # App screenshots & rendered theme previews
├── scripts/
│   └── verify_theme.py         # Strict manifest, SVG safety, and WCAG contrast checker
├── .gitignore
├── DESIGN_LANGUAGE.md          # Flagship Prussian Blossom design language specification
├── LICENSE
└── README.md
```

## License

Theme configurations, stylesheets, and SVG assets are released under the [MIT License](./LICENSE).
Bundled open-source fonts (**Inter**, **PT Serif**, **Noto Serif SC**, **JetBrains Mono**) retain their respective OFL licenses.
