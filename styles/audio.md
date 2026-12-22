[← 回到图鉴首页](../README.md#index) · [English](audio.en.md)

# 音乐可视化 · Music Visualization

<img src="../assets/styles/audio.png" alt="音乐可视化" width="420">

> 频谱、波形、MilkDrop 式随音乐律动

31 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=audio#table-sec) · 相近的画风：[着色器 · 迷幻光影](shader.md)、[Live Coding · VJ](live.md)、[示波器 · 矢量光线](scope.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Butterchurn](https://github.com/jberg/butterchurn)** | WebGL 版 MilkDrop 音乐可视化，自带大量经典迷幻预设。<br><sub>适合：音乐可视化 · MV · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | JavaScript<br><sub>MIT</sub> | 2k | 2026‑04 |
| **[projectM](https://github.com/projectM-visualizer/projectm)** | 开源的 MilkDrop 兼容可视化引擎，可嵌入播放器或做 MV 背景。<br><sub>适合：音乐可视化 · MV · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | C++<br><sub>LGPL-2.1</sub> | 4.7k | 2026‑12 |
| **[CAVA](https://github.com/karlstav/cava)** | 终端里的音频频谱可视化。<br><sub>适合：音乐可视化 · 也在：[ASCII · 终端](../styles/ascii.md)</sub> | C（命令行）<br><sub>MIT</sub> | 6.6k | 2026‑12 |
| **[Astrofox](https://github.com/astrofox-io/astrofox)** | 把音频做成可视化视频的动效软件：频谱、波形、文字、3D 图层可组合导出。<br><sub>适合：音乐可视化 · MV · 也在：[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 以图形界面为主。</sub> | TypeScript（图形界面）<br><sub>MIT</sub> | 2k | 2026‑12 |
| **[audioMotion](https://github.com/hvianna/audioMotion-analyzer)** | 高分辨率实时频谱分析器，柱状、圆形等频谱样式可调。<br><sub>适合：音乐可视化 · 也在：[数据可视化动画](../styles/data.md)</sub><br><sub>⚠️ AGPL-3.0：用在对外提供的网络服务里时，需要公开修改后的源码。</sub> | JavaScript<br><sub>AGPL-3.0</sub> | 987 | 2026‑07 |
| **[wavesurfer.js](https://github.com/katspaugh/wavesurfer.js)** | 网页音频波形绘制与播放，可做波形动画和音频编辑界面。<br><sub>适合：音频波形</sub> | TypeScript<br><sub>BSD-3-Clause</sub> | 10.5k | 2026‑12 |

## 其他在更新的工具 · 23

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[p5.js](https://github.com/processing/p5.js)** | 最流行的创意编程库，在网页上画图、做交互和动画，中文教程也很多。<br><sub>适合：生成艺术 · MV · 也在：[生成艺术 · 几何](../styles/gen.md)、[粒子 · 流体 · 物理](../styles/particle.md)</sub><br><sub>⚠️ 导出视频需要额外步骤（逐帧保存或录屏）。</sub> | JavaScript<br><sub>LGPL-2.1</sub> | 24.6k | 2026‑12 |
| **[openFrameworks](https://github.com/openframeworks/openFrameworks)** | C++ 创意编程框架，性能强，常用于互动装置、舞台视觉和音乐可视化。<br><sub>适合：演出 · 装置 · MV · 也在：[生成艺术 · 几何](../styles/gen.md)、[3D 渲染](../styles/3d.md)</sub> | C++<br><sub>MIT</sub> | 10.5k | 2026‑12 |
| **[nannou](https://github.com/nannou-org/nannou)** | Rust 创意编程框架，带音频和 OSC 模块，适合实时音画作品。<br><sub>适合：生成艺术 · 演出 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | Rust<br><sub>MIT / Apache-2.0</sub> | 6.8k | 2026‑12 |
| **[AMLL](https://github.com/amll-dev/applemusic-like-lyrics)** | 国人开发的类 Apple Music 歌词组件：逐字高亮、弹性滚动、流体背景。<br><sub>适合：歌词 MV · 播放器 · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ AGPL-3.0：用在对外提供的网络服务里时，需要公开修改后的源码。</sub> | React / Vue<br><sub>AGPL-3.0</sub> | 2.3k | 2026‑12 |
| **[MilkDrop 3](https://github.com/milkdrop2077/MilkDrop3)** | MilkDrop 的延续版本，支持任意音源、双预设混合等新功能。<br><sub>适合：音乐可视化 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | C++（Windows）<br><sub>见仓库</sub> | 1.6k | 2026‑09 |
| **[Musializer](https://github.com/tsoding/musializer)** | C 语言写的音乐可视化工具，可以直接渲染输出成视频。<br><sub>适合：音乐可视化 · MV</sub> | C<br><sub>MIT</sub> | 1.5k | 2026‑06 |
| **[Realtime PyAudio FFT](https://github.com/aiXander/Realtime_PyAudio_FFT)** | 实时分析音频并通过 OSC 发给其他程序，拿来驱动随音乐变化的画面。<br><sub>适合：音频分析</sub> | Python<br><sub>MIT</sub> | 1.1k | 2026‑11 |
| **[HaloFlux](https://github.com/Ryder191/haloflux)** | 随节拍律动的科幻光环可视化，纯 Canvas 单个 HTML 文件，没有依赖。<br><sub>适合：音乐可视化 · 也在：[科幻 HUD · 赛博界面](../styles/scifi.md)</sub><br><sub>⚠️ 仅限非商业使用。</sub> | Canvas<br><sub>非商用</sub> | 967 | 2026‑12 |
| **[party-mode](https://github.com/preziotte/party-mode)** | 基于 D3 的实验性音乐可视化，多种几何律动图案。<br><sub>适合：音乐可视化 · 也在：[数据可视化动画](../styles/data.md)</sub> | JavaScript<br><sub>见仓库</sub> | 811 | 2026‑08 |
| **[scope-tui](https://github.com/alemidev/scope-tui)** | 终端里的示波器、矢量示波器和频谱仪，用字符画出波形。<br><sub>适合：终端示波器 · 也在：[示波器 · 矢量光线](../styles/scope.md)、[ASCII · 终端](../styles/ascii.md)</sub> | Rust（命令行）<br><sub>MIT</sub> | 779 | 2026‑12 |
| **[osci-render](https://github.com/jameshball/osci-render)** | 在示波器上画图形的合成器插件：图形变成声音，声音在示波器上又还原成发光的矢量线。<br><sub>适合：示波器音乐 · MV · 也在：[示波器 · 矢量光线](../styles/scope.md)</sub> | C++ / Lua<br><sub>GPL-3.0</sub> | 750 | 2026‑12 |
| **[Waveform for OBS](https://github.com/phandasm/waveform)** | OBS 的音频频谱插件，直播和录屏时实时显示频谱。<br><sub>适合：直播音频可视化</sub> | C++<br><sub>GPL-3.0</sub> | 728 | 2026‑08 |
| **[audioMotion 播放器](https://github.com/hvianna/audioMotion.js)** | 带实时频谱分析的网页音乐播放器，audioMotion-analyzer 的作者出品。<br><sub>适合：音乐可视化</sub><br><sub>⚠️ AGPL-3.0：用在对外提供的网络服务里时，需要公开修改后的源码。</sub> | JavaScript<br><sub>AGPL-3.0</sub> | 649 | 2026‑11 |
| **[modV](https://github.com/vcync/modV)** | 模块化的音乐可视化和 VJ 工具，用 JavaScript 和着色器写模块。<br><sub>适合：VJ · 音乐可视化 · 也在：[Live Coding · VJ](../styles/live.md)</sub> | JavaScript<br><sub>MIT</sub> | 498 | 2026‑02 |
| **[Open Cubic Player](https://github.com/mywave82/opencubicplayer)** | 老牌 DOS 播放器的 Unix 版，播放 MOD、S3M 等 tracker 音乐，附带复古可视化。<br><sub>适合：复古音乐可视化 · 也在：[Demoscene 演示场景](../styles/demoscene.md)、[ASCII · 终端](../styles/ascii.md)</sub> | C<br><sub>GPL-2.0</sub> | 458 | 2026‑08 |
| **[Infinite](https://github.com/n1m21n/Infinite)** | 开源视听工作站：画面、音乐和代码连在同一张节点图上，GPU 合成、程序化 3D 和合成器可以互相调制。<br><sub>适合：视听现场 · MV · 也在：[Live Coding · VJ](../styles/live.md)、[3D 渲染](../styles/3d.md)</sub> | C++ / 节点连线<br><sub>见仓库</sub> | 369 | 2026‑12 |
| **[Toaster](https://github.com/StopBanning/toaster)** | 电脑放什么歌，它就边听边写成会亮的代码，后面配多米诺、星球这些跟着鼓点动的画面。<br><sub>适合：音乐可视化 · 现场 · 也在：[Live Coding · VJ](../styles/live.md)</sub><br><sub>⚠️ 地球和 backrooms 两个背景是下载的现成视频，其他场景由代码画。</sub> | JavaScript<br><sub>MIT</sub> | 339 | 2026‑12 |
| **[Geiss](https://github.com/geissomatik/geiss)** | Winamp 年代的经典迷幻可视化，颜色跟着音乐流动扭曲，现在能看源码自己编译。<br><sub>适合：音乐可视化 · 屏保 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub><br><sub>⚠️ 只支持 Windows。</sub> | C++<br><sub>BSD-3-Clause</sub> | 284 | 2026‑10 |
| **[Remotion 音频图模板](https://github.com/remotion-dev/template-audiogram)** | Remotion 官方模板：把播客音频做成带波形和字幕的短视频。<br><sub>适合：短视频 · 播客 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ 授权条款同 Remotion。</sub> | React / TS<br><sub>Remotion 许可</sub> | 283 | 2026‑11 |
| **[Radiance](https://github.com/zbanks/radiance)** | 给 VJ 用的视频艺术软件：节拍检测、着色器效果链、GIF 和视频素材混合。<br><sub>适合：VJ · 也在：[Live Coding · VJ](../styles/live.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | C++<br><sub>见仓库</sub> | 249 | 2026‑04 |
| **[AI Visualizer](https://github.com/jaredrhod/ai-visualizer)** | 四个全屏科幻画面：会通电的电路板、粒子光球、数字雨人脸和星座大脑，跟着语音律动，有演示模式可以直接看。<br><sub>适合：语音可视化 · 直播画面 · 也在：[科幻 HUD · 赛博界面](../styles/scifi.md)</sub><br><sub>⚠️ AGPL-3.0。数字雨里的人脸默认是作者的 AI 肖像图，可以换掉，其余都是 canvas 画的。</sub> | HTML / Canvas<br><sub>AGPL-3.0</sub> | 131 | 2026‑08 |
| **[Oscillody](https://github.com/Akosmo/Oscillody)** | 示波器风格的音频可视化软件：最多导入 4 条分轨，实时画出波形，调好样式后直接导出视频。<br><sub>适合：示波器波形 · 音乐可视化 · 也在：[示波器 · 矢量光线](../styles/scope.md)</sub> | GDScript（Godot）<br><sub>GPL-3.0</sub> | 57 | 2026‑12 |
| **[LSaO Visualizer](https://github.com/aaronfbianchi/LSaO-visualizer)** | 把一首歌导出成黑底白线的可视化视频：XY 示波器、矢量示波器、波形、克拉尼图形等十多种，适合再进剪辑软件叠加。<br><sub>适合：音乐可视化 · 视频素材 · 也在：[示波器 · 矢量光线](../styles/scope.md)</sub> | Python<br><sub>GPL-3.0</sub> | 29 | 2026‑11 |

## 让 AI 写代码的技能和作品 · 2

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Opus Video Skills](https://github.com/tuzhechen2005/opus-video-skills)** | 给 Claude Opus 用的做视频技能，每一帧画面和每一个音符都用代码生成。<br><sub>适合：短片 · MV · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | JavaScript<br><sub>见仓库</sub> | 652 | 2026‑11 |
| **[Motion Graphics MV (No Image)](https://github.com/makevoid/motion-graphics-music-video-skill-noimage)** | 给它一首歌，做成大字和图形踩着节拍走的 MV，用 Mac 自带的图形库画。<br><sub>适合：MV · 也在：[动态文字 · 歌词](../styles/type.md)、[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 只支持 macOS；可选的 fal 只用来做音频。</sub> | Swift / Ruby<br><sub>MIT</sub> | 59 | 2026‑11 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [nannou](https://github.com/nannou-org/nannou) ↔ [openFrameworks](https://github.com/openframeworks/openFrameworks)：创意编程框架：Rust 版和 C++ 版
- [Butterchurn](https://github.com/jberg/butterchurn) ↔ [projectM](https://github.com/projectM-visualizer/projectm)：都兼容 MilkDrop 预设；Butterchurn 跑在浏览器里
- [MilkDrop 3](https://github.com/milkdrop2077/MilkDrop3) ↔ [projectM](https://github.com/projectM-visualizer/projectm)：MilkDrop 原版的延续
- [osci-render](https://github.com/jameshball/osci-render) ↔ [scope-tui](https://github.com/alemidev/scope-tui)：都和示波器画面有关；osci-render 负责画，scope-tui 负责看
- [Oscillody](https://github.com/Akosmo/Oscillody) ↔ [osci-render](https://github.com/jameshball/osci-render)：同样做示波器风格的音频画面

## 归档

另有 2 个超过一年没更新的，放在[归档](../lists/archive.md)里：[Meyda](https://github.com/meyda/meyda)、[Fractal Sound Explorer](https://github.com/HackerPoet/FractalSoundExplorer)。

---

← [Live Coding · VJ](live.md) · [画风索引](../README.md#index) · [3D 渲染](3d.md) →
