[← 回到图鉴首页](../README.md#index) · [English](raytrace.en.md)

# 写实光追 · Path Tracing

<img src="../assets/styles/raytrace.png" alt="写实光追" width="420">

> 物理正确的光线反弹，柔和阴影、焦散和景深

10 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=raytrace#table-sec) · 相近的画风：[3D 渲染](3d.md)、[扁平 MG 动效](mg.md)、[着色器 · 迷幻光影](shader.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer)** | three.js 的 GPU 路径追踪渲染器，让网页 3D 场景有真实的光照、反射和景深。<br><sub>适合：写实渲染 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>MIT</sub> | 2.2k | 2026‑12 |
| **[THREE.js PathTracing Renderer](https://github.com/erichlof/THREE.js-PathTracing-Renderer)** | 在网页里实时算光线追踪：光在屋里弹来弹去、玻璃折射、景深都有，附一长串能走进去看的演示。<br><sub>适合：互动场景 · 学习 · 也在：[3D 渲染](../styles/3d.md)</sub> | GLSL（three.js）<br><sub>CC0-1.0</sub> | 2.3k | 2026‑11 |
| **[Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3)** | 研究级物理渲染器，用 Python 脚本搭场景、渲染逐帧动画。<br><sub>适合：写实渲染 · 也在：[3D 渲染](../styles/3d.md)</sub> | C++ / Python<br><sub>见仓库</sub> | 3.1k | 2026‑12 |
| **[mutracer](https://github.com/pissang/mutracer)** | ECharts 作者之一写的 WebGPU 物理渲染路径追踪器。<br><sub>适合：写实渲染 · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript / WebGPU<br><sub>MIT</sub> | 272 | 2026‑12 |
| **[retrace.gl](https://github.com/stasilo/retrace.gl)** | 用代码定义有向距离场 CSG 形体，光线追踪渲染后可以导出。<br><sub>适合：光追 3D · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>GPL-3.0</sub> | 197 | 2026‑10 |

## 其他在更新的工具 · 2

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[CPU 路径追踪公开课](https://github.com/HeaoYe/CPUPathTracing)** | B 站公开课的配套代码：从零写一个写实渲染器，一讲一讲做出金属、玻璃、环境光照和光谱渲染的画面。<br><sub>适合：中文教程</sub><br><sub>⚠️ 渲染的是单张静帧。</sub> | C++<br><sub>MIT</sub> | 68 | 2026‑08 |
| **[ShadyTracer](https://github.com/lampmaker/ShadyTracer)** | 打开网页就能用的光线追踪器：形状用代码写，棱镜能分出彩虹，镜头和灯光都能打关键帧，导出视频或 GIF。<br><sub>适合：三维短片 · 产品画面 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 主要为灯具设计做的，测光那部分可以不管；还在开发中。</sub> | JavaScript（WebGPU）<br><sub>MIT</sub> | 32 | 2026‑12 |

## 让 AI 写代码的技能和作品 · 3

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[vork](https://github.com/voyager-so/vork)** | AI 写场景，本机显卡渲染成片：光线追踪的玻璃金属、水、火、烟，也能做字幕图表。<br><sub>适合：3D 短片 · 特效 · 也在：[3D 渲染](../styles/3d.md)、[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 需要 Apple 芯片的 Mac，或较新的 NVIDIA / AMD 显卡；云端渲染要付费，可以不用。</sub> | Rust<br><sub>MIT OR Apache-2.0</sub> | 2.8k | 2026‑12 |
| **[扫地机器人视角短片](https://github.com/moritzkremb/robovac-pov)** | 53 秒的扫地机器人第一视角短片，看着像实拍：房间、地毯、阳光和镜头抖动全由代码算，附渲染器源码和提示词。<br><sub>适合：写实短片 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 只能在 Apple 芯片的 Mac 上渲染，作者用 M5 跑完整片约一小时；仓库没写许可证。</sub> | C++ / Metal<br><sub>见仓库</sub> | 45 | 2026‑11 |
| **[Higgsfield Video Engineer](https://github.com/higgsfield-ai/higgsfield-video-engineer)** | 让 AI 编程助手用代码搭角色和布景，再用自带的光线追踪器渲染成短片，毛毡、黏土、玻璃的质感都做得出来。<br><sub>适合：短片 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 流程里会用生图做参考图来比对，参考图不进成片。</sub> | JavaScript（WebGPU）<br><sub>MIT</sub> | 31 | 2026‑12 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [mutracer](https://github.com/pissang/mutracer) ↔ [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer)：都在网页里做路径追踪

## 归档

另有 3 个超过一年没更新的，放在[归档](../lists/archive.md)里：[Yocto/GL](https://github.com/xelatihy/yocto-gl)、[GLSL-PathTracer](https://github.com/knightcrawler25/GLSL-PathTracer)、[ToyPathTracer](https://github.com/aras-p/ToyPathTracer)。

---

← [几何重构 · 低多边形](geo.md) · [画风索引](../README.md#index) · [星空 · 宇宙](space.md) →
