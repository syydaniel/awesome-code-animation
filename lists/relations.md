[← 回到图鉴首页](../README.md#index) · [English](relations.en.md)

# 关系图谱 · 264

谁从谁演化而来，谁能替换谁，谁给谁加功能。

[![关系图谱](../assets/graph.png)](https://syydaniel.github.io/awesome-code-animation/?lang=zh#graph-sec)

<sub>标着「归档」的超过一年没更新，留在图里是因为后来的项目从它们长出来。点图打开可以拖动、缩放的图谱：箭头从源头指向从它演化出来的项目，点线是同类、常搭配和同一作者。</sub>

| 我想…… | 看这一节 |
| --- | --- |
| 找建立在某个库上面的项目 | [基于](#built_on) |
| 给手上的工具加功能 | [插件 / 扩展](#plugin) |
| 知道某个工具底下用什么渲染 | [用它渲染](#uses) |
| 换一个差不多的工具 | [同类可替换](#alt) |
| 找能搭在一起用的 | [常搭配](#pair) |

<a name="fork"></a>

## 分叉自 · 2

从另一个项目分出来独立发展

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [Manim 社区版](https://github.com/ManimCommunity/manim) | [Manim (3b1b)](https://github.com/3b1b/manim) | 社区版从 3b1b 的 ManimGL 分出，文档更全，API 有差异 |
| [Revideo](https://github.com/midrender/revideo) | [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | 去掉编辑器依赖，主打无界面批量渲染 |

<a name="built_on"></a>

## 基于 · 22

建立在另一个项目之上，离开它不能用

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [React Three Fiber](https://github.com/pmndrs/react-three-fiber) | [three.js](https://github.com/mrdoob/three.js) | 用 React 写 three.js 场景 |
| [Vanta.js](https://github.com/tengbao/vanta) <sub>归档</sub> | [three.js](https://github.com/mrdoob/three.js) | 多数动态背景用 three.js 绘制 |
| [ShaderGradient](https://github.com/ruucm/shadergradient) | [React Three Fiber](https://github.com/pmndrs/react-three-fiber) | 用 React Three Fiber 渲染渐变 |
| [Dithering Shader](https://github.com/niccolofanton/dithering-shader) | [React Three Fiber](https://github.com/pmndrs/react-three-fiber) | 作为 R3F 的后期效果使用 |
| [Generative Design 代码包](https://github.com/generative-design/Code-Package-p5.js) | [p5.js](https://github.com/processing/p5.js) | 《Generative Design》书中示例用 p5.js 写成 |
| [The Nature of Code](https://github.com/nature-of-code/noc-book-2) | [p5.js](https://github.com/processing/p5.js) | 《代码本色》新版示例用 p5.js 写成 |
| [git-sim](https://github.com/initialcommit-com/git-sim) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 用 Manim 把 Git 操作画成动画 |
| [roughViz](https://github.com/jwilber/roughViz) <sub>归档</sub> | [Rough.js](https://github.com/rough-stuff/rough) | 手绘线条来自 Rough.js |
| [vsketch](https://github.com/abey79/vsketch) | [vpype](https://github.com/abey79/vpype) | 同一作者；vsketch 输出直接交给 vpype 处理 |
| [WFC 无限城市](https://github.com/marian42/wavefunctioncollapse) <sub>归档</sub> | [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | 用 WFC 算法生成 3D 城市 |
| [bar_chart_race](https://github.com/dexplo/bar_chart_race) <sub>归档</sub> | [Matplotlib](https://github.com/matplotlib/matplotlib) | 用 Matplotlib 画每一帧 |
| [party-mode](https://github.com/preziotte/party-mode) | [D3](https://github.com/d3/d3) | 用 D3 画可视化 |
| [Mosaic](https://github.com/d3cod3/Mosaic) | [openFrameworks](https://github.com/openframeworks/openFrameworks) | 基于 openFrameworks |
| [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase) | [p5.js](https://github.com/processing/p5.js) |  |
| [Poseidon](https://github.com/owenyuwono/poseidon) | [three.js](https://github.com/mrdoob/three.js) |  |
| [Singularity](https://github.com/MisterPrada/singularity) | [three.js](https://github.com/mrdoob/three.js) |  |
| [HyperFrames Motion Reel](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill) | [HyperFrames](https://github.com/heygen-com/hyperframes) | 调用 HyperFrames 官方技能写合成并渲染 |
| [Glass SDK Liquid Glass](https://github.com/Glass-HQ/liquid-glass) | [vgpu](https://github.com/vercel-labs/vgpu) | 用 vgpu 写 WebGPU 渲染 |
| [Liquid Glass Widgets](https://github.com/sdegenaar/liquid_glass_widgets) | [liquid_glass_renderer](https://github.com/whynotmake-it/flutter_liquid_glass) | 着色器管线改编自 liquid_glass_renderer |
| [Stroke Order Animator](https://github.com/chill-chinese/stroke-order-animator) | [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) | 笔画数据来自 Make Me a Hanzi |
| [Galaxy Simulation](https://github.com/N0rvel/galaxy_sim) | [three.js](https://github.com/mrdoob/three.js) | 用 three.js 和着色器渲染粒子 |
| [Procedural Terrains](https://github.com/ZyFou/ProceduralTerrains) | [three.js](https://github.com/mrdoob/three.js) | 地形库和工作室都基于 three.js |

<a name="plugin"></a>

## 插件 / 扩展 · 23

给另一个项目加功能

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [three-vrm](https://github.com/pixiv/three-vrm) | [three.js](https://github.com/mrdoob/three.js) | 让 three.js 加载 VRM 虚拟形象 |
| [postprocessing](https://github.com/pmndrs/postprocessing) | [three.js](https://github.com/mrdoob/three.js) | three.js 后期效果 |
| [three.quarks](https://github.com/Alchemist0823/three.quarks) | [three.js](https://github.com/mrdoob/three.js) | three.js 粒子特效 |
| [three-nebula](https://github.com/creativelifeform/three-nebula) | [three.js](https://github.com/mrdoob/three.js) | three.js 粒子系统 |
| [babylon-mmd](https://github.com/noname0310/babylon-mmd) | [Babylon.js](https://github.com/BabylonJS/Babylon.js) | 在 Babylon.js 里播放 MMD 模型和动作 |
| [pixi-live2d-display](https://github.com/guansss/pixi-live2d-display) <sub>归档</sub> | [PixiJS](https://github.com/pixijs/pixijs) | 在 PixiJS 里显示 Live2D 模型 |
| [PixiJS Filters](https://github.com/pixijs/filters) | [PixiJS](https://github.com/pixijs/pixijs) | PixiJS 官方社区滤镜 |
| [p5.brush](https://github.com/acamposuribe/p5.brush) | [p5.js](https://github.com/processing/p5.js) | 给 p5.js 加自然笔刷和水彩 |
| [p5.riso](https://github.com/antiboredom/p5.riso) | [p5.js](https://github.com/processing/p5.js) | 给 p5.js 加 Riso 分色印刷 |
| [p5.plotSvg](https://github.com/golanlevin/p5.plotSvg) | [p5.js](https://github.com/processing/p5.js) | 把 p5.js 作品导出成绘图仪 SVG |
| [Manim Slides](https://github.com/jeertmans/manim-slides) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 把 Manim 动画做成可逐页播放的幻灯片 |
| [manim-voiceover](https://github.com/ManimCommunity/manim-voiceover) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 社区官方的配音插件 |
| [ManimML](https://github.com/helblazer811/ManimML) <sub>归档</sub> | [Manim 社区版](https://github.com/ManimCommunity/manim) | 机器学习概念动画组件 |
| [manim-physics](https://github.com/Matheart/manim-physics) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 物理模拟扩展 |
| [remocn](https://github.com/Remocn/remocn) | [Remotion](https://github.com/remotion-dev/remotion) | 社区动画和转场组件库 |
| [THREE.Terrain](https://github.com/IceCreamYou/THREE.Terrain) | [three.js](https://github.com/mrdoob/three.js) | three.js 程序化地形 |
| [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) | [three.js](https://github.com/mrdoob/three.js) | three.js 的路径追踪渲染器 |
| [CustomShaderMaterial](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial) <sub>归档</sub> | [three.js](https://github.com/mrdoob/three.js) | 给 three.js 材质叠加自定义着色器 |
| [three-good-godrays](https://github.com/Ameobea/three-good-godrays) | [postprocessing](https://github.com/pmndrs/postprocessing) | 作为 postprocessing 的效果使用 |
| [TSL Textures](https://github.com/boytchev/tsl-textures) | [three.js](https://github.com/mrdoob/three.js) | three.js 着色语言 TSL 的纹理 |
| [glsl-blend](https://github.com/jamieowen/glsl-blend) <sub>归档</sub> | [glslify](https://github.com/glslify/glslify) <sub>归档</sub> | 按 glslify 模块格式发布 |
| [snapcn](https://github.com/shadcn-labs/snapcn) | [Remotion](https://github.com/remotion-dev/remotion) | Remotion 组件，用 shadcn 命令安装 |
| [Remotion Bits](https://github.com/av/remotion-bits) | [Remotion](https://github.com/remotion-dev/remotion) | 第三方 Remotion 动画组件库 |

<a name="official"></a>

## 官方模板 / 技能 · 4

同一团队出的模板或 AI 技能

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [Remotion TikTok 模板](https://github.com/remotion-dev/template-tiktok) | [Remotion](https://github.com/remotion-dev/remotion) | 官方字幕短视频模板 |
| [Remotion 音频图模板](https://github.com/remotion-dev/template-audiogram) | [Remotion](https://github.com/remotion-dev/remotion) | 官方播客音频图模板 |
| [Remotion Skills](https://github.com/remotion-dev/skills) | [Remotion](https://github.com/remotion-dev/remotion) | 官方 AI 编程助手技能 |
| [GSAP Skills](https://github.com/greensock/gsap-skills) | [GSAP](https://github.com/greensock/GSAP) | 官方 AI 技能 |

<a name="uses"></a>

## 用它渲染 · 55

默认用另一个项目做渲染或底层处理

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [Code2Video](https://github.com/showlab/Code2Video) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 大模型写 Manim 代码生成教学视频 |
| [Generative Manim](https://github.com/marcelo-earth/generative-manim) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 大模型写 Manim 代码 |
| [MathLens](https://github.com/shuyicc/MathLens) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 数学题讲解视频用 Manim 渲染 |
| [manim-skill](https://github.com/Yusuke710/manim-skill) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 教 AI 助手写 Manim |
| [Manim Agent Skills](https://github.com/adithya-s-k/manim_skill) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 教 AI 助手写 Manim |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [Claude Remotion Skill](https://github.com/haidrrrry/claude-remotion-skill) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [weilanx Claude Videos](https://github.com/Azure12355/weilanx-claude-videos) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [Papercut Explainer](https://github.com/0xS4N4TG/papercut-explainer) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [cinetic](https://github.com/Leonxlnx/cinetic) | [Remotion](https://github.com/remotion-dev/remotion) | 默认引擎是 Remotion，也支持 HyperFrames |
| [FredTalk](https://github.com/njrhts2kvv-star/FredTalk) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [RuiC Motion Reel](https://github.com/HRuiCcc/RuiC-motion-reel) | [Remotion](https://github.com/remotion-dev/remotion) | 常规宣传片走 Remotion 模板 |
| [Knowledge Explainer](https://github.com/znyupup/knowledge-explainer-skill) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [DeepSeek Opus Motion](https://github.com/8533502-dev/deepseek-opus-motion-skill) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [What If Animation](https://github.com/kelano86/what-if-animation) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [fy-code-animation](https://github.com/Akillll-DuoHe/fy-code-animation) | [Remotion](https://github.com/remotion-dev/remotion) | 也支持 Canvas / HTML |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | [GSAP](https://github.com/greensock/GSAP) | 画面动画默认用 GSAP |
| [html-video](https://github.com/nexu-io/html-video) | [HyperFrames](https://github.com/heygen-com/hyperframes) | 也支持 Remotion |
| [brag](https://github.com/latent-spaces/brag) | [HyperFrames](https://github.com/heygen-com/hyperframes) |  |
| [Creator Style Kit](https://github.com/threeaus/creator-style-kit) | [HyperFrames](https://github.com/heygen-com/hyperframes) |  |
| [MotionClone](https://github.com/blixvip/MotionClone) | [HyperFrames](https://github.com/heygen-com/hyperframes) | 把参考视频重建成 HyperFrames 项目 |
| [html-anime](https://github.com/blixvip/html-anime) | [HyperFrames](https://github.com/heygen-com/hyperframes) |  |
| [Claude Animation Skills](https://github.com/artemnovitckii/claude-animation-skills) | [HyperFrames](https://github.com/heygen-com/hyperframes) | 2D 技能用 HyperFrames，3D 用 three.js |
| [motion2code](https://github.com/lovisdotio/motion2code) | [GSAP](https://github.com/greensock/GSAP) | 复刻结果是 SVG + GSAP 代码 |
| [editly](https://github.com/mifi/editly) <sub>归档</sub> | [FFmpeg](https://github.com/FFmpeg/FFmpeg) |  |
| [editly](https://github.com/mifi/editly) <sub>归档</sub> | [GL Transitions](https://github.com/gl-transitions/gl-transitions) | 转场效果来自 GL Transitions |
| [MoviePy](https://github.com/Zulko/moviepy) | [FFmpeg](https://github.com/FFmpeg/FFmpeg) |  |
| [FFCreator](https://github.com/tnfe/FFCreator) <sub>归档</sub> | [FFmpeg](https://github.com/FFmpeg/FFmpeg) |  |
| [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | 把 FFmpeg 包装成 AI 助手能调用的工具 |
| [ShaderGlass](https://github.com/mausimus/ShaderGlass) | [libretro GLSL Shaders](https://github.com/libretro/glsl-shaders) | 内置 RetroArch 的复古着色器 |
| [ff-tracking](https://github.com/mrsarac/ff-tracking) | [fframes](https://github.com/dmtrKovalenko/fframes) | 用 fframes 渲染 |
| [HyperFrames Motion Director](https://github.com/geekjourneyx/hyperframes-motion-director) | [HyperFrames](https://github.com/heygen-com/hyperframes) |  |
| [video-spec-builder](https://github.com/feicaiclub/video-spec-builder) | [HyperFrames](https://github.com/heygen-com/hyperframes) | 分镜脚本交给 HyperFrames 渲染 |
| [ReelMimic](https://github.com/edenfunf/reelmimic) | [HyperFrames](https://github.com/heygen-com/hyperframes) |  |
| [LiveCanvas 实况画布](https://github.com/pengchujin/livecanvas) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [Agentic Product Demo](https://github.com/Alexwtlf/agentic-product-demo) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [NTSCRT](https://github.com/finnmckenty/NTSCRT) | [ntsc-rs](https://github.com/ntsc-rs/ntsc-rs) | 信号模拟用 ntsc-rs |
| [国风纸片动画](https://github.com/AllenAI2014/remotion-guofeng-starter) | [Remotion](https://github.com/remotion-dev/remotion) |  |
| [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase) | [p5.brush](https://github.com/acamposuribe/p5.brush) | 手绘笔触用 p5.brush |
| [Claude Animated Shorts](https://github.com/mromidev/claude-animated-shorts) | [Remotion](https://github.com/remotion-dev/remotion) | 用 Remotion 合成和导出，画面由 @remotion/three 渲染 |
| [Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 智能体写的是 Manim CE 代码 |
| [Fabric](https://github.com/Fabric-Project/Fabric) | [LYGIA](https://github.com/patriciogonzalezvivo/lygia) | 内置 Lygia 着色器库的 Metal 移植 |
| [Patchies](https://github.com/heypoom/patchies) | [Hydra](https://github.com/hydra-synth/hydra) | 内置 Hydra 节点做视频合成 |
| [Diorama](https://github.com/sloemo01/diorama) | [three.js](https://github.com/mrdoob/three.js) | 场景用 three.js 搭建和渲染 |
| [genart](https://github.com/camilleroux/genart-skill) | [p5.js](https://github.com/processing/p5.js) | 教 Claude 用 p5.js、Canvas、three.js 等写生成艺术 |
| [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | [HyperFrames](https://github.com/heygen-com/hyperframes) | 用 HyperFrames 逐帧渲染 |
| [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | [GSAP](https://github.com/greensock/GSAP) | 动效用 GSAP 时间轴 |
| [Content Studio（design-agent）](https://github.com/langchain-ai/design-agent) | [HyperFrames](https://github.com/heygen-com/hyperframes) | 视频部分用 HyperFrames 搭 |
| [code-brand-film](https://github.com/nutllwhy/code-brand-film) | [HyperFrames](https://github.com/heygen-com/hyperframes) | HyperFrames 逐帧渲染 |
| [code-brand-film](https://github.com/nutllwhy/code-brand-film) | [GSAP](https://github.com/greensock/GSAP) | 暂停状态的 GSAP 时间轴驱动画面 |
| [Kalem](https://github.com/leodavincs/kalem) | [Paper.js](https://github.com/paperjs/paper.js) | 自己画出来的线条和草图场景用 Paper.js |
| [Kalem](https://github.com/leodavincs/kalem) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 可选引擎之一 |
| [Kalem](https://github.com/leodavincs/kalem) | [three.js](https://github.com/mrdoob/three.js) | 可选引擎之一 |

<a name="data"></a>

## 数据来源 · 1

用另一个项目提供的数据

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [Hanzi Writer](https://github.com/chanind/hanzi-writer) | [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) | 笔画数据来自 Make Me a Hanzi |

<a name="alt"></a>

## 同类可替换 · 117

做的事情相近，可以互相替换

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [tsParticles](https://github.com/tsparticles/tsparticles) | [particles.js](https://github.com/VincentGarreau/particles.js) <sub>归档</sub> | tsParticles 兼容 particles.js 的配置，可以直接替换 |
| [Babylon.js](https://github.com/BabylonJS/Babylon.js) | [three.js](https://github.com/mrdoob/three.js) | 网页 3D 引擎，功能更全、自带编辑工具 |
| [PlayCanvas](https://github.com/playcanvas/engine) | [three.js](https://github.com/mrdoob/three.js) | 网页 3D 引擎，偏游戏和高斯泼溅 |
| [Konva](https://github.com/konvajs/konva) | [PixiJS](https://github.com/pixijs/pixijs) | 都是 2D Canvas 渲染；Konva 偏交互编辑，PixiJS 偏性能 |
| [Two.js](https://github.com/jonobr1/two.js) | [Paper.js](https://github.com/paperjs/paper.js) | 都是 2D 矢量绘图 API |
| [DOjS](https://github.com/SuperIlu/DOjS) | [p5.js](https://github.com/processing/p5.js) | API 仿照 p5.js，但跑在 MS-DOS 上 |
| [canvas-sketch](https://github.com/mattdesl/canvas-sketch) | [Fragment](https://github.com/raphaelameaume/fragment) | 都是生成艺术的工作流工具 |
| [nannou](https://github.com/nannou-org/nannou) | [openFrameworks](https://github.com/openframeworks/openFrameworks) | 创意编程框架：Rust 版和 C++ 版 |
| [Cinder](https://github.com/cinder/Cinder) | [openFrameworks](https://github.com/openframeworks/openFrameworks) | 都是 C++ 创意编程框架 |
| [OPENRNDR](https://github.com/openrndr/openrndr) | [openFrameworks](https://github.com/openframeworks/openFrameworks) | 创意编程框架：Kotlin 版 |
| [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 都适合讲解动画；Motion Canvas 用 TypeScript、带时间轴编辑器 |
| [Mafs](https://github.com/stevenpetryk/mafs) | [MathBox](https://github.com/unconed/mathbox) <sub>归档</sub> | 都做网页数学可视化；Mafs 偏 2D 交互，MathBox 偏 3D |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | [Remotion](https://github.com/remotion-dev/remotion) | 都把网页渲染成视频；HyperFrames 写 HTML/CSS，Remotion 写 React |
| [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | [Remotion](https://github.com/remotion-dev/remotion) | 都用 TypeScript 写视频 |
| [fframes](https://github.com/dmtrKovalenko/fframes) | [Remotion](https://github.com/remotion-dev/remotion) | 都用代码写视频；fframes 用 Rust + SVG，主打速度 |
| [anime.js](https://github.com/juliangarnier/anime) | [GSAP](https://github.com/greensock/GSAP) | JS 动画引擎，更轻量 |
| [Motion](https://github.com/motiondivision/motion) | [GSAP](https://github.com/greensock/GSAP) | JS / React 动画库 |
| [react-spring](https://github.com/pmndrs/react-spring) | [Motion](https://github.com/motiondivision/motion) | 都是 React 动画库；react-spring 以弹簧物理为主 |
| [dotLottie Web](https://github.com/LottieFiles/dotlottie-web) | [Lottie](https://github.com/airbnb/lottie-web) <sub>归档</sub> | LottieFiles 官方播放器，性能更好 |
| [PAG](https://github.com/Tencent/libpag) | [Lottie](https://github.com/airbnb/lottie-web) <sub>归档</sub> | 腾讯的 AE 动画方案，支持更多 AE 特性 |
| [Rive 运行时](https://github.com/rive-app/rive-wasm) | [Lottie](https://github.com/airbnb/lottie-web) <sub>归档</sub> | 带状态机的交互动画格式 |
| [MoviePy](https://github.com/Zulko/moviepy) | [editly](https://github.com/mifi/editly) <sub>归档</sub> | 都用代码剪辑；MoviePy 写 Python，editly 写 JSON |
| [Butterchurn](https://github.com/jberg/butterchurn) | [projectM](https://github.com/projectM-visualizer/projectm) | 都兼容 MilkDrop 预设；Butterchurn 跑在浏览器里 |
| [MilkDrop 3](https://github.com/milkdrop2077/MilkDrop3) | [projectM](https://github.com/projectM-visualizer/projectm) | MilkDrop 原版的延续 |
| [cool-retro-term](https://github.com/Swordfish90/cool-retro-term) | [ShaderGlass](https://github.com/mausimus/ShaderGlass) | 都能做出 CRT 显示器质感 |
| [Hydra](https://github.com/hydra-synth/hydra) | [cables](https://github.com/cables-gl/cables) | 都做实时视觉；Hydra 写代码，cables 连节点 |
| [TiXL](https://github.com/tixl3d/tixl) | [cables](https://github.com/cables-gl/cables) | 节点式实时动态图形，TiXL 偏桌面端 |
| [Dither3D](https://github.com/runevision/Dither3D) <sub>归档</sub> | [Dithering Shader](https://github.com/niccolofanton/dithering-shader) | 都做 3D 抖动；Dither3D 用于 Unity，另一个用于 R3F |
| [chart.xkcd](https://github.com/timqian/chart.xkcd) | [roughViz](https://github.com/jwilber/roughViz) <sub>归档</sub> | 都是手绘风图表 |
| [Tegaki](https://github.com/gkurt/tegaki) | [Hanzi Writer](https://github.com/chanind/hanzi-writer) | 都是书写动画；Tegaki 支持任意字体 |
| [osci-render](https://github.com/jameshball/osci-render) | [scope-tui](https://github.com/alemidev/scope-tui) | 都和示波器画面有关；osci-render 负责画，scope-tui 负责看 |
| [Particle Life App](https://github.com/tom-mohr/particle-life-app) <sub>归档</sub> | [Particle Life](https://github.com/hunar4321/particle-life) <sub>归档</sub> | 都是粒子生命；particle-life-app 带图形界面 |
| [ALIEN](https://github.com/chrxh/alien) | [Lenia](https://github.com/Chakazul/Lenia) <sub>归档</sub> | 都是人工生命模拟 |
| [Mandelbulber](https://github.com/buddhi1980/mandelbulber2) | [XaoS](https://github.com/xaos-project/XaoS) | 都做分形动画；Mandelbulber 做 3D，XaoS 做 2D 缩放 |
| [Zdog](https://github.com/metafizzy/zdog) <sub>归档</sub> | [Isomer](https://github.com/jdan/isomer) <sub>归档</sub> | 都是轻量伪 3D 图形库 |
| [obelisk.js](https://github.com/nosir/obelisk.js) <sub>归档</sub> | [Isomer](https://github.com/jdan/isomer) <sub>归档</sub> | 都画等距图形；obelisk.js 偏像素风 |
| [Arwes](https://github.com/arwes/arwes) | [Cosmic UI](https://github.com/rizznme/cosmic-ui) | 都是科幻风界面组件 |
| [augmented-ui](https://github.com/propjockey/augmented-ui) <sub>归档</sub> | [Arwes](https://github.com/arwes/arwes) | 纯 CSS 的赛博朋克边框 |
| [AntV L7](https://github.com/antvis/L7) | [deck.gl](https://github.com/visgl/deck.gl) | 都做大规模地图可视化和轨迹动画 |
| [AntV G2](https://github.com/antvis/G2) | [Apache ECharts](https://github.com/apache/echarts) | 国内常用的两个图表库 |
| [Vizzu](https://github.com/vizzuhq/vizzu-lib) | [bar_chart_race](https://github.com/dexplo/bar_chart_race) <sub>归档</sub> | 都做数据动画；Vizzu 擅长图表间变形过渡 |
| [Pyxel](https://github.com/kitao/pyxel) | [TIC-80](https://github.com/nesbox/TIC-80) | 都是复古游戏引擎 / 幻想主机 |
| [WASM-4](https://github.com/aduros/wasm4) | [TIC-80](https://github.com/nesbox/TIC-80) | 都是幻想主机 |
| [LÖVE](https://github.com/love2d/love) | [raylib](https://github.com/raysan5/raylib) | 都是轻量 2D/3D 编程库；LÖVE 写 Lua，raylib 写 C |
| [Proton](https://github.com/drawcall/Proton) | [tsParticles](https://github.com/tsparticles/tsparticles) | 都是网页粒子库 |
| [three.quarks](https://github.com/Alchemist0823/three.quarks) | [three-nebula](https://github.com/creativelifeform/three-nebula) | 都是 three.js 粒子系统 |
| [VHS](https://github.com/charmbracelet/vhs) | [asciinema](https://github.com/asciinema/asciinema) | 都做终端演示；VHS 按脚本自动录制，asciinema 录真实操作 |
| [Terminalizer](https://github.com/faressoft/terminalizer) <sub>归档</sub> | [asciinema](https://github.com/asciinema/asciinema) | 录终端并渲染成 GIF |
| [TerminalTextEffects](https://github.com/ChrisBuilds/terminaltexteffects) | [asciimatics](https://github.com/peterbrittain/asciimatics) | 都是 Python 终端动画库 |
| [ascii-image-converter](https://github.com/TheZoraiz/ascii-image-converter) <sub>归档</sub> | [Chafa](https://github.com/hpjansson/chafa) | 都把图片转成终端字符画 |
| [Slidev](https://github.com/slidevjs/slidev) | [reveal.js](https://github.com/hakimel/reveal.js) | 都用代码写演示；Slidev 写 Markdown + Vue |
| [Animotion](https://github.com/animotionjs/animotion) | [Slidev](https://github.com/slidevjs/slidev) | 用 Svelte 写带动画的演示 |
| [EffectCraft](https://github.com/storytold/effectcraft) | [Natron](https://github.com/NatronGitHub/Natron) | 都是开源合成软件 |
| [Animate](https://github.com/cth9191/animate) | [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 都是让 Claude 按画风写代码出片的工具箱 |
| [Claude Drawing Skill](https://github.com/cloveric/claude-drawing-skill) | [huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | 都是多画风的代码绘画技能 |
| [reanimate](https://github.com/NiazMorshed2007/reanimate) | [motion2code](https://github.com/lovisdotio/motion2code) | 都是用代码逐帧复刻现成动画 |
| [MotionClone](https://github.com/blixvip/MotionClone) | [reanimate](https://github.com/NiazMorshed2007/reanimate) | 都是复刻参考视频 |
| [ranim](https://github.com/AzurIce/ranim) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 受 Manim 启发的 Rust 动画引擎 |
| [animCJK](https://github.com/parsimonhi/animCJK) | [Hanzi Writer](https://github.com/chanind/hanzi-writer) | 都是汉字笔顺动画；animCJK 直接给出 SVG 动画 |
| [heerich](https://github.com/meodai/heerich) | [Isomer](https://github.com/jdan/isomer) <sub>归档</sub> | 都画等距 / 体素图形；heerich 输出 SVG |
| [mapgen4](https://github.com/redblobgames/mapgen4) | [Fantasy Map Generator](https://github.com/Azgaar/Fantasy-Map-Generator) | 都是程序化地图生成 |
| [demoit](https://github.com/dgageot/demoit) | [doitlive](https://github.com/sloria/doitlive) | 都用来做现场代码演示 |
| [doitlive](https://github.com/sloria/doitlive) | [VHS](https://github.com/charmbracelet/vhs) | 都用来录终端演示；doitlive 现场敲，VHS 按脚本自动录 |
| [timg](https://github.com/hzeller/timg) | [video-to-ascii](https://github.com/joelibaceta/video-to-ascii) <sub>归档</sub> | 都在终端里播放视频 |
| [Realtime PyAudio FFT](https://github.com/aiXander/Realtime_PyAudio_FFT) | [Meyda](https://github.com/meyda/meyda) <sub>归档</sub> | 都做音频特征提取；一个 Python，一个 JavaScript |
| [ManimCat](https://github.com/Wing900/ManimCat) | [Generative Manim](https://github.com/marcelo-earth/generative-manim) | 都是一句话让 AI 写 Manim 动画 |
| [Shader Editor](https://github.com/markusfisch/ShaderEditor) | [Shader Toy for VS Code](https://github.com/stevensona/shader-toy) | 都能实时预览 GLSL；一个在安卓手机上，一个在 VS Code 里 |
| [Sandboxels](https://github.com/R74nCom/sandboxels) | [Sandspiel](https://github.com/MaxBittker/sandspiel) | 都是网页落沙沙盒 |
| [The Powder Toy](https://github.com/The-Powder-Toy/The-Powder-Toy) | [Sandspiel](https://github.com/MaxBittker/sandspiel) | 落沙游戏的老前辈，元素和物理更复杂 |
| [TermiSand](https://github.com/BobdaProgrammer/TermiSand) | [termsand](https://github.com/cgsdev0/termsand) | 都是终端里的落沙模拟 |
| [webgl-wind](https://github.com/mapbox/webgl-wind) | [earth](https://github.com/cambecc/earth) <sub>归档</sub> | 都做风场粒子动画 |
| [ntscqt](https://github.com/JargeZ/ntscqt) <sub>归档</sub> | [ntsc-rs](https://github.com/ntsc-rs/ntsc-rs) | 都做 VHS 效果；ntsc-rs 更新更勤 |
| [Retro Crisis 着色器](https://github.com/RetroCrisis/Retro-Crisis-GDV-NTSC) | [libretro GLSL Shaders](https://github.com/libretro/glsl-shaders) | 都是 RetroArch 的复古着色器 |
| [VhsFx](https://github.com/NullTale/VhsFx) | [VHSEffect](https://github.com/zulubo/VHSEffect) <sub>归档</sub> | 都是 Unity 的 VHS 后期 |
| [Oriedita](https://github.com/oriedita/oriedita) | [ORIPA](https://github.com/oripa/oripa) | 都是折痕图编辑器 |
| [OriSim3D](https://github.com/RemiKoutcherawy/OriSim3D-Android) | [Origami Simulator](https://github.com/amandaghassaei/OrigamiSimulator) | 都做折纸折叠模拟；OriSim3D 在安卓上 |
| [Geometrize](https://github.com/Tw1ddle/geometrize) <sub>归档</sub> | [primitive](https://github.com/fogleman/primitive) <sub>归档</sub> | Geometrize 是 primitive 思路的移植版 |
| [Triangula](https://github.com/rh12503/triangula) | [primitive](https://github.com/fogleman/primitive) <sub>归档</sub> | 都用几何图形重构图片 |
| [triangler](https://github.com/tdh8316/triangler) | [Triangula](https://github.com/rh12503/triangula) | 都把图片转成低多边形 |
| [mutracer](https://github.com/pissang/mutracer) | [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) | 都在网页里做路径追踪 |
| [GLSL-PathTracer](https://github.com/knightcrawler25/GLSL-PathTracer) <sub>归档</sub> | [ToyPathTracer](https://github.com/aras-p/ToyPathTracer) <sub>归档</sub> | 都是学习用的路径追踪器 |
| [Strange Attractor Renderer](https://github.com/Icelk/strange-attractor-renderer) | [attractors](https://github.com/vdesmond/attractors) | 都画奇异吸引子 |
| [P(doom) MV（mexicat 版）](https://github.com/mexicat/pdoom-video) | [P(doom) MV](https://github.com/JohnHeibel/PDoomVideo) | 同一首歌，两位作者各自用代码做的 MV |
| [Stellarium Web](https://github.com/Stellarium/stellarium-web-engine) | [遨游太阳系](https://github.com/hyqzz/Solar-Wanderer) | 都在浏览器里渲染天体 |
| [linecast](https://github.com/ashuttl/linecast) | [astroterm](https://github.com/da-luce/astroterm) | 都在终端里画星空 |
| [AquaInkGL](https://github.com/WishMelz/AquaInkGL) | [Shan-Shui-Inf 千里江山](https://github.com/LingDong-/shan-shui-inf) <sub>归档</sub> | 都是网页里的程序化水墨 |
| [NoiseShader](https://github.com/keijiro/NoiseShader) <sub>归档</sub> | [webgl-noise](https://github.com/ashima/webgl-noise) <sub>归档</sub> | 都是噪声着色器函数；NoiseShader 用于 Unity |
| [webgl-noise](https://github.com/ashima/webgl-noise) <sub>归档</sub> | [LYGIA](https://github.com/patriciogonzalezvivo/lygia) | 都提供着色器噪声函数；LYGIA 覆盖更广 |
| [Poiyomi Toon Shader](https://github.com/poiyomi/PoiyomiToonShader) | [UnityChan 卡通着色器](https://github.com/unity3d-jp/UnityChanToonShaderVer2_Project) <sub>归档</sub> | 都是 Unity 卡通着色器 |
| [Unity Toon Shader](https://github.com/Unity-Technologies/com.unity.toonshader) | [UnityChan 卡通着色器](https://github.com/unity3d-jp/UnityChanToonShaderVer2_Project) <sub>归档</sub> | 都是 Unity 的日式卡通着色器 |
| [URP_Toon](https://github.com/ChiliMilk/URP_Toon) <sub>归档</sub> | [URP 卡通着色器示例](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample) | 都是 Unity URP 卡通着色器 |
| [LiliumToonGraph](https://github.com/you-ri/LiliumToonGraph) | [URP 卡通着色器示例](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample) | 都是 Unity URP 卡通着色器 |
| [godot-vrm](https://github.com/V-Sekai/godot-vrm) | [three-vrm](https://github.com/pixiv/three-vrm) | 同一种 VRM 格式；一个用于 Godot，一个用于 three.js |
| [Inferno](https://github.com/twostraws/Inferno) | [SwiftUI Shaders](https://github.com/krispuckett/SwiftUIShaders) | 都是 SwiftUI 的 Metal 着色器合集 |
| [ShaderKit](https://github.com/jamesrochabrun/ShaderKit) | [Inferno](https://github.com/twostraws/Inferno) | 都给 SwiftUI 加 Metal 着色器效果 |
| [AGSL Shader Playground](https://github.com/mejdi14/Android-AGSL-Shader-Playground) | [Shader Editor](https://github.com/markusfisch/ShaderEditor) | 都在安卓上跑着色器 |
| [Shader Lab](https://github.com/basementstudio/shader-lab) | [Paper Shaders](https://github.com/paper-design/shaders) | 都是网页着色器效果工具包 |
| [Universal Transition Shader](https://github.com/cashew-olddew/Universal-Transition-Shader) | [GL Transitions](https://github.com/gl-transitions/gl-transitions) | 都是着色器转场合集；一个用于 Godot |
| [GodotRetro](https://github.com/ahopness/GodotRetro) | [Ultimate Retro Shaders](https://github.com/Zorochase/ultimate-retro-shader-collection) | 都是 Godot 复古着色器 |
| [Godot Ocean FFT](https://github.com/tessarakkt/godot4-oceanfft) <sub>归档</sub> | [Poseidon](https://github.com/owenyuwono/poseidon) | 都用 FFT 做实时海洋 |
| [ShaderMan](https://github.com/smkplus/ShaderMan) <sub>归档</sub> | [Shader Toy for VS Code](https://github.com/stevensona/shader-toy) | 都围绕 Shadertoy 风格着色器 |
| [Liquid Glass for RN](https://github.com/callstack/liquid-glass) | [liquid-dom](https://github.com/AndrewPrifer/liquid-dom) | 都是液态玻璃效果；一个用于 React Native，一个用于网页 |
| [liquidGL](https://github.com/naughtyduk/liquidGL) | [Liquid Glass Studio](https://github.com/iyinchao/liquid-glass-studio) | 都在网页里做液态玻璃 |
| [shuding/liquid-glass](https://github.com/shuding/liquid-glass) | [liquid-dom](https://github.com/AndrewPrifer/liquid-dom) | 都是网页液态玻璃 |
| [AndroidLiquidGlass](https://github.com/Kyant0/AndroidLiquidGlass) | [Cloudy](https://github.com/skydoves/Cloudy) | 都是 Compose 的玻璃效果 |
| [liquid-glass-android](https://github.com/Mortd3kay/liquid-glass-android) <sub>归档</sub> | [AndroidLiquidGlass](https://github.com/Kyant0/AndroidLiquidGlass) | 都是安卓液态玻璃 |
| [WebGL CRT Shader](https://github.com/gingerbeardman/webgl-crt-shader) | [cool-retro-term](https://github.com/Swordfish90/cool-retro-term) | 都做 CRT 显示器质感 |
| [Shader School](https://github.com/stackgl/shader-school) <sub>归档</sub> | [The Book of Shaders](https://github.com/patriciogonzalezvivo/thebookofshaders) | 都是着色器入门教程 |
| [Raymarching Workshop](https://github.com/electricsquare/raymarching-workshop) <sub>归档</sub> | [Bauble](https://github.com/ianthehenry/bauble) | 都围绕 SDF 光线步进 |
| [ManimGX](https://github.com/academa-labs/manimgx) | [Manim 社区版](https://github.com/ManimCommunity/manim) | 沿用 Manim CE 的 API，底层换成 Rust 和 wgpu |
| [manim-web](https://github.com/maloyan/manim-web) | [Manim (3b1b)](https://github.com/3b1b/manim) | Manim 的 TypeScript 移植，不用装 Python |
| [Awesome Opus 5.5 Videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | [代码动画画风提示词](https://github.com/XiaoyeCodes/code-animation-prompts) | 同样收集代码出片的提示词 |
| [Opus 5.5 视频提示词](https://github.com/joeseesun/opus-video-prompts) | [Awesome Opus 5.5 Videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | 中文整理、数量更少，附写法经验 |
| [Infinite](https://github.com/n1m21n/Infinite) | [TiXL](https://github.com/tixl3d/tixl) | 同样是节点式实时视听创作工具 |
| [Oscillody](https://github.com/Akosmo/Oscillody) | [osci-render](https://github.com/jameshball/osci-render) | 同样做示波器风格的音频画面 |
| [Fractal Garden](https://github.com/trebeljahr/fractal-garden) | [XaoS](https://github.com/xaos-project/XaoS) | 同样能实时缩放分形，跑在浏览器里 |
| [react-native-effects](https://github.com/blazejkustra/react-native-effects) | [React Native Skia](https://github.com/wcandillon/react-native-skia) | 同样在 React Native 里写着色器特效，这个用 WebGPU |

<a name="pair"></a>

## 常搭配 · 10

经常一起使用

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [Theatre.js](https://github.com/theatre-js/theatre) <sub>归档</sub> | [three.js](https://github.com/mrdoob/three.js) | 给 three.js 场景做可视化时间轴和镜头动画 |
| [Code Hike](https://github.com/code-hike/codehike) | [Remotion](https://github.com/remotion-dev/remotion) | 代码讲解组件，可在 Remotion 里渲染成视频 |
| [Lottie Skill](https://github.com/diffusionstudio/lottie) | [Lottie](https://github.com/airbnb/lottie-web) <sub>归档</sub> | 让 AI 写出 Lottie 文件，再用 Lottie 播放 |
| [Bonzomatic](https://github.com/Gargaj/Bonzomatic) <sub>归档</sub> | [TIC-80](https://github.com/nesbox/TIC-80) | Demoscene 现场写码比赛常用的两个工具 |
| [Excalidraw Animate](https://github.com/dai-shi/excalidraw-animate) | [Rough.js](https://github.com/rough-stuff/rough) | Excalidraw 的手绘线条由 Rough.js 绘制 |
| [Kalidokit](https://github.com/yeemachine/kalidokit) <sub>归档</sub> | [three-vrm](https://github.com/pixiv/three-vrm) | 用摄像头动作驱动 VRM 角色 |
| [Kalidokit](https://github.com/yeemachine/kalidokit) <sub>归档</sub> | [pixi-live2d-display](https://github.com/guansss/pixi-live2d-display) <sub>归档</sub> | 用摄像头动作驱动 Live2D 角色 |
| [代码动画画风提示词](https://github.com/XiaoyeCodes/code-animation-prompts) | [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 画风提示词库，可以配合画风工具箱使用 |
| [Shader Minifier](https://github.com/laurentlb/shader-minifier) | [Bonzomatic](https://github.com/Gargaj/Bonzomatic) <sub>归档</sub> | Demoscene 着色器常用工具 |
| [FastNoiseLite](https://github.com/Auburn/FastNoiseLite) | [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | 都是程序化生成的基础工具 |

<a name="author"></a>

## 同一作者 · 30

同一个人或团队的作品

| 项目 | 和谁 | 说明 |
| --- | --- | --- |
| [frame.js](https://github.com/mrdoob/frame.js) <sub>归档</sub> | [three.js](https://github.com/mrdoob/three.js) | three.js 作者 mrdoob 写的时间轴编辑器 |
| [p5.js](https://github.com/processing/p5.js) | [Processing](https://github.com/processing/processing4) | 都由 Processing 基金会维护，p5.js 是网页版 |
| [VAP](https://github.com/Tencent/vap) | [PAG](https://github.com/Tencent/libpag) | 都是腾讯开源的动画特效方案 |
| [Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) | [dotLottie Web](https://github.com/LottieFiles/dotlottie-web) | LottieFiles 团队出品 |
| [Lottie Skill](https://github.com/diffusionstudio/lottie) | [Diffusion Studio Core](https://github.com/diffusionstudio/core) <sub>归档</sub> | Diffusion Studio 团队出品 |
| [LYGIA](https://github.com/patriciogonzalezvivo/lygia) | [glslViewer](https://github.com/patriciogonzalezvivo/glslViewer) | Patricio Gonzalez Vivo 的着色器工具链 |
| [glslCanvas](https://github.com/patriciogonzalezvivo/glslCanvas) <sub>归档</sub> | [The Book of Shaders](https://github.com/patriciogonzalezvivo/thebookofshaders) | 《The Book of Shaders》网页示例用 glslCanvas 运行 |
| [glslViewer](https://github.com/patriciogonzalezvivo/glslViewer) | [The Book of Shaders](https://github.com/patriciogonzalezvivo/thebookofshaders) | 同一作者 |
| [Rough Notation](https://github.com/rough-stuff/rough-notation) <sub>归档</sub> | [Rough.js](https://github.com/rough-stuff/rough) | Rough.js 作者的手绘标注库 |
| [fishdraw](https://github.com/LingDong-/fishdraw) <sub>归档</sub> | [Shan-Shui-Inf 千里江山](https://github.com/LingDong-/shan-shui-inf) <sub>归档</sub> | 黄令东（LingDong）的程序化绘画作品 |
| [MarkovJunior](https://github.com/mxgmn/MarkovJunior) | [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | 同一作者的两个程序化生成项目 |
| [AntV L7](https://github.com/antvis/L7) | [AntV G2](https://github.com/antvis/G2) | 蚂蚁 AntV 团队出品 |
| [Logstalgia](https://github.com/acaudwell/Logstalgia) | [Gource](https://github.com/acaudwell/Gource) | 同一作者 |
| [video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | shotcraft 系列：宣传片、口播、讲解、画风样片 |
| [anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) |  |
| [MG Styles 15](https://github.com/Vincentwei1021/mg-styles-15) | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) |  |
| [huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | [huashu-motion](https://github.com/alchaincyf/huashu-motion) | 花叔的动画技能系列 |
| [motion-web](https://github.com/feitangyuan/motion-web) | [onetake](https://github.com/feitangyuan/onetake) | 同一作者 |
| [Athenaion](https://github.com/Leonxlnx/athenaion) | [cinetic](https://github.com/Leonxlnx/cinetic) | 同一作者 |
| [MotionClone](https://github.com/blixvip/MotionClone) | [html-anime](https://github.com/blixvip/html-anime) | 同一作者 |
| [Canvas UI](https://github.com/DavidHDev/canvas-ui) | [React Bits](https://github.com/DavidHDev/react-bits) | React Bits 作者的 WebGL 特效组件 |
| [audioMotion 播放器](https://github.com/hvianna/audioMotion.js) | [audioMotion](https://github.com/hvianna/audioMotion-analyzer) | 同一作者：播放器和频谱分析库 |
| [Kinetograph](https://github.com/0xS4N4TG/kinetograph) | [Papercut Explainer](https://github.com/0xS4N4TG/papercut-explainer) | 同一作者 |
| [L-System Explorer](https://github.com/anvaka/lsystem) | [FieldPlay](https://github.com/anvaka/fieldplay) | 同一作者 anvaka |
| [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase) | [P(doom) MV](https://github.com/JohnHeibel/PDoomVideo) | 同一作者 |
| [glslEditor](https://github.com/patriciogonzalezvivo/glslEditor) <sub>归档</sub> | [glslViewer](https://github.com/patriciogonzalezvivo/glslViewer) | 同一作者 |
| [GLSL Sandbox](https://github.com/mrdoob/glsl-sandbox) | [three.js](https://github.com/mrdoob/three.js) | three.js 作者 mrdoob 的着色器画廊 |
| [Liquid Logo](https://github.com/paper-design/liquid-logo) | [Paper Shaders](https://github.com/paper-design/shaders) | Paper 团队出品 |
| [LUMEN](https://github.com/Leonxlnx/lumenshaders) | [cinetic](https://github.com/Leonxlnx/cinetic) | 同一作者 |
| [lemo-wake](https://github.com/lemomo-ai/lemo-wake) | [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 同一作者，都是让 Claude 用代码出片 |
