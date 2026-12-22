[← 回到图鉴首页](../README.md#index) · [English](shader.en.md)

# 着色器 · 迷幻光影 · Shaders & Psychedelic

<img src="../assets/styles/shader.png" alt="着色器 · 迷幻光影" width="420">

> 程序化光影、噪声、流体渐变、抽象造型

94 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=shader#table-sec) · 相近的画风：[3D 渲染](3d.md)、[液态玻璃 · 玻璃拟态](liquid.md)、[Live Coding · VJ](live.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[The Book of Shaders](https://github.com/patriciogonzalezvivo/thebookofshaders)** | 着色器入门书（有中文版），一步步学写片元着色器。<br><sub>适合：教程</sub> | GLSL<br><sub>见仓库</sub> | 7.1k | 2026‑02 |
| **[LYGIA](https://github.com/patriciogonzalezvivo/lygia)** | 大型着色器函数库：噪声、光照、颜色、滤镜，搭迷幻画面的积木。<br><sub>适合：特效素材</sub><br><sub>⚠️ 非商用免费；商用需要另外获得授权。</sub> | GLSL / HLSL / WGSL<br><sub>Prosperity（非商用）</sub> | 3.6k | 2026‑12 |
| **[Paper Shaders](https://github.com/paper-design/shaders)** | Paper 团队的着色器组件：网格渐变、颗粒、金属光泽等，零依赖。<br><sub>适合：背景素材 · 网页</sub> | TypeScript<br><sub>Apache-2.0</sub> | 4.2k | 2026‑12 |
| **[ShaderGradient](https://github.com/ruucm/shadergradient)** | 可调参数的动态 3D 渐变，近年很流行的流体渐变画风。<br><sub>适合：背景素材</sub> | TypeScript<br><sub>见仓库</sub> | 3.4k | 2026‑09 |
| **[TypeGPU](https://github.com/software-mansion/TypeGPU)** | 用 TypeScript 写 WebGPU 着色器的工具包，类型安全，网页和 React Native 都能用。<br><sub>适合：WebGPU 着色器</sub> | TypeScript / WebGPU<br><sub>MIT</sub> | 3.4k | 2026‑12 |
| **[Shaders](https://github.com/shader-effects-inc/shaders)** | WebGPU 特效组件，支持 React、Vue、Svelte、Solid 等框架。<br><sub>适合：网页特效</sub> | TypeScript<br><sub>MIT</sub> | 6.2k | 2026‑12 |

## 其他在更新的工具 · 84

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[three.js](https://github.com/mrdoob/three.js)** | 网页 3D 的事实标准：场景、材质、粒子、后期处理都有，案例极多。<br><sub>适合：MV · 网页 3D · 也在：[3D 渲染](../styles/3d.md)、[粒子 · 流体 · 物理](../styles/particle.md)</sub> | JavaScript<br><sub>MIT</sub> | 122k | 2026‑12 |
| **[React Bits](https://github.com/DavidHDev/react-bits)** | 大量带动画的 React 组件：文字特效、动态背景、交互动效，复制即用。<br><sub>适合：网页动效 · 素材 · 也在：[扁平 MG 动效](../styles/mg.md)、[动态文字 · 歌词](../styles/type.md)</sub> | React<br><sub>见仓库</sub> | 54.7k | 2026‑12 |
| **[React Native Skia](https://github.com/wcandillon/react-native-skia)** | 在 React Native 里用 Skia 画高性能 2D 图形和动画，支持运行时着色器。<br><sub>适合：手机动效 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | React Native<br><sub>MIT</sub> | 8.8k | 2026‑12 |
| **[URP 卡通着色器示例](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample)** | Unity URP 的卡通光照着色器示例，二次元角色描边、色阶阴影的入门范本。<br><sub>适合：二次元渲染 · 也在：[二次元 · MMD · VRM](../styles/anime.md)</sub> | Unity HLSL<br><sub>MIT</sub> | 7.9k | 2026‑07 |
| **[Canvas UI](https://github.com/DavidHDev/canvas-ui)** | 在真实网页界面上叠加 WebGL 流体、着色器和 3D 特效的组件库。<br><sub>适合：网页特效 · 也在：[粒子 · 流体 · 物理](../styles/particle.md)</sub> | TypeScript<br><sub>见仓库</sub> | 6k | 2026‑12 |
| **[glslViewer](https://github.com/patriciogonzalezvivo/glslViewer)** | 命令行着色器查看器，可以把 shader 作品录成帧序列，适合把 Shadertoy 式画面做成视频。<br><sub>适合：MV · 特效素材</sub> | GLSL / C++<br><sub>BSD-3-Clause</sub> | 5.4k | 2026‑12 |
| **[TiXL](https://github.com/tixl3d/tixl)** | 原 Tooll3，开源实时动态图形软件，节点加时间轴，常用于音乐视频和现场演出。<br><sub>适合：MV · 现场演出 · 也在：[Live Coding · VJ](../styles/live.md)、[3D 渲染](../styles/3d.md)</sub> | 节点连线 / C#<br><sub>MIT</sub> | 5.3k | 2026‑12 |
| **[Orillusion](https://github.com/Orillusion/orillusion)** | 国人团队开发的纯 WebGPU 网页 3D 引擎。<br><sub>适合：网页 3D · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript / WebGPU<br><sub>MIT</sub> | 5.2k | 2026‑12 |
| **[projectM](https://github.com/projectM-visualizer/projectm)** | 开源的 MilkDrop 兼容可视化引擎，可嵌入播放器或做 MV 背景。<br><sub>适合：音乐可视化 · MV · 也在：[音乐可视化](../styles/audio.md)</sub> | C++<br><sub>LGPL-2.1</sub> | 4.7k | 2026‑12 |
| **[Godot Shaders](https://github.com/gdquest-demos/godot-shaders)** | GDQuest 整理的 Godot 2D / 3D 着色器大合集，溶解、描边、水面、像素化都有。<br><sub>适合：着色器合集 · 也在：[3D 渲染](../styles/3d.md)、[像素 · 复古](../styles/pixel.md)</sub> | Godot Shader<br><sub>见仓库</sub> | 4.3k | 2026‑11 |
| **[Burn My Windows](https://github.com/Schneegans/Burn-My-Windows)** | 关窗口时让它烧掉、碎成玻璃、化成绿色字符雨，三十来种效果，录屏能当转场。<br><sub>适合：转场素材 · 桌面录屏 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub><br><sub>⚠️ 只支持 Linux 的 GNOME 和 KDE 桌面。</sub> | JavaScript / GLSL<br><sub>GPL-3.0</sub> | 3.1k | 2026‑11 |
| **[gl-react](https://github.com/gre/gl-react)** | 用 React 组件的方式编写、组合 WebGL 着色器，React Native 也能用。<br><sub>适合：React 着色器</sub> | TypeScript<br><sub>MIT</sub> | 3k | 2026‑12 |
| **[Inferno](https://github.com/twostraws/Inferno)** | 给 SwiftUI 用的 Metal 着色器合集：火焰、水波、像素化、光泽扫过等，手机 App 直接可用。<br><sub>适合：App 动效 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub> | Swift / Metal（iOS）<br><sub>见仓库</sub> | 2.9k | 2026‑05 |
| **[vgpu](https://github.com/vercel-labs/vgpu)** | Vercel 的轻量 WebGPU 库：WGSL 着色器像 TS 模块一样导入，同一份代码可在浏览器和无头 Node 里渲染。<br><sub>适合：WebGPU 特效 · 网页 3D · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript / WGSL<br><sub>MIT</sub> | 2.9k | 2026‑12 |
| **[Hydra](https://github.com/hydra-synth/hydra)** | 浏览器里的实时视频合成器，模仿模拟信号合成器，几行代码就能出反馈、扭曲、色彩迷幻的画面。<br><sub>适合：现场 VJ · MV · 也在：[Live Coding · VJ](../styles/live.md)、[故障 · 后期特效](../styles/glitch.md)</sub><br><sub>⚠️ AGPL-3.0：用在对外提供的网络服务里时，需要公开修改后的源码。</sub> | JavaScript<br><sub>AGPL-3.0</sub> | 2.8k | 2026‑04 |
| **[ModernGL](https://github.com/moderngl/moderngl)** | 在 Python 里跑 OpenGL 着色器，不开窗口也能渲染，适合把着色器画面一帧帧存下来。<br><sub>适合：着色器渲染 · 也在：[3D 渲染](../styles/3d.md)</sub> | Python / C<br><sub>MIT</sub> | 2.4k | 2026‑12 |
| **[GLSL Studies](https://github.com/gokayfem/glsl-studies)** | 一千段会动的着色器小品：地形、织物、毛发、齿轮都有，点开就能播，代码随便翻。<br><sub>适合：着色器素材 · 学习 · 也在：[程序化生成 · 波函数坍缩](../styles/procgen.md)</sub> | GLSL<br><sub>MIT</sub> | 2.3k | 2026‑12 |
| **[Butterchurn](https://github.com/jberg/butterchurn)** | WebGL 版 MilkDrop 音乐可视化，自带大量经典迷幻预设。<br><sub>适合：音乐可视化 · MV · 也在：[音乐可视化](../styles/audio.md)</sub> | JavaScript<br><sub>MIT</sub> | 2k | 2026‑04 |
| **[Poiyomi Toon Shader](https://github.com/poiyomi/PoiyomiToonShader)** | 功能很全的 Unity 卡通着色器，VRChat 角色常用。<br><sub>适合：二次元渲染 · 也在：[二次元 · MMD · VRM](../styles/anime.md)</sub> | Unity<br><sub>MIT</sub> | 1.7k | 2026‑12 |
| **[GLSL Sandbox](https://github.com/mrdoob/glsl-sandbox)** | three.js 作者做的着色器编辑器和作品画廊，打开就能改代码看效果。<br><sub>适合：着色器画廊 · 也在：[Live Coding · VJ](../styles/live.md)</sub> | JavaScript<br><sub>MIT</sub> | 1.7k | 2026‑08 |
| **[Unity Toon Shader](https://github.com/Unity-Technologies/com.unity.toonshader)** | Unity 官方的卡通着色器，做日式动画风格的角色和场景。<br><sub>适合：二次元渲染 · 也在：[二次元 · MMD · VRM](../styles/anime.md)</sub> | Unity<br><sub>见仓库</sub> | 1.6k | 2026‑12 |
| **[Liquid Logo](https://github.com/paper-design/liquid-logo)** | Paper 团队的小工具：把 Logo 变成流动的液态金属动画。<br><sub>适合：Logo 动效 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)、[扁平 MG 动效](../styles/mg.md)</sub> | TypeScript<br><sub>见仓库</sub> | 1.6k | 2026‑04 |
| **[DepthFlow](https://github.com/BrokenSource/DepthFlow)** | 把一张照片变成有前后层次、镜头会晃动的视频，可以首尾循环。<br><sub>适合：照片动效 · 循环背景 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 会用深度估计模型算远近，画面由着色器渲染，不生成新图。</sub> | Python / GLSL<br><sub>AGPL-3.0</sub> | 1.6k | 2026‑11 |
| **[MilkDrop 3](https://github.com/milkdrop2077/MilkDrop3)** | MilkDrop 的延续版本，支持任意音源、双预设混合等新功能。<br><sub>适合：音乐可视化 · 也在：[音乐可视化](../styles/audio.md)</sub> | C++（Windows）<br><sub>见仓库</sub> | 1.6k | 2026‑09 |
| **[GLSL 入门大全](https://github.com/wshxbqq/GLSL-Card)** | 国人整理的 GLSL 着色器语言入门大全，函数和用法按卡片列出来。<br><sub>适合：中文教程</sub><br><sub>⚠️ 2019 年后未更新。</sub> | GLSL<br><sub>MIT</sub> | 1.5k | 2026‑11 |
| **[libretro GLSL Shaders](https://github.com/libretro/glsl-shaders)** | RetroArch 的着色器合集：CRT 扫描线、像素放大等复古显示效果。<br><sub>适合：复古后期 · 也在：[像素 · 复古](../styles/pixel.md)、[VHS · 模拟信号](../styles/vhs.md)</sub> | GLSL<br><sub>见仓库</sub> | 1.3k | 2026‑12 |
| **[shuding/liquid-glass](https://github.com/shuding/liquid-glass)** | 复制粘贴就能用的液态玻璃着色器，用 SVG 滤镜实现。<br><sub>适合：液态玻璃 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub> | SVG / JS<br><sub>MIT</sub> | 1.3k | 2026‑03 |
| **[PixiJS Filters](https://github.com/pixijs/filters)** | PixiJS 社区滤镜合集：故障、辉光、像素化、CRT 等几十种效果。<br><sub>适合：2D 特效 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub> | TypeScript<br><sub>MIT</sub> | 1.2k | 2026‑12 |
| **[liquidGL](https://github.com/naughtyduk/liquidGL)** | 网页液态玻璃效果，WebGL 和 WebGPU 实现。<br><sub>适合：液态玻璃 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub> | WebGL / WebGPU<br><sub>见仓库</sub> | 1.2k | 2026‑10 |
| **[twigl](https://github.com/doxas/twigl)** | 极简 GLSL 在线编辑器，日本「推特 GLSL」圈常用，可以导出 GIF 和视频。<br><sub>适合：短片 · GIF · 也在：[Live Coding · VJ](../styles/live.md)</sub> | GLSL<br><sub>MIT</sub> | 1.1k | 2026‑03 |
| **[Shader Editor](https://github.com/markusfisch/ShaderEditor)** | 在安卓手机上写 GLSL 着色器，可以直接设成动态壁纸。<br><sub>适合：手机写着色器</sub> | Java（安卓）<br><sub>MIT</sub> | 1.1k | 2026‑12 |
| **[Radiant](https://github.com/pbakaus/radiant)** | 精选的生成式着色器艺术合集，每件作品都能直接在网页里跑。<br><sub>适合：着色器艺术 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | GLSL / WebGL<br><sub>MIT</sub> | 1.1k | 2026‑09 |
| **[Godot Realistic Water](https://github.com/godot-extended-libraries/godot-realistic-water)** | Godot 的写实水面着色器。<br><sub>适合：水面 · 也在：[3D 渲染](../styles/3d.md)</sub> | Godot Shader<br><sub>见仓库</sub> | 1k | 2026‑04 |
| **[Fragment](https://github.com/raphaelameaume/fragment)** | 新一代创意编程工具包，热更新、参数面板、导出帧序列都内置好了。<br><sub>适合：生成艺术 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub><br><sub>⚠️ 仍在 alpha 阶段。</sub> | JavaScript<br><sub>MIT</sub> | 956 | 2026‑12 |
| **[living-ascii](https://github.com/yusen-dev/living-ascii)** | 丢一张图进去，变成像草一样随风摆的字符画，能导出首尾接得上的 MP4。<br><sub>适合：循环背景 · 封面动图 · 也在：[ASCII · 终端](../styles/ascii.md)、[流场 · 风场](../styles/flow.md)</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 921 | 2026‑11 |
| **[Liquid Glass Studio](https://github.com/iyinchao/liquid-glass-studio)** | 国人作品：在网页里复刻苹果液态玻璃界面，可以实时调折射、色散、高光。<br><sub>适合：液态玻璃 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub> | WebGL2 / WebGPU<br><sub>MIT</sub> | 906 | 2026‑12 |
| **[Shader Park](https://github.com/shader-park/shader-park-core)** | 用类 JS 语法写 SDF 着色器，做出雕塑感的 3D 抽象造型。<br><sub>适合：MV · 生成艺术 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>MIT</sub> | 834 | 2026‑10 |
| **[GodotRetro](https://github.com/ahopness/GodotRetro)** | Godot 的复古后期效果包：CRT、VHS、抖动、像素化。<br><sub>适合：复古后期 · 也在：[像素 · 复古](../styles/pixel.md)、[VHS · 模拟信号](../styles/vhs.md)</sub> | Godot Shader<br><sub>见仓库</sub> | 831 | 2026‑07 |
| **[orb](https://github.com/LerSent001/orb)** | 国人作品：实时 WebGPU 液态玻璃球编辑器，可导出到网页或 SwiftUI / Metal。<br><sub>适合：液态玻璃球 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub> | WebGPU<br><sub>MIT</sub> | 772 | 2026‑10 |
| **[Shader Lab](https://github.com/basementstudio/shader-lab)** | 创建、叠加、做动画的着色器工具包，可以把多个效果像图层一样组合。<br><sub>适合：着色器动效 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | TypeScript<br><sub>Apache-2.0</sub> | 741 | 2026‑11 |
| **[LiquidGlass](https://github.com/ybouane/liquidglass)** | 网页液态玻璃效果库：用 WebGL 着色器给任意元素加折射、模糊、色散和高光。<br><sub>适合：液态玻璃 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub> | TypeScript / WebGL<br><sub>MIT</sub> | 741 | 2026‑09 |
| **[shadplay](https://github.com/alphastrata/shadplay)** | 实时 WGSL 着色器可视化工具，边写边看，学着色器很方便。<br><sub>适合：着色器练习 · 也在：[Live Coding · VJ](../styles/live.md)</sub> | Rust / WGSL<br><sub>MIT</sub> | 735 | 2026‑10 |
| **[Shader Toy for VS Code](https://github.com/stevensona/shader-toy)** | 在 VS Code 里实时预览 Shadertoy 风格的 GLSL 着色器。<br><sub>适合：着色器开发</sub> | TypeScript<br><sub>MIT</sub> | 724 | 2026‑07 |
| **[Fabric](https://github.com/Fabric-Project/Fabric)** | 继承 Quartz Composer 思路的节点式创意编程工具，用 Metal 渲染 3D、图像特效和音频反应场景。<br><sub>适合：实时视觉 · 节点创作 · 也在：[Live Coding · VJ](../styles/live.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 只支持 macOS 15 及以上。</sub> | Swift（Metal）<br><sub>BSD-3-Clause</sub> | 617 | 2026‑12 |
| **[LiliumToonGraph](https://github.com/you-ri/LiliumToonGraph)** | 用 Shader Graph 做的 Unity URP 卡通着色器。<br><sub>适合：二次元渲染 · 也在：[二次元 · MMD · VRM](../styles/anime.md)</sub> | Unity Shader Graph<br><sub>MIT</sub> | 607 | 2026‑11 |
| **[Bauble](https://github.com/ianthehenry/bauble)** | 用 Lisp 和数学做 3D 艺术的游乐场，背后是有向距离场光线步进。<br><sub>适合：3D 数学艺术 · 也在：[3D 渲染](../styles/3d.md)、[生成艺术 · 几何](../styles/gen.md)</sub> | Janet（Lisp）<br><sub>MIT</sub> | 602 | 2026‑05 |
| **[shader-doodle](https://github.com/mmmerl/shader-doodle)** | 写着色器、显示着色器的网页组件，一个标签就能把 Shadertoy 风格代码放进网页。<br><sub>适合：网页着色器</sub> | Web Component<br><sub>MIT</sub> | 592 | 2026‑09 |
| **[Shader Minifier](https://github.com/laurentlb/shader-minifier)** | 把 GLSL / HLSL 代码压缩到最小，4KB、64KB 小体积 demo 的必备工具。<br><sub>适合：Demoscene · 也在：[Demoscene 演示场景](../styles/demoscene.md)</sub> | F#<br><sub>Apache-2.0</sub> | 589 | 2026‑12 |
| **[cables](https://github.com/cables-gl/cables)** | 节点式可视化编程平台，在浏览器里连线做实时 WebGL 画面，常用于 MV 和演出视觉。<br><sub>适合：MV · 现场演出 · 也在：[Live Coding · VJ](../styles/live.md)、[3D 渲染](../styles/3d.md)</sub> | 节点连线 / JS<br><sub>见仓库</sub> | 583 | 2026‑12 |
| **[Glass SDK Liquid Glass](https://github.com/Glass-HQ/liquid-glass)** | 给 React、网页和 Electron 用的液态玻璃材质和控件，用 WebGPU 实时折射背后的内容，分亮暗两种外观。<br><sub>适合：液态玻璃 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub><br><sub>⚠️ 需要 WebGPU，Safari 上有已知的渲染问题。</sub> | TypeScript / WebGPU<br><sub>MIT</sub> | 574 | 2026‑12 |
| **[Universal Transition Shader](https://github.com/cashew-olddew/Universal-Transition-Shader)** | 把常见转场效果做进一个 Godot 着色器里。<br><sub>适合：转场 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub> | Godot Shader<br><sub>CC0-1.0</sub> | 536 | 2026‑03 |
| **[Beam](https://github.com/doodlewind/beam)** | 国人作者的轻量 WebGPU 库，用很少的代码搭着色器渲染流程。<br><sub>适合：着色器渲染</sub> | JavaScript / WebGPU<br><sub>见仓库</sub> | 527 | 2026‑09 |
| **[Learn wgpu 中文版](https://github.com/jinleili/learn-wgpu-zh)** | wgpu 图形编程教程的中文版，从三角形一路讲到着色器和计算管线。<br><sub>适合：中文教程 · 也在：[3D 渲染](../styles/3d.md)</sub> | Rust / WGSL<br><sub>MIT</sub> | 511 | 2026‑12 |
| **[ShaderKit](https://github.com/jamesrochabrun/ShaderKit)** | 可组合的 Metal 着色器和 SwiftUI 全息界面效果。<br><sub>适合：App 动效 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub> | Swift / Metal（iOS）<br><sub>MIT</sub> | 494 | 2026‑08 |
| **[Retro Crisis 着色器](https://github.com/RetroCrisis/Retro-Crisis-GDV-NTSC)** | RetroArch 的 CRT 着色器预设合集，基于 Guest Advanced NTSC，复刻各种老电视的画面。<br><sub>适合：CRT 后期 · 也在：[VHS · 模拟信号](../styles/vhs.md)、[像素 · 复古](../styles/pixel.md)</sub> | Slang Shader<br><sub>GPL-3.0</sub> | 487 | 2026‑09 |
| **[liquid_glass_renderer](https://github.com/whynotmake-it/flutter_liquid_glass)** | Flutter 的液态玻璃渲染包，用片元着色器做折射、融合和光照，不少 Flutter 玻璃组件库都基于它。<br><sub>适合：液态玻璃 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub> | Dart（Flutter）<br><sub>Apache-2.0</sub> | 467 | 2026‑11 |
| **[Svader](https://github.com/sockmaster27/svader)** | 用 GPU 着色器渲染的 Svelte 组件。<br><sub>适合：网页着色器</sub> | Svelte<br><sub>MIT</sub> | 467 | 2026‑12 |
| **[react-native-effects](https://github.com/blazejkustra/react-native-effects)** | React Native 的 WebGPU 着色器效果组件：极光、液态金属、熔岩灯、CRT 关机等，也能自己写 WGSL。<br><sub>适合：App 动效背景</sub><br><sub>⚠️ 仍是实验版本，API 可能变动。</sub> | TypeScript / WGSL<br><sub>MIT</sub> | 397 | 2026‑11 |
| **[AquaInkGL](https://github.com/WishMelz/AquaInkGL)** | 国人作品：WebGL 实现的水墨画背景特效，墨色在宣纸上晕开流动。<br><sub>适合：水墨背景 · 也在：[水墨 · 水彩](../styles/ink.md)</sub> | WebGL<br><sub>见仓库</sub> | 387 | 2025‑12 |
| **[LUMEN](https://github.com/Leonxlnx/lumenshaders)** | 生成式着色器工作室：9 种 WebGL2 艺术模式，可以混合风格、导出无缝循环。<br><sub>适合：着色器艺术 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | WebGL2<br><sub>MIT</sub> | 376 | 2026‑06 |
| **[Godot VFX Library](https://github.com/haowg/GODOT-VFX-LIBRARY)** | Godot 4 的粒子特效和着色器合集。<br><sub>适合：特效素材 · 也在：[粒子 · 流体 · 物理](../styles/particle.md)</sub> | Godot<br><sub>MIT</sub> | 367 | 2026‑01 |
| **[RayTK](https://github.com/t3kt/raytk)** | TouchDesigner 的光线步进着色器工具包，用节点搭 SDF 场景。<br><sub>适合：光线步进 · 也在：[Live Coding · VJ](../styles/live.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 需要 TouchDesigner（商业软件，有免费版）。</sub> | TouchDesigner<br><sub>见仓库</sub> | 362 | 2026‑02 |
| **[SwiftUI Shaders](https://github.com/krispuckett/SwiftUIShaders)** | 41 个可直接用在 SwiftUI 里的 Metal 着色器：全息箔、万花筒、磁力扭曲等，适合手机 App 动效。<br><sub>适合：App 动效 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub> | Swift（iOS）<br><sub>MIT</sub> | 356 | 2026‑09 |
| **[Plasma UI](https://github.com/CruxGarden/plasma-ui)** | 像液体一样的 React 面板：WebGL 渲染，碰到一起会像水滴一样融合，并折射背后的内容。<br><sub>适合：液态玻璃 · 交互界面 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)</sub><br><sub>⚠️ 1.0 之前的版本，很吃 GPU，手机上表现一般。</sub> | TypeScript（React / WebGL）<br><sub>MIT</sub> | 352 | 2026‑12 |
| **[ShaderMania](https://github.com/markusmoenig/ShaderMania)** | macOS 和 iPadOS 上的 Metal 片元着色器编辑器。<br><sub>适合：着色器编辑器</sub> | Swift（macOS / iPad）<br><sub>MIT</sub> | 350 | 2026‑05 |
| **[Ultimate Retro Shaders](https://github.com/Zorochase/ultimate-retro-shader-collection)** | Godot 4 的复古着色器合集，做出 PS1、N64 时代的抖动、低多边形、贴图摇晃质感。<br><sub>适合：PS1 复古 3D · 也在：[像素 · 复古](../styles/pixel.md)、[3D 渲染](../styles/3d.md)</sub> | Godot Shader<br><sub>MIT</sub> | 349 | 2026‑08 |
| **[Sketch](https://github.com/spite/sketch)** | 一组把三维模型画成素描的实验：交叉排线、铜版雕刻这一类，都是着色器实时画出来的。<br><sub>适合：着色器素材 · 学习 · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 337 | 2026‑08 |
| **[Poseidon](https://github.com/owenyuwono/poseidon)** | GPU 驱动的实时 FFT 海洋，three.js + WebGPU。<br><sub>适合：海洋 · 也在：[3D 渲染](../styles/3d.md)</sub> | three.js / TSL<br><sub>MIT</sub> | 330 | 2026‑08 |
| **[Singularity](https://github.com/MisterPrada/singularity)** | 用 three.js 着色语言 TSL 写的黑洞，WebGPU / WebGL 都能跑。<br><sub>适合：宇宙特效 · 也在：[星空 · 宇宙](../styles/space.md)</sub> | three.js / TSL<br><sub>见仓库</sub> | 324 | 2026‑02 |
| **[Natural Disasters](https://github.com/Token-Gremlin/natural-disasters)** | 浏览器里全程序化的电影感海洋和极端天气模拟：风暴、海浪、龙卷风。<br><sub>适合：天气特效 · 也在：[粒子 · 流体 · 物理](../styles/particle.md)、[3D 渲染](../styles/3d.md)</sub> | WebGPU<br><sub>MIT</sub> | 319 | 2026‑09 |
| **[ShaderToy 浏览器插件](https://github.com/patuwwy/ShaderToy-Chrome-Plugin)** | 给 shadertoy.com 加功能的浏览器插件：调分辨率、录制、慢放等。<br><sub>适合：Shadertoy 增强</sub> | JavaScript<br><sub>见仓库</sub> | 316 | 2026‑12 |
| **[AGSL Shader Playground](https://github.com/mejdi14/Android-AGSL-Shader-Playground)** | 安卓 AGSL 着色器效果库，给 App 加流光、波纹、渐变等动效。<br><sub>适合：App 动效</sub> | Kotlin（安卓）<br><sub>MIT</sub> | 313 | 2026‑11 |
| **[Dithering Shader](https://github.com/niccolofanton/dithering-shader)** | React Three Fiber 的实时 Bayer 抖动后期效果，把 3D 场景变成复古抖动画面。<br><sub>适合：3D 后期 · 也在：[抖动 · 1-bit](../styles/dither.md)、[3D 渲染](../styles/3d.md)</sub> | React / TS<br><sub>MIT</sub> | 302 | 2026‑09 |
| **[TSL Textures](https://github.com/boytchev/tsl-textures)** | three.js 着色语言 TSL 的程序化纹理合集：大理石、木纹、云、星空。<br><sub>适合：程序化纹理 · 也在：[程序化生成 · 波函数坍缩](../styles/procgen.md)</sub> | three.js / TSL<br><sub>MIT</sub> | 299 | 2026‑12 |
| **[Geiss](https://github.com/geissomatik/geiss)** | Winamp 年代的经典迷幻可视化，颜色跟着音乐流动扭曲，现在能看源码自己编译。<br><sub>适合：音乐可视化 · 屏保 · 也在：[音乐可视化](../styles/audio.md)</sub><br><sub>⚠️ 只支持 Windows。</sub> | C++<br><sub>BSD-3-Clause</sub> | 284 | 2026‑10 |
| **[Radiance](https://github.com/zbanks/radiance)** | 给 VJ 用的视频艺术软件：节拍检测、着色器效果链、GIF 和视频素材混合。<br><sub>适合：VJ · 也在：[Live Coding · VJ](../styles/live.md)、[音乐可视化](../styles/audio.md)</sub> | C++<br><sub>见仓库</sub> | 249 | 2026‑04 |
| **[three-good-godrays](https://github.com/Ameobea/three-good-godrays)** | three.js 的屏幕空间光线步进体积光（丁达尔光）。<br><sub>适合：3D 后期 · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript<br><sub>见仓库</sub> | 242 | 2026‑11 |
| **[Cuneus](https://github.com/altunenes/cuneus)** | 写计算着色器出画面的工具：改完代码马上看到，黏菌、黑洞、流体都有现成例子，还能对着音乐逐帧导出。<br><sub>适合：着色器素材 · 音乐可视化 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | Rust（WGSL）<br><sub>MIT</sub> | 215 | 2026‑11 |
| **[retrace.gl](https://github.com/stasilo/retrace.gl)** | 用代码定义有向距离场 CSG 形体，光线追踪渲染后可以导出。<br><sub>适合：光追 3D · 也在：[写实光追](../styles/raytrace.md)、[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>GPL-3.0</sub> | 197 | 2026‑10 |
| **[WebGL CRT Shader](https://github.com/gingerbeardman/webgl-crt-shader)** | 可调参数的网页 CRT 着色器：扫描线、屏幕弯曲、荧光残影。<br><sub>适合：CRT 后期 · 也在：[VHS · 模拟信号](../styles/vhs.md)</sub> | WebGL<br><sub>MIT</sub> | 186 | 2026‑01 |
| **[Black Hole](https://github.com/ibra-kdbra/black-hole)** | three.js 和 GLSL 着色器做的黑洞和吸积盘。<br><sub>适合：宇宙特效 · 也在：[星空 · 宇宙](../styles/space.md)</sub> | three.js / GLSL<br><sub>MIT</sub> | 115 | 2026‑12 |
| **[ditherwave](https://github.com/sahilsaini5/ditherwave)** | 不到 8KB 的 WebGL2 抖动组件：Bayer、半调、ASCII、误差扩散。<br><sub>适合：网页特效 · 也在：[抖动 · 1-bit](../styles/dither.md)</sub> | React / WebGL2<br><sub>MIT</sub> | 92 | 2026‑04 |
| **[MinimalGL](https://github.com/yosshin4004/minimal_gl)** | 做 4KB 小短片的工具：画面和声音各写一个着色器，边改边看，打包成单个 exe，也能存成连续图片再合成视频。<br><sub>适合：4KB 小短片 · 也在：[Demoscene 演示场景](../styles/demoscene.md)</sub><br><sub>⚠️ 只支持 Windows，打包要装 Visual Studio；文档是日文。</sub> | C / GLSL（Windows）<br><sub>Apache-2.0</sub> | 83 | 2026‑12 |
| **[Galaxy Shader](https://github.com/AmitDigga/threejs-galaxy-shader)** | 高性能的 three.js 星系着色器，可调颜色、旋臂和黑洞效果。<br><sub>适合：星系特效 · 也在：[星空 · 宇宙](../styles/space.md)、[粒子 · 流体 · 物理](../styles/particle.md)</sub> | three.js<br><sub>MIT</sub> | 73 | 2026‑03 |

## 让 AI 写代码的技能和作品 · 4

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Shader Skills](https://github.com/gokayfem/shader-skills)** | 给 AI 编程助手的 GLSL / Shadertoy 技能，附 186 个着色器函数。<br><sub>适合：着色器</sub> | GLSL<br><sub>MIT</sub> | 1.4k | 2026‑12 |
| **[motion-anything](https://github.com/nexu-io/motion-anything)** | 用一句话描述感觉，AI 生成动效页面和发布视频；自带可直接复用的着色器、Canvas 和动态文字配方。<br><sub>适合：动效页面 · 发布片 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | JavaScript<br><sub>Apache-2.0</sub> | 1.2k | 2026‑11 |
| **[make-the-film](https://github.com/JamesDimachkie/make-the-film)** | 只有 57 行的技能：让 AI 从零写渲染器和配乐，水墨、体素、黏土、毛发都试过。<br><sub>适合：短片 · 也在：[生成艺术 · 几何](../styles/gen.md)、[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 复杂画面建议用 NVIDIA 显卡，没有显卡也能做 2D 和像素。</sub> | Python / GLSL<br><sub>Apache-2.0</sub> | 977 | 2026‑12 |
| **[Three.js Cinematic Skill](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)** | 给 AI 编程助手一张图，搭出电影感的 three.js 场景：体积云、逆光、胶片镜头质感，再逐帧渲染成 4K 视频。<br><sub>适合：电影感短片 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 可选：让生图模型重画关键帧当对照，成片画面仍由 three.js 渲染。示例用了少量 CC0 贴图，配乐由 ElevenLabs 生成。</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 406 | 2026‑12 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [Butterchurn](https://github.com/jberg/butterchurn) ↔ [projectM](https://github.com/projectM-visualizer/projectm)：都兼容 MilkDrop 预设；Butterchurn 跑在浏览器里
- [MilkDrop 3](https://github.com/milkdrop2077/MilkDrop3) ↔ [projectM](https://github.com/projectM-visualizer/projectm)：MilkDrop 原版的延续
- [Hydra](https://github.com/hydra-synth/hydra) ↔ [cables](https://github.com/cables-gl/cables)：都做实时视觉；Hydra 写代码，cables 连节点
- [TiXL](https://github.com/tixl3d/tixl) ↔ [cables](https://github.com/cables-gl/cables)：节点式实时动态图形，TiXL 偏桌面端
- [Shader Editor](https://github.com/markusfisch/ShaderEditor) ↔ [Shader Toy for VS Code](https://github.com/stevensona/shader-toy)：都能实时预览 GLSL；一个在安卓手机上，一个在 VS Code 里
- [Retro Crisis 着色器](https://github.com/RetroCrisis/Retro-Crisis-GDV-NTSC) ↔ [libretro GLSL Shaders](https://github.com/libretro/glsl-shaders)：都是 RetroArch 的复古着色器
- [LiliumToonGraph](https://github.com/you-ri/LiliumToonGraph) ↔ [URP 卡通着色器示例](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample)：都是 Unity URP 卡通着色器
- [Inferno](https://github.com/twostraws/Inferno) ↔ [SwiftUI Shaders](https://github.com/krispuckett/SwiftUIShaders)：都是 SwiftUI 的 Metal 着色器合集
- [ShaderKit](https://github.com/jamesrochabrun/ShaderKit) ↔ [Inferno](https://github.com/twostraws/Inferno)：都给 SwiftUI 加 Metal 着色器效果
- [AGSL Shader Playground](https://github.com/mejdi14/Android-AGSL-Shader-Playground) ↔ [Shader Editor](https://github.com/markusfisch/ShaderEditor)：都在安卓上跑着色器
- [Shader Lab](https://github.com/basementstudio/shader-lab) ↔ [Paper Shaders](https://github.com/paper-design/shaders)：都是网页着色器效果工具包
- [GodotRetro](https://github.com/ahopness/GodotRetro) ↔ [Ultimate Retro Shaders](https://github.com/Zorochase/ultimate-retro-shader-collection)：都是 Godot 复古着色器
- [liquidGL](https://github.com/naughtyduk/liquidGL) ↔ [Liquid Glass Studio](https://github.com/iyinchao/liquid-glass-studio)：都在网页里做液态玻璃
- [react-native-effects](https://github.com/blazejkustra/react-native-effects) ↔ [React Native Skia](https://github.com/wcandillon/react-native-skia)：同样在 React Native 里写着色器特效，这个用 WebGPU

## 归档

另有 20 个超过一年没更新的，放在[归档](../lists/archive.md)里：[3D 游戏着色器入门](https://github.com/lettier/3d-game-shaders-for-beginners)、[WebGL Fluid](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation)、[《Unity Shader 入门精要》源码](https://github.com/candycat1992/Unity_Shaders_Book)、[SHADERed](https://github.com/dfranx/SHADERed)、[Shader School](https://github.com/stackgl/shader-school)、[UnityChan 卡通着色器](https://github.com/unity3d-jp/UnityChanToonShaderVer2_Project)、[webgl-noise](https://github.com/ashima/webgl-noise)、[glslEditor](https://github.com/patriciogonzalezvivo/glslEditor)、[glslCanvas](https://github.com/patriciogonzalezvivo/glslCanvas)、[glslify](https://github.com/glslify/glslify)、[GLSL-PathTracer](https://github.com/knightcrawler25/GLSL-PathTracer)、[Dither3D](https://github.com/runevision/Dither3D)、[Bonzomatic](https://github.com/Gargaj/Bonzomatic)、[ShaderMan](https://github.com/smkplus/ShaderMan)、[NoiseShader](https://github.com/keijiro/NoiseShader)、[CustomShaderMaterial](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial)、[URP_Toon](https://github.com/ChiliMilk/URP_Toon)、[glsl-blend](https://github.com/jamieowen/glsl-blend)、[Raymarching Workshop](https://github.com/electricsquare/raymarching-workshop)、[Godot Ocean FFT](https://github.com/tessarakkt/godot4-oceanfft)。

---

← [生成艺术 · 几何](gen.md) · [画风索引](../README.md#index) · [Live Coding · VJ](live.md) →
