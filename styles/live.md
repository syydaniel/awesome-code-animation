[← 回到图鉴首页](../README.md#index) · [English](live.en.md)

# Live Coding · VJ

<img src="../assets/styles/live.png" alt="Live Coding · VJ" width="420">

> 现场写代码出画面，视频合成器质感

19 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=live#table-sec) · 相近的画风：[着色器 · 迷幻光影](shader.md)、[3D 渲染](3d.md)、[音乐可视化](audio.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Hydra](https://github.com/hydra-synth/hydra)** | 浏览器里的实时视频合成器，模仿模拟信号合成器，几行代码就能出反馈、扭曲、色彩迷幻的画面。<br><sub>适合：现场 VJ · MV · 也在：[故障 · 后期特效](../styles/glitch.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub><br><sub>⚠️ AGPL-3.0：用在对外提供的网络服务里时，需要公开修改后的源码。</sub> | JavaScript<br><sub>AGPL-3.0</sub> | 2.8k | 2026‑04 |
| **[TiXL](https://github.com/tixl3d/tixl)** | 原 Tooll3，开源实时动态图形软件，节点加时间轴，常用于音乐视频和现场演出。<br><sub>适合：MV · 现场演出 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[3D 渲染](../styles/3d.md)</sub> | 节点连线 / C#<br><sub>MIT</sub> | 5.3k | 2026‑12 |
| **[cables](https://github.com/cables-gl/cables)** | 节点式可视化编程平台，在浏览器里连线做实时 WebGL 画面，常用于 MV 和演出视觉。<br><sub>适合：MV · 现场演出 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[3D 渲染](../styles/3d.md)</sub> | 节点连线 / JS<br><sub>见仓库</sub> | 583 | 2026‑12 |
| **[ossia score](https://github.com/ossia/score)** | 多媒体时间线编排工具，可同步音频、视频、灯光和着色器。<br><sub>适合：演出 · 装置</sub> | C++（图形界面）<br><sub>见仓库</sub> | 2.1k | 2026‑12 |
| **[GLSL Sandbox](https://github.com/mrdoob/glsl-sandbox)** | three.js 作者做的着色器编辑器和作品画廊，打开就能改代码看效果。<br><sub>适合：着色器画廊 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | JavaScript<br><sub>MIT</sub> | 1.7k | 2026‑08 |

## 其他在更新的工具 · 14

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[TIC-80](https://github.com/nesbox/TIC-80)** | 幻想主机（240×136 像素、16 色），demoscene 小体积作品和直播 Byte Jam 常用。<br><sub>适合：像素动画 · 现场 · 也在：[像素 · 复古](../styles/pixel.md)、[Demoscene 演示场景](../styles/demoscene.md)</sub> | Lua / JS 等<br><sub>MIT</sub> | 6.2k | 2026‑12 |
| **[twigl](https://github.com/doxas/twigl)** | 极简 GLSL 在线编辑器，日本「推特 GLSL」圈常用，可以导出 GIF 和视频。<br><sub>适合：短片 · GIF · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | GLSL<br><sub>MIT</sub> | 1.1k | 2026‑03 |
| **[shadplay](https://github.com/alphastrata/shadplay)** | 实时 WGSL 着色器可视化工具，边写边看，学着色器很方便。<br><sub>适合：着色器练习 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | Rust / WGSL<br><sub>MIT</sub> | 735 | 2026‑10 |
| **[Fabric](https://github.com/Fabric-Project/Fabric)** | 继承 Quartz Composer 思路的节点式创意编程工具，用 Metal 渲染 3D、图像特效和音频反应场景。<br><sub>适合：实时视觉 · 节点创作 · 也在：[3D 渲染](../styles/3d.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub><br><sub>⚠️ 只支持 macOS 15 及以上。</sub> | Swift（Metal）<br><sub>BSD-3-Clause</sub> | 617 | 2026‑12 |
| **[Mosaic](https://github.com/d3cod3/Mosaic)** | 基于 openFrameworks 的可视化连线创意编程平台，节点、代码、音频都能接。<br><sub>适合：节点式创意编程 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | C++<br><sub>GPL-3.0</sub> | 521 | 2026‑11 |
| **[modV](https://github.com/vcync/modV)** | 模块化的音乐可视化和 VJ 工具，用 JavaScript 和着色器写模块。<br><sub>适合：VJ · 音乐可视化 · 也在：[音乐可视化](../styles/audio.md)</sub> | JavaScript<br><sub>MIT</sub> | 498 | 2026‑02 |
| **[Rocket（音画同步工具）](https://github.com/rocket/rocket)** | demo 圈常用的音画同步工具：在像 tracker 一样的表格里打关键帧，镜头、颜色和特效就跟着音乐走。<br><sub>适合：音画同步 · 也在：[Demoscene 演示场景](../styles/demoscene.md)</sub><br><sub>⚠️ 只管时间轴和参数，画面要自己写。</sub> | C++ / C / JavaScript<br><sub>Zlib</sub> | 395 | 2026‑11 |
| **[Infinite](https://github.com/n1m21n/Infinite)** | 开源视听工作站：画面、音乐和代码连在同一张节点图上，GPU 合成、程序化 3D 和合成器可以互相调制。<br><sub>适合：视听现场 · MV · 也在：[音乐可视化](../styles/audio.md)、[3D 渲染](../styles/3d.md)</sub> | C++ / 节点连线<br><sub>见仓库</sub> | 369 | 2026‑12 |
| **[RayTK](https://github.com/t3kt/raytk)** | TouchDesigner 的光线步进着色器工具包，用节点搭 SDF 场景。<br><sub>适合：光线步进 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 需要 TouchDesigner（商业软件，有免费版）。</sub> | TouchDesigner<br><sub>见仓库</sub> | 362 | 2026‑02 |
| **[LiveCodeLab](https://github.com/davidedc/livecodelab)** | 在网页里边打字边出 3D 画面和声音，敲个 box 就冒出方块，小孩也能玩。<br><sub>适合：现场演出 · 入门 · 也在：[3D 渲染](../styles/3d.md)</sub> | CoffeeScript<br><sub>MIT</sub> | 348 | 2026‑12 |
| **[Toaster](https://github.com/StopBanning/toaster)** | 电脑放什么歌，它就边听边写成会亮的代码，后面配多米诺、星球这些跟着鼓点动的画面。<br><sub>适合：音乐可视化 · 现场 · 也在：[音乐可视化](../styles/audio.md)</sub><br><sub>⚠️ 地球和 backrooms 两个背景是下载的现成视频，其他场景由代码画。</sub> | JavaScript<br><sub>MIT</sub> | 339 | 2026‑12 |
| **[Radiance](https://github.com/zbanks/radiance)** | 给 VJ 用的视频艺术软件：节拍检测、着色器效果链、GIF 和视频素材混合。<br><sub>适合：VJ · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[音乐可视化](../styles/audio.md)</sub> | C++<br><sub>见仓库</sub> | 249 | 2026‑04 |
| **[Patchies](https://github.com/heypoom/patchies)** | 网页里的创意编程连线工具：把 p5.js、Hydra、GLSL、three.js 等小程序像模块一样连起来，做声画联动。<br><sub>适合：现场编程 · 创意编程 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub><br><sub>⚠️ AGPL-3.0 许可。</sub> | TypeScript / 网页<br><sub>AGPL-3.0</sub> | 218 | 2026‑11 |
| **[Bytebeat Composer](https://github.com/SthephanShinkufag/bytebeat-composer)** | 写一行公式就能出一段音乐，波形跟着画在屏幕上，有描点、连线、频谱几种画法，还带一大库现成曲子。<br><sub>适合：音乐可视化 · 现场演出 · 也在：[示波器 · 矢量光线](../styles/scope.md)</sub> | JavaScript<br><sub>MIT</sub> | 162 | 2026‑11 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [Hydra](https://github.com/hydra-synth/hydra) ↔ [cables](https://github.com/cables-gl/cables)：都做实时视觉；Hydra 写代码，cables 连节点
- [TiXL](https://github.com/tixl3d/tixl) ↔ [cables](https://github.com/cables-gl/cables)：节点式实时动态图形，TiXL 偏桌面端
- [Infinite](https://github.com/n1m21n/Infinite) ↔ [TiXL](https://github.com/tixl3d/tixl)：同样是节点式实时视听创作工具

## 归档

另有 1 个超过一年没更新的，放在[归档](../lists/archive.md)里：[Bonzomatic](https://github.com/Gargaj/Bonzomatic)。

---

← [着色器 · 迷幻光影](shader.md) · [画风索引](../README.md#index) · [音乐可视化](audio.md) →
