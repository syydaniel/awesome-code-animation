[← 回到图鉴首页](../README.md#index) · [English](math.en.md)

# 数学讲解风 · Math Explainer

<img src="../assets/styles/math.png" alt="数学讲解风" width="420">

> 公式、坐标系、几何变换，3B1B 式的蓝黑画面

23 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=math#table-sec) · 相近的画风：[代码演示风](code.md)、[数据可视化动画](data.md)、[分形 · 混沌 · 数学艺术](fractal.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Manim 社区版](https://github.com/ManimCommunity/manim)** | Manim 社区维护版，文档和教程最全，B 站大量数学、物理、算法科普视频用它制作。<br><sub>适合：讲解视频 · 也在：[数据可视化动画](../styles/data.md)、[代码演示风](../styles/code.md)</sub> | Python<br><sub>MIT</sub> | 45.1k | 2026‑12 |
| **[Manim (3b1b)](https://github.com/3b1b/manim)** | 3Blue1Brown 本人做视频用的数学动画引擎（ManimGL），公式、坐标系、图形变换，经典蓝黑讲解画风。<br><sub>适合：讲解视频 · 也在：[数据可视化动画](../styles/data.md)</sub><br><sub>⚠️ 文档较少，新手建议先用社区版。</sub> | Python<br><sub>MIT</sub> | 98.2k | 2026‑09 |
| **[Motion Canvas](https://github.com/motion-canvas/motion-canvas)** | 用 TypeScript 生成器函数写动画，带时间轴编辑器，可以对着音频卡点，很适合讲解视频和代码演示。<br><sub>适合：讲解视频 · MV · 也在：[扁平 MG 动效](../styles/mg.md)、[代码演示风](../styles/code.md)</sub> | TypeScript<br><sub>MIT</sub> | 21.8k | 2026‑07 |
| **[Mafs](https://github.com/stevenpetryk/mafs)** | React 数学交互组件：坐标系、函数图像、向量，能做可拖动的数学讲解动画。<br><sub>适合：数学交互</sub> | React<br><sub>MIT</sub> | 3.5k | 2026‑11 |
| **[Code2Video](https://github.com/showlab/Code2Video)** | 学术项目：让大模型编写 Manim 代码，自动生成教学讲解视频，画面全部由代码渲染。<br><sub>适合：讲解视频</sub> | Python<br><sub>MIT</sub> | 2.7k | 2026‑11 |

## 其他在更新的工具 · 11

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[pywonderland](https://github.com/neozhaoliang/pywonderland)** | 国人作品：用 Python 画数学之美，分形、镶嵌、反应扩散、迷宫生成动画都有。<br><sub>适合：数学艺术 · 也在：[分形 · 混沌 · 数学艺术](../styles/fractal.md)</sub> | Python<br><sub>MIT</sub> | 4.2k | 2026‑12 |
| **[ManimGX](https://github.com/academa-labs/manimgx)** | 沿用 Manim CE 写法的动画引擎，底层换成 Rust 和 wgpu，数学和 3D 场景渲染更快，也能在浏览器里跑。<br><sub>适合：数学动画 · 3D 讲解 · 也在：[3D 渲染](../styles/3d.md)</sub> | Python / Rust（wgpu）<br><sub>MIT</sub> | 3.2k | 2026‑12 |
| **[FieldPlay](https://github.com/anvaka/fieldplay)** | 写一个向量场公式，成千上万的粒子就沿着它流动，画面像流动的丝线。<br><sub>适合：矢量场动画 · 也在：[流场 · 风场](../styles/flow.md)</sub> | JavaScript / GLSL<br><sub>MIT</sub> | 1.3k | 2026‑11 |
| **[Manim Slides](https://github.com/jeertmans/manim-slides)** | 把 Manim 动画做成可以逐页播放的演示幻灯片，也能导出成网页。<br><sub>适合：讲解视频 · 演讲 · 也在：[代码演示风](../styles/code.md)</sub> | Python<br><sub>MIT</sub> | 1k | 2026‑12 |
| **[ranim](https://github.com/AzurIce/ranim)** | 受 Manim 启发、用 Rust 写的动画引擎。<br><sub>适合：讲解视频</sub> | Rust<br><sub>MIT</sub> | 672 | 2026‑12 |
| **[manim-web](https://github.com/maloyan/manim-web)** | 3Blue1Brown Manim 的 TypeScript 移植，在浏览器 canvas 里渲染，另带分子、化学和地图模块。<br><sub>适合：数学动画 · 网页 · 也在：[数据可视化动画](../styles/data.md)</sub> | TypeScript<br><sub>MIT</sub> | 539 | 2026‑11 |
| **[manim-physics](https://github.com/Matheart/manim-physics)** | Manim 的物理模拟扩展：刚体、电磁场、波动、单摆等物理动画。<br><sub>适合：讲解视频 · 也在：[粒子 · 流体 · 物理](../styles/particle.md)</sub> | Python<br><sub>MIT</sub> | 416 | 2026‑10 |
| **[manim-voiceover](https://github.com/ManimCommunity/manim-voiceover)** | 给 Manim 动画加配音，按语音时间自动对齐动画节奏。<br><sub>适合：讲解视频</sub> | Python<br><sub>MIT</sub> | 337 | 2026‑06 |
| **[Fractal Garden](https://github.com/trebeljahr/fractal-garden)** | 浏览器里的 62 种分形：缩放曼德博集合、穿越门格海绵、自己写 L 系统，每种都附构造讲解。<br><sub>适合：分形 · 数学艺术 · 也在：[分形 · 混沌 · 数学艺术](../styles/fractal.md)</sub> | TypeScript<br><sub>MIT</sub> | 169 | 2026‑11 |
| **[spectrometry.mp4](https://github.com/ec175/spectrometry_public)** | 一个科普视频号的全套画面代码：风洞、电场线、示波器、分子轨道，每个都能单独跑出一段视频。<br><sub>适合：科普短片 · 学习 · 也在：[示波器 · 矢量光线](../styles/scope.md)、[流场 · 风场](../styles/flow.md)</sub> | Python<br><sub>MIT</sub> | 62 | 2026‑11 |
| **[Fractalshades](https://github.com/GBillotey/Fractalshades)** | 用 Python 脚本做分形深度放大，能放大到 10 的 2000 次方以上，自带推进和平移镜头的影片接口。<br><sub>适合：分形放大影片 · 也在：[分形 · 混沌 · 数学艺术](../styles/fractal.md)</sub> | Python<br><sub>MIT</sub> | 38 | 2026‑08 |

## 让 AI 写代码的技能和作品 · 7

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim)** | 多个 AI 智能体把数学或物理概念拆成分镜，写出 Manim 代码，再看渲染结果反复修改，能做十分钟级的讲解片。<br><sub>适合：数学讲解 · 科普短片 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 新加的 Studio 流程用 Blender EEVEE 渲染 3D 镜头；原来的主流程只用 Manim。</sub> | Python（Manim）<br><sub>MIT</sub> | 3.5k | 2026‑12 |
| **[Animate](https://github.com/cth9191/animate)** | Claude Code 技能：用单个 canvas 程序化绘制短动画，内置剪纸、排线墨水、Riso 印刷、速写本、数学、像素、等距 7 种画风。<br><sub>适合：讲解视频 · 短片 · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)、[像素 · 复古](../styles/pixel.md)、[Riso · 剪纸拼贴](../styles/riso.md)</sub> | JavaScript / Canvas<br><sub>MIT</sub> | 3.2k | 2026‑10 |
| **[Manim Agent Skills](https://github.com/adithya-s-k/manim_skill)** | 做 3Blue1Brown 风格动画的 Manim 技能和最佳实践。<br><sub>适合：讲解视频</sub> | Python / 技能<br><sub>MIT</sub> | 1.5k | 2026‑01 |
| **[Generative Manim](https://github.com/marcelo-earth/generative-manim)** | 用自然语言描述，由大模型写出 Manim 代码并渲染成动画。<br><sub>适合：讲解视频</sub> | Python<br><sub>Apache-2.0</sub> | 955 | 2026‑12 |
| **[ManimCat](https://github.com/Wing900/ManimCat)** | 国人作品：用一句话描述，由 AI 写 Manim 代码生成数学动画，支持 LaTeX，渲染出错会自动修代码。<br><sub>适合：数学讲解视频</sub><br><sub>⚠️ AGPL-3.0：用在对外提供的网络服务里时，需要公开修改后的源码。</sub> | TypeScript / Python<br><sub>AGPL-3.0</sub> | 527 | 2026‑12 |
| **[MathLens](https://github.com/shuyicc/MathLens)** | 国人作品：粘贴一道数学题，自动分析、写配音稿、生成带配音的 Manim 讲解视频。<br><sub>适合：数学讲解视频</sub> | Python<br><sub>见仓库</sub> | 362 | 2026‑03 |
| **[manim-skill](https://github.com/Yusuke710/manim-skill)** | 教 AI 助手写 Manim 动画的 SKILL.md。<br><sub>适合：讲解视频</sub> | 技能<br><sub>MIT</sub> | 254 | 2026‑10 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [Motion Canvas](https://github.com/motion-canvas/motion-canvas) ↔ [Manim 社区版](https://github.com/ManimCommunity/manim)：都适合讲解动画；Motion Canvas 用 TypeScript、带时间轴编辑器
- [ranim](https://github.com/AzurIce/ranim) ↔ [Manim 社区版](https://github.com/ManimCommunity/manim)：受 Manim 启发的 Rust 动画引擎
- [ManimCat](https://github.com/Wing900/ManimCat) ↔ [Generative Manim](https://github.com/marcelo-earth/generative-manim)：都是一句话让 AI 写 Manim 动画
- [ManimGX](https://github.com/academa-labs/manimgx) ↔ [Manim 社区版](https://github.com/ManimCommunity/manim)：沿用 Manim CE 的 API，底层换成 Rust 和 wgpu
- [manim-web](https://github.com/maloyan/manim-web) ↔ [Manim (3b1b)](https://github.com/3b1b/manim)：Manim 的 TypeScript 移植，不用装 Python

## 归档

另有 4 个超过一年没更新的，放在[归档](../lists/archive.md)里：[Lenia](https://github.com/Chakazul/Lenia)、[ManimML](https://github.com/helblazer811/ManimML)、[Reanimate](https://github.com/reanimate/reanimate)、[MathBox](https://github.com/unconed/mathbox)。

---

← [数据可视化动画](data.md) · [画风索引](../README.md#index) · [扁平 MG 动效](mg.md) →
