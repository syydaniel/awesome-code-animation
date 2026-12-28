[← 回到图鉴首页](../README.md#index) · [English](gen.en.md)

# 生成艺术 · 几何 · Generative Art

<img src="../assets/styles/gen.png" alt="生成艺术 · 几何" width="420">

> 算法图案、流场、无缝循环

42 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=gen#table-sec) · 相近的画风：[扁平 MG 动效](mg.md)、[着色器 · 迷幻光影](shader.md)、[3D 渲染](3d.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[p5.js](https://github.com/processing/p5.js)** | 最流行的创意编程库，在网页上画图、做交互和动画，中文教程也很多。<br><sub>适合：生成艺术 · MV · 也在：[粒子 · 流体 · 物理](../styles/particle.md)、[音乐可视化](../styles/audio.md)</sub><br><sub>⚠️ 导出视频需要额外步骤（逐帧保存或录屏）。</sub> | JavaScript<br><sub>LGPL-2.1</sub> | 24.6k | 2026‑12 |
| **[Paper.js](https://github.com/paperjs/paper.js)** | 矢量图形脚本框架，路径运算和贝塞尔曲线很强，适合矢量风生成艺术。<br><sub>适合：生成艺术 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | JavaScript<br><sub>见仓库</sub> | 15.3k | 2026‑12 |
| **[nannou](https://github.com/nannou-org/nannou)** | Rust 创意编程框架，带音频和 OSC 模块，适合实时音画作品。<br><sub>适合：生成艺术 · 演出 · 也在：[音乐可视化](../styles/audio.md)</sub> | Rust<br><sub>MIT / Apache-2.0</sub> | 6.8k | 2026‑12 |
| **[canvas-sketch](https://github.com/mattdesl/canvas-sketch)** | 生成艺术工作流，支持导出高清帧、GIF 和 MP4，适合做无缝循环动画。<br><sub>适合：生成艺术 · 循环动画</sub> | JavaScript<br><sub>MIT</sub> | 5.3k | 2026‑06 |
| **[css-doodle](https://github.com/css-doodle/css-doodle)** | 用 CSS 规则批量生成图案和动画的网页组件。<br><sub>适合：生成艺术</sub> | CSS<br><sub>MPL-2.0</sub> | 6.2k | 2026‑12 |
| **[Two.js](https://github.com/jonobr1/two.js)** | 2D 矢量绘图 API，同一套代码可输出 SVG、Canvas 或 WebGL，适合几何扁平动画。<br><sub>适合：网页动画 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | JavaScript<br><sub>MIT</sub> | 9.2k | 2026‑12 |

## 其他在更新的工具 · 31

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[PixiJS](https://github.com/pixijs/pixijs)** | 高性能 2D 渲染引擎（WebGL / WebGPU），适合大量精灵、滤镜和 2D 动效。<br><sub>适合：网页动画 · MV · 也在：[扁平 MG 动效](../styles/mg.md)、[粒子 · 流体 · 物理](../styles/particle.md)</sub> | TypeScript<br><sub>MIT</sub> | 49.4k | 2026‑12 |
| **[raylib](https://github.com/raysan5/raylib)** | 简单好上手的 C 图形库，几十种语言有绑定，写 2D/3D 动画和小 demo 很快。<br><sub>适合：2D/3D 动画 · 小游戏 · 也在：[像素 · 复古](../styles/pixel.md)、[3D 渲染](../styles/3d.md)</sub> | C（多语言绑定）<br><sub>Zlib</sub> | 36.1k | 2026‑12 |
| **[Graphite](https://github.com/GraphiteEditor/Graphite)** | 开源 2D 图形编辑器，图层底下是节点图：形状、图案和排列都能用节点程序化生成，随时调参数。<br><sub>适合：矢量插画 · 程序化设计 · 也在：[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 仍是 alpha 版；动态图形在开发路线图上，目前以矢量和程序化设计为主。</sub> | Rust / 节点连线<br><sub>Apache-2.0</sub> | 28.4k | 2026‑12 |
| **[openFrameworks](https://github.com/openframeworks/openFrameworks)** | C++ 创意编程框架，性能强，常用于互动装置、舞台视觉和音乐可视化。<br><sub>适合：演出 · 装置 · MV · 也在：[音乐可视化](../styles/audio.md)、[3D 渲染](../styles/3d.md)</sub> | C++<br><sub>MIT</sub> | 10.5k | 2026‑12 |
| **[Cinder](https://github.com/cinder/Cinder)** | C++ 创意编程框架，偏专业的实时图形与装置作品。<br><sub>适合：演出 · 装置 · 也在：[3D 渲染](../styles/3d.md)</sub> | C++<br><sub>见仓库</sub> | 5.5k | 2026‑12 |
| **[Pts](https://github.com/williamngan/pts)** | 围绕点、线、面几何关系的可视化与创意编程库。<br><sub>适合：生成艺术 · 也在：[数据可视化动画](../styles/data.md)</sub> | TypeScript<br><sub>Apache-2.0</sub> | 5.4k | 2026‑12 |
| **[Tweakpane](https://github.com/cocopon/tweakpane)** | 小巧的参数调节面板，创意编程时实时调颜色、速度、数量。<br><sub>适合：调参面板</sub> | TypeScript<br><sub>MIT</sub> | 4.9k | 2026‑03 |
| **[thi.ng/umbrella](https://github.com/thi-ng/umbrella)** | 由上百个 TypeScript 包组成的生成艺术与可视化工具集，作者长期维护。<br><sub>适合：生成艺术 · 也在：[数据可视化动画](../styles/data.md)</sub> | TypeScript<br><sub>Apache-2.0</sub> | 3.8k | 2026‑12 |
| **[FastNoiseLite](https://github.com/Auburn/FastNoiseLite)** | 跨语言的噪声函数库（C#、C++、GLSL、JS、Rust 等），流场、地形、纹理的基础材料。<br><sub>适合：噪声函数 · 也在：[程序化生成 · 波函数坍缩](../styles/procgen.md)</sub> | 多语言<br><sub>MIT</sub> | 3.7k | 2026‑10 |
| **[The Nature of Code](https://github.com/nature-of-code/noc-book-2)** | 《代码本色》2024 新版：用 p5.js 模拟力、粒子、群集、元胞自动机，生成艺术入门必读。<br><sub>适合：教程 · 也在：[粒子 · 流体 · 物理](../styles/particle.md)、[人工生命 · 生长形态](../styles/alife.md)</sub> | p5.js<br><sub>见仓库</sub> | 2k | 2026‑05 |
| **[p5.brush](https://github.com/acamposuribe/p5.brush)** | 给 p5.js 加自然笔刷、水彩填充和排线，做出手绘、水彩质感的画面。<br><sub>适合：生成艺术 · MV · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)</sub> | JavaScript<br><sub>MIT</sub> | 1.6k | 2026‑11 |
| **[Radiant](https://github.com/pbakaus/radiant)** | 精选的生成式着色器艺术合集，每件作品都能直接在网页里跑。<br><sub>适合：着色器艺术 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | GLSL / WebGL<br><sub>MIT</sub> | 1.1k | 2026‑09 |
| **[Generative Design 代码包](https://github.com/generative-design/Code-Package-p5.js)** | 《Generative Design》一书的 p5.js 全部示例代码，生成设计的经典教材。<br><sub>适合：教程 · 生成艺术</sub> | JavaScript<br><sub>Apache-2.0</sub> | 1k | 2026‑12 |
| **[OPENRNDR](https://github.com/openrndr/openrndr)** | Kotlin 创意编程框架，适合做生成图形和实时视觉。<br><sub>适合：生成艺术 · 演出</sub> | Kotlin<br><sub>见仓库</sub> | 994 | 2026‑12 |
| **[DOjS](https://github.com/SuperIlu/DOjS)** | 跑在 MS-DOS 上的 JavaScript 创意编程环境，API 类似 p5.js，复古味十足。<br><sub>适合：复古创意编程 · 也在：[像素 · 复古](../styles/pixel.md)</sub> | JavaScript（DOS）<br><sub>见仓库</sub> | 968 | 2026‑12 |
| **[Fragment](https://github.com/raphaelameaume/fragment)** | 新一代创意编程工具包，热更新、参数面板、导出帧序列都内置好了。<br><sub>适合：生成艺术 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub><br><sub>⚠️ 仍在 alpha 阶段。</sub> | JavaScript<br><sub>MIT</sub> | 958 | 2026‑12 |
| **[Dwitter](https://github.com/lionleaf/dwitter)** | 140 个字符以内的 JavaScript 动画社区，适合看别人怎么用一行代码画出会动的画面，自己也能写了发上去。<br><sub>适合：灵感 · 练手 · 也在：[Demoscene 演示场景](../styles/demoscene.md)</sub><br><sub>⚠️ 仓库是网站源码，看作品直接去 dwitter.net。</sub> | JavaScript / Python<br><sub>Apache-2.0</sub> | 805 | 2026‑12 |
| **[vsketch](https://github.com/abey79/vsketch)** | 为绘图仪设计的 Python 生成艺术环境，改参数实时预览，导出单线 SVG。<br><sub>适合：生成艺术 · 绘图仪 · 也在：[绘图仪 · 单线画](../styles/plotter.md)</sub> | Python<br><sub>见仓库</sub> | 619 | 2026‑12 |
| **[Bauble](https://github.com/ianthehenry/bauble)** | 用 Lisp 和数学做 3D 艺术的游乐场，背后是有向距离场光线步进。<br><sub>适合：3D 数学艺术 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[3D 渲染](../styles/3d.md)</sub> | Janet（Lisp）<br><sub>MIT</sub> | 603 | 2026‑05 |
| **[Processing](https://github.com/processing/processing4)** | 创意编程的老牌工具，可以逐帧保存图片再合成视频。<br><sub>适合：生成艺术</sub> | Java<br><sub>见仓库</sub> | 567 | 2026‑12 |
| **[play.core](https://github.com/ertdfgcvb/play.core)** | 用 JS 写 ASCII 字符动画的实验平台，每个字符就是一个“像素”。<br><sub>适合：生成艺术 · 也在：[ASCII · 终端](../styles/ascii.md)</sub> | JavaScript<br><sub>Apache-2.0</sub> | 553 | 2026‑12 |
| **[Mosaic](https://github.com/d3cod3/Mosaic)** | 基于 openFrameworks 的可视化连线创意编程平台，节点、代码、音频都能接。<br><sub>适合：节点式创意编程 · 也在：[Live Coding · VJ](../styles/live.md)</sub> | C++<br><sub>GPL-3.0</sub> | 521 | 2026‑11 |
| **[DrawBot](https://github.com/typemytype/drawbot)** | 用 Python 画 2D 图形并导出 GIF/MP4，字体设计圈常用来做文字动画。<br><sub>适合：动态字体 · GIF · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 只支持 macOS。</sub> | Python<br><sub>见仓库</sub> | 458 | 2026‑12 |
| **[p5.riso](https://github.com/antiboredom/p5.riso)** | p5.js 的 Riso 印刷库：按油墨分色、套色错位、半调网点，做出孔版印刷的质感。<br><sub>适合：Riso 印刷风 · 也在：[Riso · 剪纸拼贴](../styles/riso.md)</sub> | JavaScript<br><sub>见仓库</sub> | 380 | 2026‑11 |
| **[LUMEN](https://github.com/Leonxlnx/lumenshaders)** | 生成式着色器工作室：9 种 WebGL2 艺术模式，可以混合风格、导出无缝循环。<br><sub>适合：着色器艺术 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | WebGL2<br><sub>MIT</sub> | 377 | 2026‑06 |
| **[Coldtype](https://github.com/coldtype/coldtype)** | Python 写的展示型排版与动画工具，可以跟着音频节奏做字形变化，适合歌词 MV 和动态字体。<br><sub>适合：歌词 MV · 动态字体 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | Python<br><sub>Apache-2.0</sub> | 347 | 2026‑08 |
| **[flow-fields](https://github.com/romellogoodman/flow-fields)** | 创建流场的 JavaScript 库，画出顺着噪声流动的线条。<br><sub>适合：流场生成艺术 · 也在：[流场 · 风场](../styles/flow.md)</sub> | JavaScript<br><sub>MIT</sub> | 310 | 2026‑12 |
| **[Patchies](https://github.com/heypoom/patchies)** | 网页里的创意编程连线工具：把 p5.js、Hydra、GLSL、three.js 等小程序像模块一样连起来，做声画联动。<br><sub>适合：现场编程 · 创意编程 · 也在：[Live Coding · VJ](../styles/live.md)</sub><br><sub>⚠️ AGPL-3.0 许可。</sub> | TypeScript / 网页<br><sub>AGPL-3.0</sub> | 218 | 2026‑11 |
| **[Cuneus](https://github.com/altunenes/cuneus)** | 写计算着色器出画面的工具：改完代码马上看到，黏菌、黑洞、流体都有现成例子，还能对着音乐逐帧导出。<br><sub>适合：着色器素材 · 音乐可视化 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | Rust（WGSL）<br><sub>MIT</sub> | 215 | 2026‑11 |
| **[L-System Explorer](https://github.com/anvaka/lsystem)** | WebGL 的 L 系统浏览器，几行规则长出植物、雪花和分形曲线。<br><sub>适合：生长图案 · 也在：[人工生命 · 生长形态](../styles/alife.md)</sub> | JavaScript / WebGL<br><sub>MIT</sub> | 101 | 2026‑11 |
| **[neon](https://github.com/Stanko/neon)** | 用二维向量场生成的霓虹线条生成艺术。<br><sub>适合：生成艺术 · 也在：[流场 · 风场](../styles/flow.md)</sub> | JavaScript<br><sub>见仓库</sub> | 44 | 2026‑01 |

## 让 AI 写代码的技能和作品 · 5

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Awesome Opus 5.5 Videos](https://github.com/yihui-dev/awesome-opus5-5-videos)** | 703 条让 Opus 5.5 写代码出片的提示词，附原帖和重制预览，以动态图形、讲解和 3D 场景为主。<br><sub>适合：提示词合集 · MV · 也在：[扁平 MG 动效](../styles/mg.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 少数案例叠加了 AI 生成的图片或用到 Blender，条目上有标注。</sub> | HTML / Canvas / three.js<br><sub>MIT</sub> | 18.2k | 2026‑12 |
| **[anidoodle](https://github.com/alexgreensh/anidoodle)** | AI 编程助手技能：用代码画插画、循环动画和带配乐的短片，几十种画风，每次渲染结果一致。<br><sub>适合：插画 · 循环动画 · 短片 · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)</sub> | TypeScript<br><sub>Apache-2.0</sub> | 3.4k | 2026‑12 |
| **[genjutsu](https://github.com/AThevon/genjutsu)** | 给 Claude Code、claude.ai 用的创意编程技能：动效、微交互和设计感。<br><sub>适合：创意编程 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | Python / 技能<br><sub>见仓库</sub> | 1.1k | 2026‑12 |
| **[make-the-film](https://github.com/JamesDimachkie/make-the-film)** | 只有 57 行的技能：让 AI 从零写渲染器和配乐，水墨、体素、黏土、毛发都试过。<br><sub>适合：短片 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 复杂画面建议用 NVIDIA 显卡，没有显卡也能做 2D 和像素。</sub> | Python / GLSL<br><sub>Apache-2.0</sub> | 1.1k | 2026‑12 |
| **[genart](https://github.com/camilleroux/genart-skill)** | Claude Code 生成艺术插件：哈希种子出图，任意分辨率都能重现，支持 Canvas、p5.js、three.js、SVG 和绘图仪导出。<br><sub>适合：生成艺术 · 链上作品 · 也在：[绘图仪 · 单线画](../styles/plotter.md)</sub> | JavaScript / 技能<br><sub>MIT</sub> | 206 | 2026‑11 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [Two.js](https://github.com/jonobr1/two.js) ↔ [Paper.js](https://github.com/paperjs/paper.js)：都是 2D 矢量绘图 API
- [DOjS](https://github.com/SuperIlu/DOjS) ↔ [p5.js](https://github.com/processing/p5.js)：API 仿照 p5.js，但跑在 MS-DOS 上
- [canvas-sketch](https://github.com/mattdesl/canvas-sketch) ↔ [Fragment](https://github.com/raphaelameaume/fragment)：都是生成艺术的工作流工具
- [nannou](https://github.com/nannou-org/nannou) ↔ [openFrameworks](https://github.com/openframeworks/openFrameworks)：创意编程框架：Rust 版和 C++ 版
- [Cinder](https://github.com/cinder/Cinder) ↔ [openFrameworks](https://github.com/openframeworks/openFrameworks)：都是 C++ 创意编程框架
- [OPENRNDR](https://github.com/openrndr/openrndr) ↔ [openFrameworks](https://github.com/openframeworks/openFrameworks)：创意编程框架：Kotlin 版

## 归档

另有 5 个超过一年没更新的，放在[归档](../lists/archive.md)里：[primitive](https://github.com/fogleman/primitive)、[Vanta.js](https://github.com/tengbao/vanta)、[Shan-Shui-Inf 千里江山](https://github.com/LingDong-/shan-shui-inf)、[fishdraw](https://github.com/LingDong-/fishdraw)、[空间殖民实验](https://github.com/jasonwebb/2d-space-colonization-experiments)。

---

← [手绘 · 白板 · 水彩](hand.md) · [画风索引](../README.md#index) · [着色器 · 迷幻光影](shader.md) →
