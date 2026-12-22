[← 回到图鉴首页](../README.md#index) · [English](particle.en.md)

# 粒子 · 流体 · 物理 · Particles & Physics

<img src="../assets/styles/particle.png" alt="粒子 · 流体 · 物理" width="420">

> 烟雾、流体、烟花、碰撞模拟

26 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=particle#table-sec) · 相近的画风：[3D 渲染](3d.md)、[着色器 · 迷幻光影](shader.md)、[生成艺术 · 几何](gen.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Taichi](https://github.com/taichi-dev/taichi)** | Python 高性能并行计算，常用来写流体、弹性体、粒子等物理模拟。<br><sub>适合：物理模拟 · 也在：[3D 渲染](../styles/3d.md)</sub> | Python<br><sub>Apache-2.0</sub> | 28.5k | 2026‑10 |
| **[Matter.js](https://github.com/liabru/matter-js)** | 2D 物理引擎，碰撞、弹跳、堆叠等物理动画。<br><sub>适合：物理动画</sub> | JavaScript<br><sub>MIT</sub> | 18.8k | 2026‑09 |
| **[tsParticles](https://github.com/tsparticles/tsparticles)** | 粒子、彩带、烟花等效果库，改配置就能用。<br><sub>适合：网页特效</sub> | TypeScript<br><sub>MIT</sub> | 9.2k | 2026‑12 |
| **[three.quarks](https://github.com/Alchemist0823/three.quarks)** | three.js 的粒子特效系统：火焰、爆炸、魔法等 VFX。<br><sub>适合：3D 特效 · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript<br><sub>MIT</sub> | 1.5k | 2026‑11 |
| **[The Nature of Code](https://github.com/nature-of-code/noc-book-2)** | 《代码本色》2024 新版：用 p5.js 模拟力、粒子、群集、元胞自动机，生成艺术入门必读。<br><sub>适合：教程 · 也在：[生成艺术 · 几何](../styles/gen.md)、[人工生命 · 生长形态](../styles/alife.md)</sub> | p5.js<br><sub>见仓库</sub> | 2k | 2026‑05 |

## 其他在更新的工具 · 20

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[three.js](https://github.com/mrdoob/three.js)** | 网页 3D 的事实标准：场景、材质、粒子、后期处理都有，案例极多。<br><sub>适合：MV · 网页 3D · 也在：[3D 渲染](../styles/3d.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | JavaScript<br><sub>MIT</sub> | 122k | 2026‑12 |
| **[PixiJS](https://github.com/pixijs/pixijs)** | 高性能 2D 渲染引擎（WebGL / WebGPU），适合大量精灵、滤镜和 2D 动效。<br><sub>适合：网页动画 · MV · 也在：[扁平 MG 动效](../styles/mg.md)、[生成艺术 · 几何](../styles/gen.md)</sub> | TypeScript<br><sub>MIT</sub> | 49.2k | 2026‑12 |
| **[p5.js](https://github.com/processing/p5.js)** | 最流行的创意编程库，在网页上画图、做交互和动画，中文教程也很多。<br><sub>适合：生成艺术 · MV · 也在：[生成艺术 · 几何](../styles/gen.md)、[音乐可视化](../styles/audio.md)</sub><br><sub>⚠️ 导出视频需要额外步骤（逐帧保存或录屏）。</sub> | JavaScript<br><sub>LGPL-2.1</sub> | 24.6k | 2026‑12 |
| **[Canvas UI](https://github.com/DavidHDev/canvas-ui)** | 在真实网页界面上叠加 WebGL 流体、着色器和 3D 特效的组件库。<br><sub>适合：网页特效 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | TypeScript<br><sub>见仓库</sub> | 6k | 2026‑12 |
| **[Galacean Engine](https://github.com/galacean/engine)** | 蚂蚁集团开源的 Web 图形引擎，2D、3D、粒子、Lottie 都能用。<br><sub>适合：网页 3D · 互动 · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript<br><sub>MIT</sub> | 5.9k | 2026‑12 |
| **[ALIEN](https://github.com/chrxh/alien)** | GPU 加速的人工生命模拟，成千上万个粒子组成会进化的生物体。<br><sub>适合：人工生命 · 也在：[人工生命 · 生长形态](../styles/alife.md)</sub><br><sub>⚠️ 需要 NVIDIA 显卡。</sub> | C++ / CUDA<br><sub>BSD-3-Clause</sub> | 5.7k | 2026‑12 |
| **[The Powder Toy](https://github.com/The-Powder-Toy/The-Powder-Toy)** | 经典落沙物理沙盒：模拟气压、温度、电和上百种元素的反应。<br><sub>适合：粒子沙盒 · 也在：[落沙 · 像素物理](../styles/sand.md)</sub><br><sub>⚠️ 以游戏为主，适合录制物理反应画面。</sub> | C++<br><sub>GPL-3.0</sub> | 5.5k | 2026‑12 |
| **[Proton](https://github.com/drawcall/Proton)** | JavaScript 粒子动画引擎，可以渲染到 Canvas、WebGL、DOM，也能接 three.js 和 PixiJS。<br><sub>适合：粒子动画</sub> | JavaScript<br><sub>MIT</sub> | 2.6k | 2026‑03 |
| **[three-nebula](https://github.com/creativelifeform/three-nebula)** | three.js 的 WebGL 粒子系统引擎，附可视化编辑器。<br><sub>适合：3D 粒子 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>MIT</sub> | 1.3k | 2026‑10 |
| **[Remotion Bits](https://github.com/av/remotion-bits)** | Remotion 的现成动画组件：文字特效、渐变转场、粒子、3D 场景、图表等，可以按需拷进项目。<br><sub>适合：MG 组件 · 短视频 · 也在：[扁平 MG 动效](../styles/mg.md)、[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 非 Remotion 官方项目。</sub> | TypeScript（Remotion）<br><sub>MIT</sub> | 531 | 2026‑09 |
| **[manim-physics](https://github.com/Matheart/manim-physics)** | Manim 的物理模拟扩展：刚体、电磁场、波动、单摆等物理动画。<br><sub>适合：讲解视频 · 也在：[数学讲解风](../styles/math.md)</sub> | Python<br><sub>MIT</sub> | 416 | 2026‑10 |
| **[Godot VFX Library](https://github.com/haowg/GODOT-VFX-LIBRARY)** | Godot 4 的粒子特效和着色器合集。<br><sub>适合：特效素材 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | Godot<br><sub>MIT</sub> | 367 | 2026‑01 |
| **[cbirds](https://github.com/clainstone/cbirds)** | 终端里的鸟群：Boids 群集算法用盲文点阵画出来，也能导出精灵图。<br><sub>适合：终端动画 · 也在：[ASCII · 终端](../styles/ascii.md)</sub> | C（命令行）<br><sub>MIT</sub> | 344 | 2026‑12 |
| **[Natural Disasters](https://github.com/Token-Gremlin/natural-disasters)** | 浏览器里全程序化的电影感海洋和极端天气模拟：风暴、海浪、龙卷风。<br><sub>适合：天气特效 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[3D 渲染](../styles/3d.md)</sub> | WebGPU<br><sub>MIT</sub> | 319 | 2026‑09 |
| **[Pixel VFX Codex](https://github.com/888wing/pixel-vfx-codex)** | 138 个像素风特效：火球、闪电、斩击、召唤、必杀技，能切三种镜头、调参数、导出序列图，也能复制提示词让 AI 重做。<br><sub>适合：像素特效 · 也在：[像素 · 复古](../styles/pixel.md)、[等距 · 体素](../styles/iso.md)</sub><br><sub>⚠️ 复制的提示词里有一种是给生图模型用的，可以不管；特效本身全是代码画的。</sub> | JavaScript<br><sub>MIT</sub> | 216 | 2026‑11 |
| **[Sandbox Science](https://github.com/DicSo92/SandboxScience)** | 网页里的涌现实验室：生命游戏可以改规则，粒子生命有平面和立体两种，打开就能看它们聚成团、互相追逐。<br><sub>适合：人工生命 · 也在：[人工生命 · 生长形态](../styles/alife.md)</sub><br><sub>⚠️ AGPL-3.0。</sub> | TypeScript（Vue / WebGPU）<br><sub>AGPL-3.0</sub> | 212 | 2026‑06 |
| **[Galaxy Simulation](https://github.com/N0rvel/galaxy_sim)** | 用 three.js 和着色器模拟成千上万颗粒子的引力，能做单个星系、两个星系相撞和膨胀的宇宙。<br><sub>适合：星系 · 粒子 · 也在：[星空 · 宇宙](../styles/space.md)</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 162 | 2026‑08 |
| **[WebGPU Fluid](https://github.com/jeantimex/fluid)** | 几万个粒子当水来算，能推能拉能放障碍物，同一份水有小球、透明水体、体积渲染几种画法。<br><sub>适合：互动场景 · 学习 · 也在：[流场 · 风场](../styles/flow.md)</sub> | TypeScript（WebGPU）<br><sub>MIT</sub> | 140 | 2026‑04 |
| **[Cyber Ocean](https://github.com/SahilK-027/Cyber-Ocean)** | three.js 做的 3D 流场粒子海洋，配自定义后期效果。<br><sub>适合：3D 粒子 · 也在：[流场 · 风场](../styles/flow.md)、[3D 渲染](../styles/3d.md)</sub> | three.js<br><sub>见仓库</sub> | 82 | 2026‑06 |
| **[Galaxy Shader](https://github.com/AmitDigga/threejs-galaxy-shader)** | 高性能的 three.js 星系着色器，可调颜色、旋臂和黑洞效果。<br><sub>适合：星系特效 · 也在：[星空 · 宇宙](../styles/space.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | three.js<br><sub>MIT</sub> | 73 | 2026‑03 |

## 让 AI 写代码的技能和作品 · 1

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Cool Particles / Fun Isometric](https://github.com/kelvinkn17/skills)** | 两个 AI 技能：一个把物件、文字或 logo 做成发光的粒子循环动画，一个做会动的等距小图标，都能导出透明背景视频。<br><sub>适合：粒子动画 · 动态图标 · 也在：[等距 · 体素](../styles/iso.md)</sub> | TypeScript<br><sub>MIT</sub> | 140 | 2026‑12 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [Proton](https://github.com/drawcall/Proton) ↔ [tsParticles](https://github.com/tsparticles/tsparticles)：都是网页粒子库
- [three.quarks](https://github.com/Alchemist0823/three.quarks) ↔ [three-nebula](https://github.com/creativelifeform/three-nebula)：都是 three.js 粒子系统

## 归档

另有 6 个超过一年没更新的，放在[归档](../lists/archive.md)里：[particles.js](https://github.com/VincentGarreau/particles.js)、[WebGL Fluid](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation)、[canvas-confetti](https://github.com/catdad/canvas-confetti)、[Particle Life](https://github.com/hunar4321/particle-life)、[Particle Life App](https://github.com/tom-mohr/particle-life-app)、[Godot Ocean FFT](https://github.com/tessarakkt/godot4-oceanfft)。

---

← [二次元 · MMD · VRM](anime.md) · [画风索引](../README.md#index) · [故障 · 后期特效](glitch.md) →
