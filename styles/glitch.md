[← 回到图鉴首页](../README.md#index) · [English](glitch.en.md)

# 故障 · 后期特效 · Glitch & Post FX

<img src="../assets/styles/glitch.png" alt="故障 · 后期特效" width="420">

> RGB 偏移、扭曲、辉光、像素排序、合成

19 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=glitch#table-sec) · 相近的画风：[着色器 · 迷幻光影](shader.md)、[VHS · 模拟信号](vhs.md)、[扁平 MG 动效](mg.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[postprocessing](https://github.com/pmndrs/postprocessing)** | three.js 后期处理库：辉光、色差、故障、景深等。<br><sub>适合：3D 后期 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>Zlib</sub> | 3.2k | 2026‑12 |
| **[VFX-JS](https://github.com/fand/vfx-js)** | 给网页里的图片、视频、文字加 WebGL 特效：故障、RGB 偏移、扭曲等。<br><sub>适合：网页特效 · MV · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | TypeScript<br><sub>MIT</sub> | 1.2k | 2026‑12 |
| **[pixelsort](https://github.com/satyarth/pixelsort)** | 像素排序故障艺术：按亮度等规则重新排列像素。<br><sub>适合：故障艺术</sub> | Python<br><sub>MIT</sub> | 879 | 2026‑09 |
| **[PixiJS Filters](https://github.com/pixijs/filters)** | PixiJS 社区滤镜合集：故障、辉光、像素化、CRT 等几十种效果。<br><sub>适合：2D 特效 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | TypeScript<br><sub>MIT</sub> | 1.2k | 2026‑12 |
| **[ntsc-rs](https://github.com/ntsc-rs/ntsc-rs)** | 开源 VHS 效果：模拟 NTSC 信号和录像带的色渗、抖动、雪花，可单独用，也是 AE、PR、OFX 插件。<br><sub>适合：VHS 后期 · 也在：[VHS · 模拟信号](../styles/vhs.md)</sub> | Rust<br><sub>见仓库</sub> | 2.8k | 2026‑12 |
| **[Supermosh](https://github.com/supermosh/supermosh.github.io)** | 网页版的视频「融化」工具：让上一个镜头的画面被下一个镜头的动作拖着走，做那种糊掉的故障转场。<br><sub>适合：视频特效 · 转场</sub><br><sub>⚠️ 处理的是你自己的视频和图片，不会凭空生成画面。</sub> | TypeScript<br><sub>GPL-3.0</sub> | 559 | 2026‑12 |

## 其他在更新的工具 · 12

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** | 几乎所有代码出片工具的底层：转码、拼接、滤镜、字幕烧录都能用命令行完成。<br><sub>适合：剪辑合成 · 后期 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ GitHub 上是镜像仓库。</sub> | C（命令行）<br><sub>见仓库</sub> | 70.9k | 2026‑12 |
| **[EffectCraft](https://github.com/storytold/effectcraft)** | 从零写的开源合成软件，思路类似 After Effects：图层、关键帧、表达式、三百多种特效。<br><sub>适合：MG · 后期合成 · 也在：[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 以图形界面为主，表达式部分可以写代码。</sub> | Rust（图形界面）<br><sub>Apache-2.0</sub> | 10.2k | 2026‑12 |
| **[Natron](https://github.com/NatronGitHub/Natron)** | 开源节点式合成软件，可用 Python 脚本控制，做后期合成和特效。<br><sub>适合：后期合成</sub> | C++ / Python<br><sub>GPL-2.0</sub> | 5.9k | 2026‑12 |
| **[ShaderGlass](https://github.com/mausimus/ShaderGlass)** | 在 Windows 桌面上叠加 CRT、像素等复古着色器，录屏就能得到复古画面。<br><sub>适合：复古后期 · 也在：[像素 · 复古](../styles/pixel.md)、[VHS · 模拟信号](../styles/vhs.md)</sub> | C++（Windows）<br><sub>GPL-3.0</sub> | 4.5k | 2026‑12 |
| **[Burn My Windows](https://github.com/Schneegans/Burn-My-Windows)** | 关窗口时让它烧掉、碎成玻璃、化成绿色字符雨，三十来种效果，录屏能当转场。<br><sub>适合：转场素材 · 桌面录屏 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub><br><sub>⚠️ 只支持 Linux 的 GNOME 和 KDE 桌面。</sub> | JavaScript / GLSL<br><sub>GPL-3.0</sub> | 3.1k | 2026‑12 |
| **[Inferno](https://github.com/twostraws/Inferno)** | 给 SwiftUI 用的 Metal 着色器合集：火焰、水波、像素化、光泽扫过等，手机 App 直接可用。<br><sub>适合：App 动效 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | Swift / Metal（iOS）<br><sub>见仓库</sub> | 3k | 2026‑05 |
| **[Hydra](https://github.com/hydra-synth/hydra)** | 浏览器里的实时视频合成器，模仿模拟信号合成器，几行代码就能出反馈、扭曲、色彩迷幻的画面。<br><sub>适合：现场 VJ · MV · 也在：[Live Coding · VJ](../styles/live.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub><br><sub>⚠️ AGPL-3.0：用在对外提供的网络服务里时，需要公开修改后的源码。</sub> | JavaScript<br><sub>AGPL-3.0</sub> | 2.8k | 2026‑04 |
| **[GL Transitions](https://github.com/gl-transitions/gl-transitions)** | 开源 GLSL 转场合集，可以接进 editly 等剪辑工具使用。<br><sub>适合：转场 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub> | GLSL<br><sub>见仓库</sub> | 2.3k | 2026‑12 |
| **[SwiftUI Shaders](https://github.com/krispuckett/SwiftUIShaders)** | 41 个可直接用在 SwiftUI 里的 Metal 着色器：全息箔、万花筒、磁力扭曲等，适合手机 App 动效。<br><sub>适合：App 动效 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | Swift（iOS）<br><sub>MIT</sub> | 359 | 2026‑09 |
| **[VHS Productions](https://github.com/dmitrykurash/vhs-productions)** | 69 种老电视、录像带、显像管滤镜，按真机器的毛病一样样仿的，在网页里叠好就能导出视频。<br><sub>适合：视频特效 · 背景素材 · 也在：[VHS · 模拟信号](../styles/vhs.md)</sub><br><sub>⚠️ 处理的是你自己的视频，不会凭空生成画面。</sub> | TypeScript（WebGL 2）<br><sub>MIT</sub> | 240 | 2026‑12 |
| **[Ditherer](https://github.com/gyng/ditherer)** | 网页里的滤镜台：抖动、限色、故障、VHS、印刷质感随意叠加，参数能跟着音乐动，可导出 GIF 和视频。<br><sub>适合：图片视频滤镜 · VJ · 也在：[抖动 · 1-bit](../styles/dither.md)、[VHS · 模拟信号](../styles/vhs.md)</sub> | TypeScript（WebGL2 / WASM）<br><sub>MIT</sub> | 102 | 2026‑12 |
| **[VhsFx](https://github.com/NullTale/VhsFx)** | Unity URP 的 VHS 后期效果。<br><sub>适合：VHS 后期 · 也在：[VHS · 模拟信号](../styles/vhs.md)</sub> | Unity<br><sub>见仓库</sub> | 90 | 2026‑03 |

## 让 AI 写代码的技能和作品 · 1

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[ff-tracking](https://github.com/mrsarac/ff-tracking)** | 虚拟镜头拍摄 AI 助手的屏幕、追踪每个字形的短片，用 fframes 两遍渲染加 SkSL 着色器，音效也是代码合成。<br><sub>适合：动效短片 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | Rust<br><sub>MIT</sub> | 685 | 2026‑10 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [EffectCraft](https://github.com/storytold/effectcraft) ↔ [Natron](https://github.com/NatronGitHub/Natron)：都是开源合成软件
- [Inferno](https://github.com/twostraws/Inferno) ↔ [SwiftUI Shaders](https://github.com/krispuckett/SwiftUIShaders)：都是 SwiftUI 的 Metal 着色器合集

## 归档

另有 2 个超过一年没更新的，放在[归档](../lists/archive.md)里：[glitch-this](https://github.com/TotallyNotChase/glitch-this)、[ntscqt](https://github.com/JargeZ/ntscqt)。

---

← [粒子 · 流体 · 物理](particle.md) · [画风索引](../README.md#index) · [像素 · 复古](pixel.md) →
