# Jules Ultraviolet · 紫电像素 — Alternate Theme Design Spec

> **Retro Terminal Soul, Disciplined Reading Sanctuary.**
>
> 本规范独立服务于副线主题 **`Jules Ultraviolet`**，与仓库主推范式 [`DESIGN_LANGUAGE.md`](../../DESIGN_LANGUAGE.md)（**Prussian Blossom · 蓝晒杏花**）严格区分、互不混用。灵感取自 Jules 的深紫罗兰复古像素终端美学，将其提炼为高对比度、耐看、可长时间编码的 Antigravity 双模式主题系统。

---

## 1. 核心美学差异（vs. 主推 Prussian Blossom）

| 维度 | 主推：`Prussian Blossom` | 副线：`Jules Ultraviolet` |
| :--- | :--- | :--- |
| **视觉母题** | 普鲁士蓝晒油画 · 宣纸青花水彩 | 深紫外线 CRT · Bayer 像素抖动终端 |
| **气质关键词** | 古典、温润、留白、手绘呼吸 | 复古、机灵、像素秩序、街机四色 |
| **表面关系** | L2 卡片**亮于** L1 主画布（悬浮素笺） | Dark 下 L2 卡片**深于** L1 主画布（内凹终端窗）；Light 下呈清朗薰衣草纸感 |
| **装饰几何** | 有机杏花枝干 + 慢速落花 | 8×8 Bayer 抖动光晕 + 切角像素框 + ASCII 矩阵 + 波浪分割线 + 8-bit 像素章鱼 |
| **语法灵魂** | 瓷蓝、枝绿、花蕊暖金、印泥红 | 街机四色：品红关键词、电青函数、琥珀字符串、紫罗兰类名 |

---

## 2. 色彩架构与实测对比度（Alpha 合成后）

### 三阶表面与关键边框

| Token | Dark（紫外线终端） | Light（薰衣草实验纸） | 说明 |
| :--- | :---: | :---: | :--- |
| `background` | `#1d0245` | `#f2edf9` | 主画布（避免死黑 `#000` / 纯白 `#fff`） |
| `sidebar` | `#14052e` | `#e7e0f2` | 低一阶稳重侧栏 |
| `card` | `#130826eb` (`92%`) | `#fbf9ffeb` (`92%`) | 轻透承载层，弹窗遮字清晰 |
| `border` | `#6f44b84d` | `#4d288c29` | 细紫罗兰分割线 |
| `cardBorder` | `#8657d98a` | `#6135ad4d` | 像素终端描边 |
| `homeGlow` | `#7f4cd75c` | `#6f3dc71f` | 首页柔和紫晕 |
| `primary` | `#7c47d9` | `#5a29b0` | 主按钮（皇家紫罗兰） |
| `primaryForeground` | `#faf5ff` | `#faf7ff` | 按钮文字 |
| `foreground` | `#f1e9ff` | `#200e3d` | 正文薰衣草白 / 深靛紫墨 |
| `codeForeground` | `#3ee0f5` | `#006987` | 行内代码电青 / 深青墨 |
| `link` | `#22d3ee` | `#006f8f` | 链接青色 |
| `success` | `#35e0b8` | `#0d735d` | 终端薄荷绿 / 深松石绿 |
| `warning` | `#ffc533` | `#8f5f00` | 像素琥珀金 / 焦糖赭金 |
| `error` | `#ff66a8` | `#b51f6a` | 街机珊瑚品红 / 深莓品红 |

### 街机四色 Prism 语法映射

| Syntax Role | Dark | Light | 隐喻来源 |
| :--- | :---: | :---: | :--- |
| `keyword` / `tag` | `#f26ac2` | `#ab1d77` | `Bug Fixing` 品红徽章 |
| `constant` | `#ff78c4` | `#a81d6f` | 高亮布尔 / `null` |
| `function` | `#3ee0f5` | `#006785` | `Version Bump` / `Plans` 电青 |
| `builtin` | `#22d3ee` | `#006f8f` | 终端指令青 |
| `string` / `attrValue` | `#ffd15c` | `#8a5c00` | `Tests` 琥珀金 |
| `number` | `#ffc533` | `#945a00` | 复古光标金 |
| `className` | `#c29cff` | `#5a29b0` | `Fixing Jed's Code` 紫罗兰 |
| `attrName` | `#b896f7` | `#5f2cb8` | 柔和薰衣草紫 |
| `comment` | `#927bc0` | `#69558c` | 提亮版暗紫注释（满足长期编码可读性） |
| `regex` | `#ff9e70` | `#a83823` | 暖橘对比提示 |

### WCAG 对比度基线（`scripts/verify_theme.py` 验证）

| 检查项 | 最低要求 | Dark 实测 | Light 实测 |
| :--- | :---: | :---: | :---: |
| `foreground / background` | `>= 4.5:1` | **`15.56:1`** | **`15.32:1`** |
| `foreground / card` | `>= 4.5:1` | **`16.29:1`** | **`16.73:1`** |
| `foreground / sidebar` | `>= 4.5:1` | **`16.35:1`** | **`13.71:1`** |
| `primaryForeground / primary` | `>= 4.5:1` | **`5.20:1`** | **`8.33:1`** |
| `codeForeground / card` | `>= 3.0:1` | **`12.04:1`** | **`5.91:1`** |
| `link / card` | `>= 3.0:1` | **`10.61:1`** | **`5.43:1`** |
| `success / card` | `>= 3.0:1` | **`11.42:1`** | **`5.50:1`** |
| `warning / card` | `>= 3.0:1` | **`12.13:1`** | **`5.24:1`** |
| `error / card` | `>= 3.0:1` | **`7.05:1`** | **`5.92:1`** |
| `syntax.comment / card` | `>= 3.0:1` | **`5.31:1`** | **`6.08:1`** |

---

## 3. 空间解耦与壁纸规范

- **Home (`1920×1080` WebP, ~61–64 KiB)**：
  - 中央留白走廊承载欢迎语与输入框，顶部点缀低透明 ASCII 半调天幕；
  - 左右双翼为切角像素终端窗，外围包裹 `8×8` Bayer 有序抖动光晕、波浪分割线与圆角四色微徽章；
  - 左下翼静置一只带对话气泡的 8-bit 像素章鱼彩蛋，底部平滑渐隐融入主画布底色；
  - 背景径向渐变叠加 `4×4` 微幅有序抖动，消除暗部 8-bit 色带。
- **Chat (`1920×1080` WebP, ~24 KiB)**：
  - 基于同构图 Home 派生，中央 `~56%` 阅读走廊混合 **`~94%`** 回主画布底色；
  - 下半翼做宽幅柔和压暗，避免任何亮斑或圆晕干扰长文与代码阅读。
- **Logo & 环境动效 SVG**：
  - `logo.svg`：切角像素印章 + 电青→紫罗兰→品红渐变描边 + 8-bit 章鱼徽记，纯 UTF-8 内联安全 SVG。
  - `ambient-dark.svg` / `ambient-light.svg`：`preserveAspectRatio="xMidYMid meet"` 零裁切外侧安全带漂浮像素星点与微章鱼；**默认静止**，仅在 `@media (prefers-reduced-motion: no-preference)` 下启用 `26s–38s` 慢速合成层动画（`transform` + `opacity`），零闪烁。
