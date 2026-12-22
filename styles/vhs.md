[← 回到图鉴首页](../README.md#index) · [English](vhs.en.md)

# VHS · 模拟信号

<img src="../assets/styles/vhs.png" alt="VHS · 模拟信号" width="420">

> 录像带色渗、信号抖动、扫描线和老电视质感

13 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=vhs#table-sec) · 相近的画风：[像素 · 复古](pixel.md)、[故障 · 后期特效](glitch.md)、[着色器 · 迷幻光影](shader.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[ntsc-rs](https://github.com/ntsc-rs/ntsc-rs)** | 开源 VHS 效果：模拟 NTSC 信号和录像带的色渗、抖动、雪花，可单独用，也是 AE、PR、OFX 插件。<br><sub>适合：VHS 后期 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub> | Rust<br><sub>见仓库</sub> | 2.8k | 2026‑12 |
| **[NTSC-CRT](https://github.com/LMP88959/NTSC-CRT)** | 只用整数运算的 NTSC 编解码模拟，能还原 NES 等老主机在电视上的画面。<br><sub>适合：CRT 模拟 · 也在：[像素 · 复古](../styles/pixel.md)</sub> | C<br><sub>见仓库</sub> | 587 | 2026‑07 |
| **[WebGL CRT Shader](https://github.com/gingerbeardman/webgl-crt-shader)** | 可调参数的网页 CRT 着色器：扫描线、屏幕弯曲、荧光残影。<br><sub>适合：CRT 后期 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | WebGL<br><sub>MIT</sub> | 186 | 2026‑01 |
| **[ShaderGlass](https://github.com/mausimus/ShaderGlass)** | 在 Windows 桌面上叠加 CRT、像素等复古着色器，录屏就能得到复古画面。<br><sub>适合：复古后期 · 也在：[像素 · 复古](../styles/pixel.md)、[故障 · 后期特效](../styles/glitch.md)</sub> | C++（Windows）<br><sub>GPL-3.0</sub> | 4.5k | 2026‑12 |

## 其他在更新的工具 · 9

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[cool-retro-term](https://github.com/Swordfish90/cool-retro-term)** | 模仿老式 CRT 显示器的终端：扫描线、辉光、屏幕弯曲，录屏就是复古画面。<br><sub>适合：复古终端 · 也在：[ASCII · 终端](../styles/ascii.md)、[像素 · 复古](../styles/pixel.md)</sub> | QML / C++<br><sub>GPL-3.0</sub> | 26.6k | 2026‑05 |
| **[libretro GLSL Shaders](https://github.com/libretro/glsl-shaders)** | RetroArch 的着色器合集：CRT 扫描线、像素放大等复古显示效果。<br><sub>适合：复古后期 · 也在：[像素 · 复古](../styles/pixel.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | GLSL<br><sub>见仓库</sub> | 1.3k | 2026‑12 |
| **[NTSCRT](https://github.com/finnmckenty/NTSCRT)** | macOS 上的复古电视 / VHS 图片工具：ntsc-rs 信号模拟加 RetroArch CRT 着色器。<br><sub>适合：老电视画面</sub> | Swift（macOS）<br><sub>GPL-3.0</sub> | 924 | 2026‑12 |
| **[GodotRetro](https://github.com/ahopness/GodotRetro)** | Godot 的复古后期效果包：CRT、VHS、抖动、像素化。<br><sub>适合：复古后期 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[像素 · 复古](../styles/pixel.md)</sub> | Godot Shader<br><sub>见仓库</sub> | 831 | 2026‑07 |
| **[Retro Crisis 着色器](https://github.com/RetroCrisis/Retro-Crisis-GDV-NTSC)** | RetroArch 的 CRT 着色器预设合集，基于 Guest Advanced NTSC，复刻各种老电视的画面。<br><sub>适合：CRT 后期 · 也在：[像素 · 复古](../styles/pixel.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | Slang Shader<br><sub>GPL-3.0</sub> | 487 | 2026‑09 |
| **[VHS Productions](https://github.com/dmitrykurash/vhs-productions)** | 69 种老电视、录像带、显像管滤镜，按真机器的毛病一样样仿的，在网页里叠好就能导出视频。<br><sub>适合：视频特效 · 背景素材 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub><br><sub>⚠️ 处理的是你自己的视频，不会凭空生成画面。</sub> | TypeScript（WebGL 2）<br><sub>MIT</sub> | 221 | 2026‑12 |
| **[NTSCplayer](https://github.com/ferropop/NTSCplayer)** | 播放视频时实时加上 NTSC / VHS 质感的媒体播放器。<br><sub>适合：复古播放器</sub> | C++<br><sub>见仓库</sub> | 145 | 2026‑10 |
| **[Ditherer](https://github.com/gyng/ditherer)** | 网页里的滤镜台：抖动、限色、故障、VHS、印刷质感随意叠加，参数能跟着音乐动，可导出 GIF 和视频。<br><sub>适合：图片视频滤镜 · VJ · 也在：[抖动 · 1-bit](../styles/dither.md)、[故障 · 后期特效](../styles/glitch.md)</sub> | TypeScript（WebGL2 / WASM）<br><sub>MIT</sub> | 102 | 2026‑10 |
| **[VhsFx](https://github.com/NullTale/VhsFx)** | Unity URP 的 VHS 后期效果。<br><sub>适合：VHS 后期 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub> | Unity<br><sub>见仓库</sub> | 90 | 2026‑03 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [cool-retro-term](https://github.com/Swordfish90/cool-retro-term) ↔ [ShaderGlass](https://github.com/mausimus/ShaderGlass)：都能做出 CRT 显示器质感
- [Retro Crisis 着色器](https://github.com/RetroCrisis/Retro-Crisis-GDV-NTSC) ↔ [libretro GLSL Shaders](https://github.com/libretro/glsl-shaders)：都是 RetroArch 的复古着色器
- [WebGL CRT Shader](https://github.com/gingerbeardman/webgl-crt-shader) ↔ [cool-retro-term](https://github.com/Swordfish90/cool-retro-term)：都做 CRT 显示器质感

## 归档

另有 2 个超过一年没更新的，放在[归档](../lists/archive.md)里：[ntscqt](https://github.com/JargeZ/ntscqt)、[VHSEffect](https://github.com/zulubo/VHSEffect)。

---

← [流场 · 风场](flow.md) · [画风索引](../README.md#index) · [折纸 · 纸艺](origami.md) →
