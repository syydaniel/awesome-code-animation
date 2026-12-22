[← 回到图鉴首页](../README.md#index) · [English](mg.en.md)

# 扁平 MG 动效 · Motion Graphics

<img src="../assets/styles/mg.png" alt="扁平 MG 动效" width="420">

> 扁平图形、弹性缓动、形状变换

110 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=mg#table-sec) · 相近的画风：[动态文字 · 歌词](type.md)、[短视频 · 字幕 · 快剪](short.md)、[3D 渲染](3d.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[GSAP](https://github.com/greensock/GSAP)** | 老牌 JS 动画引擎，SplitText、MorphSVG 等插件现已全部免费，文字拆分动画和 SVG 变形很强。<br><sub>适合：MV · 网页动画 · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 免费且可商用，但使用 GreenSock 自有许可，不是 OSI 认证的开源许可。</sub> | JavaScript<br><sub>GreenSock 免费许可</sub> | 32.7k | 2026‑11 |
| **[anime.js](https://github.com/juliangarnier/anime)** | 轻量 JS 动画库，时间轴、交错（stagger）、SVG 描边动画都很顺手。<br><sub>适合：网页动画 · MV · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | JavaScript<br><sub>MIT</sub> | 76.2k | 2026‑12 |
| **[Remotion](https://github.com/remotion-dev/remotion)** | 用 React 组件写视频，渲染成 MP4，可批量生成；官方有字幕、音频可视化、three.js 等扩展包。<br><sub>适合：MV · 短视频 · 批量出片 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)、[动态文字 · 歌词](../styles/type.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 个人和小公司免费（含商用），较大的公司需购买公司授权。</sub> | React / TS<br><sub>Remotion 许可</sub> | 80.7k | 2026‑12 |
| **[HyperFrames](https://github.com/heygen-com/hyperframes)** | HeyGen 开源，用 HTML/CSS 写画面、GSAP 做动画，直接渲染成 MP4，专门为 AI 编程助手设计。<br><sub>适合：MV · 短视频 · AI 生成 · 也在：[动态文字 · 歌词](../styles/type.md)、[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ 官方技能包里的素材技能可以选择调用生成服务；画面渲染本身是 HTML 代码。</sub> | HTML / CSS / GSAP<br><sub>Apache-2.0</sub> | 111k | 2026‑12 |
| **[Motion](https://github.com/motiondivision/motion)** | 原 Framer Motion，React 和 JS 动画库，弹簧、手势、布局过渡都很顺手。<br><sub>适合：网页动效</sub> | React / JS<br><sub>MIT</sub> | 37.1k | 2026‑12 |
| **[mo.js](https://github.com/mojs/mojs)** | 专做 Motion Graphics 的 JS 库：爆裂、波纹、形状弹出等 MG 小动效。<br><sub>适合：特效素材</sub> | JavaScript<br><sub>MIT</sub> | 19k | 2026‑07 |

## 其他在更新的工具 · 32

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[reveal.js](https://github.com/hakimel/reveal.js)** | 用 HTML 写演示文稿，Auto-Animate 能让元素在页面之间自动补间过渡。<br><sub>适合：讲解视频 · 演讲 · 也在：[代码演示风](../styles/code.md)</sub> | HTML / JS<br><sub>MIT</sub> | 72.8k | 2026‑09 |
| **[React Bits](https://github.com/DavidHDev/react-bits)** | 大量带动画的 React 组件：文字特效、动态背景、交互动效，复制即用。<br><sub>适合：网页动效 · 素材 · 也在：[动态文字 · 歌词](../styles/type.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | React<br><sub>见仓库</sub> | 54.7k | 2026‑12 |
| **[PixiJS](https://github.com/pixijs/pixijs)** | 高性能 2D 渲染引擎（WebGL / WebGPU），适合大量精灵、滤镜和 2D 动效。<br><sub>适合：网页动画 · MV · 也在：[粒子 · 流体 · 物理](../styles/particle.md)、[生成艺术 · 几何](../styles/gen.md)</sub> | TypeScript<br><sub>MIT</sub> | 49.2k | 2026‑12 |
| **[react-spring](https://github.com/pmndrs/react-spring)** | 基于弹簧物理的 React 动画库，动作自然有弹性。<br><sub>适合：网页动效</sub> | React<br><sub>MIT</sub> | 29.4k | 2026‑12 |
| **[Graphite](https://github.com/GraphiteEditor/Graphite)** | 开源 2D 图形编辑器，图层底下是节点图：形状、图案和排列都能用节点程序化生成，随时调参数。<br><sub>适合：矢量插画 · 程序化设计 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub><br><sub>⚠️ 仍是 alpha 版；动态图形在开发路线图上，目前以矢量和程序化设计为主。</sub> | Rust / 节点连线<br><sub>Apache-2.0</sub> | 28.3k | 2026‑12 |
| **[Magic UI](https://github.com/magicuidesign/magicui)** | 带动效的 React 组件库：文字动画、流光边框、粒子背景等。<br><sub>适合：网页动效 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | React<br><sub>MIT</sub> | 24.4k | 2026‑12 |
| **[Motion Canvas](https://github.com/motion-canvas/motion-canvas)** | 用 TypeScript 生成器函数写动画，带时间轴编辑器，可以对着音频卡点，很适合讲解视频和代码演示。<br><sub>适合：讲解视频 · MV · 也在：[代码演示风](../styles/code.md)、[数学讲解风](../styles/math.md)</sub> | TypeScript<br><sub>MIT</sub> | 21.5k | 2026‑07 |
| **[Konva](https://github.com/konvajs/konva)** | HTML5 Canvas 框架，图形、补间动画、拖拽交互都有，React / Vue 有官方封装。<br><sub>适合：Canvas 动画</sub> | TypeScript<br><sub>见仓库</sub> | 15.4k | 2026‑12 |
| **[Paper.js](https://github.com/paperjs/paper.js)** | 矢量图形脚本框架，路径运算和贝塞尔曲线很强，适合矢量风生成艺术。<br><sub>适合：生成艺术 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | JavaScript<br><sub>见仓库</sub> | 15.3k | 2026‑12 |
| **[SVG.js](https://github.com/svgdotjs/svg.js)** | 轻量的 SVG 操作和动画库。<br><sub>适合：网页动画</sub> | JavaScript<br><sub>见仓库</sub> | 12k | 2026‑12 |
| **[EffectCraft](https://github.com/storytold/effectcraft)** | 从零写的开源合成软件，思路类似 After Effects：图层、关键帧、表达式、三百多种特效。<br><sub>适合：MG · 后期合成 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub><br><sub>⚠️ 以图形界面为主，表达式部分可以写代码。</sub> | Rust（图形界面）<br><sub>Apache-2.0</sub> | 10k | 2026‑12 |
| **[Two.js](https://github.com/jonobr1/two.js)** | 2D 矢量绘图 API，同一套代码可输出 SVG、Canvas 或 WebGL，适合几何扁平动画。<br><sub>适合：网页动画 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | JavaScript<br><sub>MIT</sub> | 9.1k | 2026‑12 |
| **[React Native Skia](https://github.com/wcandillon/react-native-skia)** | 在 React Native 里用 Skia 画高性能 2D 图形和动画，支持运行时着色器。<br><sub>适合：手机动效 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | React Native<br><sub>MIT</sub> | 8.8k | 2026‑12 |
| **[Arwes](https://github.com/arwes/arwes)** | 科幻风网页界面框架：发光边框、线条展开、文字解码等未来感动效。<br><sub>适合：科幻界面 · 也在：[科幻 HUD · 赛博界面](../styles/scifi.md)</sub> | TypeScript<br><sub>MIT</sub> | 7.6k | 2026‑07 |
| **[fframes](https://github.com/dmtrKovalenko/fframes)** | 用 Rust 和 SVG 写视频，在 GPU 上渲染，主打速度；也附带给 AI 编程助手用的技能。<br><sub>适合：批量出片 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub> | Rust / SVG<br><sub>MIT</sub> | 7.4k | 2026‑12 |
| **[PAG](https://github.com/Tencent/libpag)** | 腾讯开源的 AE 动画方案，思路类似 Lottie，支持更多 AE 特性，可以用代码替换里面的文字和图片。<br><sub>适合：特效素材</sub> | C++ / 多端<br><sub>见仓库</sub> | 5.8k | 2026‑12 |
| **[hairline](https://github.com/lucasmarkes/hairline)** | 会跟随鼠标转动的等距线条人物和物件，React 和原生网页都能用。<br><sub>适合：网页动效 · 也在：[等距 · 体素](../styles/iso.md)</sub> | TypeScript<br><sub>MIT</sub> | 5.2k | 2026‑11 |
| **[Revideo](https://github.com/midrender/revideo)** | 从 Motion Canvas 分出来的版本，主打无界面渲染，可通过 API 批量生成视频。<br><sub>适合：短视频 · 批量出片 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub> | TypeScript<br><sub>MIT</sub> | 4.3k | 2026‑07 |
| **[P(doom) MV（mexicat 版）](https://github.com/mexicat/pdoom-video)** | 《I'm Upping My P(doom)》的另一支代码渲染 MV，歌词逐字卡点。<br><sub>适合：歌词 MV · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 只用了 AI 做音频分轨，画面全部由代码渲染。</sub> | JavaScript<br><sub>MIT</sub> | 4.2k | 2026‑10 |
| **[VAP](https://github.com/Tencent/vap)** | 腾讯开源的带透明通道的视频动画播放方案，常用于直播礼物这类复杂特效。<br><sub>适合：特效素材</sub> | 多端<br><sub>见仓库</sub> | 4.2k | 2026‑11 |
| **[remocn](https://github.com/Remocn/remocn)** | 给 Remotion 用的现成动画、转场、背景和场景组件。<br><sub>适合：MV · 短视频 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ 需配合 Remotion 使用，Remotion 自身的授权条款仍然适用。</sub> | React / TS<br><sub>MIT</sub> | 2.3k | 2026‑12 |
| **[Astrofox](https://github.com/astrofox-io/astrofox)** | 把音频做成可视化视频的动效软件：频谱、波形、文字、3D 图层可组合导出。<br><sub>适合：音乐可视化 · MV · 也在：[音乐可视化](../styles/audio.md)</sub><br><sub>⚠️ 以图形界面为主。</sub> | TypeScript（图形界面）<br><sub>MIT</sub> | 2k | 2026‑12 |
| **[Animotion](https://github.com/animotionjs/animotion)** | 用 Svelte 写带动画的演示，代码高亮过渡、元素补间都很顺。<br><sub>适合：讲解视频 · 演讲 · 也在：[代码演示风](../styles/code.md)</sub> | Svelte<br><sub>MIT</sub> | 1.8k | 2026‑07 |
| **[Liquid Logo](https://github.com/paper-design/liquid-logo)** | Paper 团队的小工具：把 Logo 变成流动的液态金属动画。<br><sub>适合：Logo 动效 · 也在：[液态玻璃 · 玻璃拟态](../styles/liquid.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | TypeScript<br><sub>见仓库</sub> | 1.6k | 2026‑04 |
| **[GitHub Unwrapped](https://github.com/remotion-dev/github-unwrapped)** | Remotion 官方的年度回顾：读一个人的 GitHub 数据，做成一支火箭主题的短片。<br><sub>适合：年度回顾视频 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)、[数据可视化动画](../styles/data.md)</sub><br><sub>⚠️ 自己部署要配 AWS 和 MongoDB；配乐版权要另外买，公司用 Remotion 需付费授权。</sub> | TypeScript（Remotion）<br><sub>MIT</sub> | 1.4k | 2026‑12 |
| **[Rive 运行时](https://github.com/rive-app/rive-wasm)** | Rive 动画的网页运行时，带状态机的矢量交互动画，用代码控制状态切换。<br><sub>适合：交互动画</sub><br><sub>⚠️ 动画通常在 Rive 编辑器里做，编辑器本身不开源。</sub> | TypeScript<br><sub>MIT</sub> | 1.1k | 2026‑12 |
| **[dotLottie Web](https://github.com/LottieFiles/dotlottie-web)** | LottieFiles 官方的 Lottie / dotLottie 网页播放器，基于 Rust + WASM，性能更好。<br><sub>适合：特效素材 · 网页动画</sub> | TypeScript<br><sub>MIT</sub> | 982 | 2026‑12 |
| **[snapcn](https://github.com/shadcn-labs/snapcn)** | 做产品演示视频的 Remotion 组件库：AI 对话流、终端、设备外框、字幕等镜头，用 shadcn 命令装进项目。<br><sub>适合：产品演示视频 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)、[代码演示风](../styles/code.md)</sub> | TypeScript（Remotion）<br><sub>MIT</sub> | 807 | 2026‑12 |
| **[Shader Lab](https://github.com/basementstudio/shader-lab)** | 创建、叠加、做动画的着色器工具包，可以把多个效果像图层一样组合。<br><sub>适合：着色器动效 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | TypeScript<br><sub>Apache-2.0</sub> | 741 | 2026‑11 |
| **[Aora Bot](https://github.com/sam70361/aora-bot)** | 国人作品：代码绘制的网页角色引擎，46 个原创角色、44 种动画状态。<br><sub>适合：角色动画 · 也在：[二次元 · MMD · VRM](../styles/anime.md)</sub> | TypeScript<br><sub>MIT</sub> | 727 | 2026‑12 |
| **[drawsvg](https://github.com/cduck/drawsvg)** | 用 Python 生成 SVG 图形和动画，可以在 Jupyter 里交互预览。<br><sub>适合：SVG 动画 · 也在：[数据可视化动画](../styles/data.md)</sub> | Python<br><sub>MIT</sub> | 704 | 2026‑11 |
| **[Remotion Bits](https://github.com/av/remotion-bits)** | Remotion 的现成动画组件：文字特效、渐变转场、粒子、3D 场景、图表等，可以按需拷进项目。<br><sub>适合：MG 组件 · 短视频 · 也在：[动态文字 · 歌词](../styles/type.md)、[粒子 · 流体 · 物理](../styles/particle.md)</sub><br><sub>⚠️ 非 Remotion 官方项目。</sub> | TypeScript（Remotion）<br><sub>MIT</sub> | 531 | 2026‑09 |

## 让 AI 写代码的技能和作品 · 72

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)** | 代码实现的影片画风工具箱：66 种现成画风（孟菲斯、地铁线路图、黑板等），让 AI 编程助手按画风出片，全部用代码绘制。<br><sub>适合：MV · 短片 · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)、[像素 · 复古](../styles/pixel.md)</sub><br><sub>⚠️ 画风针对 Claude 调校，用其他模型效果可能不同。</sub> | JavaScript<br><sub>见仓库</sub> | 31.5k | 2026‑11 |
| **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** | AI 编程助手技能：截取你的真实网页，用 Remotion 做成电影感的产品宣传片。<br><sub>适合：产品宣传片 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub> | React / TS<br><sub>Apache-2.0</sub> | 28.2k | 2026‑12 |
| **[brag](https://github.com/latent-spaces/brag)** | 做完一个项目，一条命令生成带音乐的宣传短片和文案，用 HyperFrames 渲染。<br><sub>适合：项目宣传片</sub> | Python / 技能<br><sub>MIT</sub> | 24.6k | 2026‑12 |
| **[GSAP Skills](https://github.com/greensock/gsap-skills)** | GSAP 官方的 AI 技能，教编程助手正确使用 GSAP 和它的插件。<br><sub>适合：网页动画</sub> | 技能<br><sub>MIT</sub> | 20.2k | 2026‑07 |
| **[Awesome Opus 5.5 Videos](https://github.com/yihui-dev/awesome-opus5-5-videos)** | 703 条让 Opus 5.5 写代码出片的提示词，附原帖和重制预览，以动态图形、讲解和 3D 场景为主。<br><sub>适合：提示词合集 · MV · 也在：[3D 渲染](../styles/3d.md)、[生成艺术 · 几何](../styles/gen.md)</sub><br><sub>⚠️ 少数案例叠加了 AI 生成的图片或用到 Blender，条目上有标注。</sub> | HTML / Canvas / three.js<br><sub>MIT</sub> | 18k | 2026‑12 |
| **[Remotion Skills](https://github.com/remotion-dev/skills)** | Remotion 官方的 AI 编程助手技能，让 Claude Code 等直接写 Remotion 视频。<br><sub>适合：MV · 短视频</sub> | Markdown 技能<br><sub>见仓库</sub> | 9.9k | 2026‑12 |
| **[cinetic](https://github.com/Leonxlnx/cinetic)** | 让 AI 编程助手当导演，用代码做电影感发布片和动效，默认用 Remotion 渲染。<br><sub>适合：发布片</sub> | TypeScript<br><sub>MIT</sub> | 7.8k | 2026‑12 |
| **[Lottie Skill](https://github.com/diffusionstudio/lottie)** | 让 Claude Code / Codex 直接写出可上线的 Lottie 动画文件。<br><sub>适合：Lottie 动画</sub> | TypeScript<br><sub>MIT</sub> | 5.9k | 2026‑07 |
| **[onetake](https://github.com/feitangyuan/onetake)** | 一镜到底的动效短片技能：每个画面都从上一个画面里长出来，不像 PPT 那样换页。<br><sub>适合：产品发布片</sub><br><sub>⚠️ 另有付费的 Pro 版。</sub> | Python / HTML<br><sub>见仓库</sub> | 5.3k | 2026‑12 |
| **[html-video](https://github.com/nexu-io/html-video)** | 让本地 AI 编程助手把 HTML/CSS 写成视频，自带动态字体、瑞士网格、数据卡片等 21 个模板。<br><sub>适合：短视频 · 宣传片 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | HTML / CSS<br><sub>Apache-2.0</sub> | 5k | 2026‑11 |
| **[MG Styles 15](https://github.com/Vincentwei1021/mg-styles-15)** | 15 种动效画风样片，每支都由 Claude Opus 5.5 根据一句提示词写代码做出，附提示词和源码。<br><sub>适合：画风样片 · 也在：[3D 渲染](../styles/3d.md)、[手绘 · 白板 · 水彩](../styles/hand.md)</sub><br><sub>⚠️ 15 支里只有 3D 那一支用到 Blender，其余都是纯代码。</sub> | Python / Web<br><sub>MIT</sub> | 5k | 2026‑12 |
| **[Motion Design Skill](https://github.com/LottieFiles/motion-design-skill)** | 教 AI 助手动效设计原则：节奏、缓动、编排和迪士尼动画法则。<br><sub>适合：动效设计</sub> | Markdown 技能<br><sub>MIT</sub> | 4.8k | 2026‑11 |
| **[anything2explainer](https://github.com/Vincentwei1021/anything2explainer)** | 输入一个话题，生成黑底动态图形讲解视频（带配音和字幕），画面全部由代码渲染。<br><sub>适合：讲解视频 · 也在：[数据可视化动画](../styles/data.md)</sub> | React / TS<br><sub>见仓库</sub> | 4.2k | 2026‑12 |
| **[reanimate](https://github.com/NiazMorshed2007/reanimate)** | Claude Code 技能：逐帧拆解任何一段动画，再用代码复刻，并逐帧验证复刻得像不像。<br><sub>适合：复刻动画</sub> | JavaScript<br><sub>MIT</sub> | 4.2k | 2026‑10 |
| **[Bang Motion](https://github.com/bangtutorial/bang-motion)** | 浏览器动效技能：片头、宣传片、转场、动态文字，五种风格。<br><sub>适合：片头 · 宣传片 · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 可选的 After Effects 卡通讲解要通过 Higgsfield 桥接；默认流程是浏览器里的代码动画。</sub> | HTML<br><sub>MIT</sub> | 3.9k | 2026‑09 |
| **[huashu-motion](https://github.com/alchaincyf/huashu-motion)** | 国人作品：让 AI 编程助手做产品发布片，自己写配乐，可以指着画面改。<br><sub>适合：产品宣传片 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>MIT</sub> | 3.8k | 2026‑12 |
| **[cinecode](https://github.com/sarpstar/cinecode)** | 一句话做成代码短片：版画里的邮政火车、定格的海浪、波普高塔，也能做纪录片。<br><sub>适合：短片 · 纪录片 · 也在：[3D 渲染](../styles/3d.md)、[手绘 · 白板 · 水彩](../styles/hand.md)</sub><br><sub>⚠️ 纪录片会用公开档案里的照片和影像；只有你开口要，才会用你自己接的生图工具。README 主要是土耳其文，有中文版。</sub> | Python / JavaScript<br><sub>MIT</sub> | 3.6k | 2026‑12 |
| **[motion-skills](https://github.com/iart-ai/motion-skills)** | 50 个 AI 编程助手技能：动态文字、数据可视化、讲解视频、竖屏短视频、WebGL、Manim。<br><sub>适合：各类视频</sub> | Markdown 技能<br><sub>MIT</sub> | 3.5k | 2026‑12 |
| **[P(doom) MV](https://github.com/JohnHeibel/PDoomVideo)** | Claude Opus 5.5 写代码做出的音乐 MV《I'm Upping My P(doom)》完整源码。<br><sub>适合：MV · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | JavaScript<br><sub>见仓库</sub> | 3.1k | 2026‑09 |
| **[Pixel2Motion](https://github.com/nolangz/pixel2motion)** | 把位图 Logo 转成干净的 SVG，再做成 Logo 动画和视频预览。<br><sub>适合：Logo 动画</sub> | Python / SVG<br><sub>MIT</sub> | 2.8k | 2026‑12 |
| **[vork](https://github.com/voyager-so/vork)** | AI 写场景，本机显卡渲染成片：光线追踪的玻璃金属、水、火、烟，也能做字幕图表。<br><sub>适合：3D 短片 · 特效 · 也在：[3D 渲染](../styles/3d.md)、[写实光追](../styles/raytrace.md)</sub><br><sub>⚠️ 需要 Apple 芯片的 Mac，或较新的 NVIDIA / AMD 显卡；云端渲染要付费，可以不用。</sub> | Rust<br><sub>MIT OR Apache-2.0</sub> | 2.8k | 2026‑12 |
| **[motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing)** | Agent 技能：做发布片、产品宣传和动态文字短片。先抓品牌、定一个只有这个品牌能用的点子，再按从 53 个专业镜头里逐帧量出来的节奏做动效，渲染后自己看帧、逐项过检查。<br><sub>适合：发布片 · 产品宣传 · 动态文字 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | JavaScript（HyperFrames + GSAP）<br><sub>Apache-2.0</sub> | 2.3k | 2026‑10 |
| **[Kubai Icons](https://github.com/kubai087/kubai-icons)** | Agent 技能：按同一种手法画带动效的 SVG 图标，给它一个产品，它画出这个产品需要的整套图标；附 2,800 多个现成图标，React、Vue 和纯 SVG 都能用。<br><sub>适合：动画图标</sub><br><sub>⚠️ 图标库是 MIT 许可；技能本身用的是作者自定的 Kubai Icons License（源码可看），使用前先读条款。</sub> | JavaScript / TypeScript（SVG）<br><sub>见仓库</sub> | 2.3k | 2026‑12 |
| **[代码动画画风提示词](https://github.com/XiaoyeCodes/code-animation-prompts)** | 341 种代码动画画风提示词和 196 张参考静帧，带离线挑选器，可装成 Claude Code / Codex 技能。<br><sub>适合：画风提示词</sub> | HTML / 技能<br><sub>见仓库</sub> | 2.1k | 2026‑11 |
| **[Cinematic Skill](https://github.com/Moh4696/cinematic-skill)** | Agent 技能：做带旁白的纪录短片。一个连续镜头扫过照片、地图和卡片，印章、划线、数字滚动卡在旁白说到的那个词上，每一帧都由 Skia 代码画出来。<br><sub>适合：带旁白的纪录短片 · 讲解片</sub><br><sub>⚠️ 画面里的照片是它找来的公版图，不是生成的。</sub> | Python（Skia）<br><sub>MIT</sub> | 2.1k | 2026‑11 |
| **[vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film)** | 做抖音上那种知识短片，两种画风：深色空间一路推进的「夜曲」，纸偶舞台式的「寓言」。<br><sub>适合：知识短视频 · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ stim_B 和 info_C 两段示例临摹了别人的短片，版权归原作者，不要直接发布。</sub> | JavaScript / Python<br><sub>MIT</sub> | 2.1k | 2026‑12 |
| **[AI Animation Skills](https://github.com/Unclecheng-li/AI_Animation)** | 17 个让 AI 编程助手写单文件 HTML 动画的技能：PPT 式讲解、流程图、网络协议、动态架构图、分镜演示等。<br><sub>适合：讲解演示 · 原理动画 · 也在：[数据可视化动画](../styles/data.md)</sub> | HTML / 技能<br><sub>MIT</sub> | 2k | 2026‑12 |
| **[Claude Remotion Skill](https://github.com/haidrrrry/claude-remotion-skill)** | 教 Claude Code、Claude Desktop 写 Remotion 视频的开源技能。<br><sub>适合：短视频</sub> | TypeScript<br><sub>MIT</sub> | 1.9k | 2026‑12 |
| **[Motion Graphics Skills](https://github.com/Barty-Bart/motion-graphics)** | 给 Claude Code 和 Codex 用的动态图形技能合集。<br><sub>适合：MG 动画</sub> | HTML / 技能<br><sub>见仓库</sub> | 1.9k | 2026‑10 |
| **[Opus 5.5 视频提示词](https://github.com/joeseesun/opus-video-prompts)** | 中文整理的 Opus 5.5 代码出片案例：18 份完整提示词和 54 个公开案例，有线稿动画、科普讲解、发布片和歌词 MV。<br><sub>适合：提示词合集 · 讲解 · MV · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)、[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ 案例总览里有少数作品接了 Seedance、Runway 或 Blender，表格里写明了做法；精选提示词都是代码出画面。</sub> | 提示词 / HTML<br><sub>见仓库</sub> | 1.5k | 2026‑09 |
| **[motion-anything](https://github.com/nexu-io/motion-anything)** | 用一句话描述感觉，AI 生成动效页面和发布视频；自带可直接复用的着色器、Canvas 和动态文字配方。<br><sub>适合：动效页面 · 发布片 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | JavaScript<br><sub>Apache-2.0</sub> | 1.2k | 2026‑11 |
| **[Launch Motion Skills](https://github.com/charlie947/motion-graphics-skills)** | 13 个做发布级动态图形的 Claude Code 技能，每一帧都是代码，不用 After Effects。<br><sub>适合：发布片</sub> | Shell / 技能<br><sub>MIT</sub> | 1.1k | 2026‑10 |
| **[Rossark Motion](https://github.com/rossark0/rossark-motion-skill)** | Claude Code 技能：把任意 SVG 做成 60 帧的专业动画。<br><sub>适合：SVG 动画</sub> | Swift / SVG<br><sub>MIT</sub> | 1.1k | 2026‑12 |
| **[genjutsu](https://github.com/AThevon/genjutsu)** | 给 Claude Code、claude.ai 用的创意编程技能：动效、微交互和设计感。<br><sub>适合：创意编程 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | Python / 技能<br><sub>见仓库</sub> | 1k | 2026‑12 |
| **[归藏产品宣传片](https://github.com/op7418/guizang-product-video-skill)** | 归藏的宣传片技能：复用产品的真实组件和设计语言，用代码做软件更新宣传片，含文案、配乐和配音。<br><sub>适合：软件宣传片</sub> | Python<br><sub>AGPL-3.0</sub> | 1k | 2026‑10 |
| **[make-the-film](https://github.com/JamesDimachkie/make-the-film)** | 只有 57 行的技能：让 AI 从零写渲染器和配乐，水墨、体素、黏土、毛发都试过。<br><sub>适合：短片 · 也在：[生成艺术 · 几何](../styles/gen.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub><br><sub>⚠️ 复杂画面建议用 NVIDIA 显卡，没有显卡也能做 2D 和像素。</sub> | Python / GLSL<br><sub>Apache-2.0</sub> | 977 | 2026‑12 |
| **[Claude Motion Design](https://github.com/howseen-ai/claude-motion-design)** | 纯代码动效视频技能：HTML + Playwright + ffmpeg，全程不用 AI 生成画面。<br><sub>适合：MG 视频</sub> | Python<br><sub>MIT</sub> | 976 | 2026‑10 |
| **[motion-web](https://github.com/feitangyuan/motion-web)** | onetake 作者的另一套技能：用原生 three.js、Canvas、WebGL 做动效优先的创意网站。<br><sub>适合：动效网站 · 也在：[3D 渲染](../styles/3d.md)</sub> | HTML / JS<br><sub>见仓库</sub> | 911 | 2026‑11 |
| **[Content Studio（design-agent）](https://github.com/langchain-ai/design-agent)** | LangChain 开源的设计 agent：在聊天里提需求，产出符合品牌规范的静图、幻灯片、图表和动效短片；视频用 HyperFrames 搭，由代码渲染、检查和交付。<br><sub>适合：品牌物料 · 发布片 · 也在：[数据可视化动画](../styles/data.md)</sub><br><sub>⚠️ 基于 Deep Agents，完整部署要接 Slack，本地可以不带 key 试用。图片生成是可选功能，需要自己的 OpenAI 或 Google key。</sub> | JavaScript / Python（HyperFrames）<br><sub>Apache-2.0</sub> | 841 | 2026‑12 |
| **[motlab](https://github.com/staryone/motlab)** | 给一包素材和一个方向，AI 编程助手把每个镜头写成画布页面，在播放器里逐帧看、提意见，再导出视频。<br><sub>适合：产品视频 · 短片 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ 做三维素材时可以选用 Blender，默认不需要。</sub> | JavaScript（Canvas）<br><sub>Apache-2.0</sub> | 822 | 2026‑12 |
| **[MotionClone](https://github.com/blixvip/MotionClone)** | 把参考视频重建成可编辑的 HyperFrames 项目，并和原片逐帧比对。<br><sub>适合：复刻动效</sub> | Python<br><sub>见仓库</sub> | 757 | 2026‑12 |
| **[ff-tracking](https://github.com/mrsarac/ff-tracking)** | 虚拟镜头拍摄 AI 助手的屏幕、追踪每个字形的短片，用 fframes 两遍渲染加 SkSL 着色器，音效也是代码合成。<br><sub>适合：动效短片 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub> | Rust<br><sub>MIT</sub> | 682 | 2026‑10 |
| **[Opus Video Skills](https://github.com/tuzhechen2005/opus-video-skills)** | 给 Claude Opus 用的做视频技能，每一帧画面和每一个音符都用代码生成。<br><sub>适合：短片 · MV · 也在：[音乐可视化](../styles/audio.md)</sub> | JavaScript<br><sub>见仓库</sub> | 652 | 2026‑11 |
| **[Code Video Showcase](https://github.com/Moessif/code-video-showcase)** | 国人作品：纯代码的卡点展示视频技能，HTML / Canvas / SVG / three.js 逐帧渲染。<br><sub>适合：卡点展示片 · 也在：[3D 渲染](../styles/3d.md)</sub> | HTML / Canvas / three.js<br><sub>MIT</sub> | 652 | 2026‑10 |
| **[Product Launch Motion](https://github.com/AbubakrChan/product-launch-motion)** | Claude Code 技能：用代码做 Dribbble 水准的产品发布片，一个形状贯穿到底不切镜。<br><sub>适合：产品发布片</sub> | JavaScript<br><sub>MIT</sub> | 635 | 2026‑10 |
| **[video-director](https://github.com/win4r/video-director)** | Claude 技能：导演、搭建并逐帧检查 HTML / Canvas 渲染的视频。<br><sub>适合：代码视频导演</sub> | Python<br><sub>MIT</sub> | 619 | 2026‑12 |
| **[Kinetograph](https://github.com/0xS4N4TG/kinetograph)** | 给 AI 编程助手用的高速代码视频引擎。<br><sub>适合：批量出片 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ PolyForm Small Business 许可：个人和小公司免费，较大公司需要商业授权。</sub> | TypeScript<br><sub>PolyForm Small Business</sub> | 583 | 2026‑12 |
| **[fy-code-animation](https://github.com/Akillll-DuoHe/fy-code-animation)** | 国人作品：把中文文案、画风提示词和声音做成连贯的代码动画（Remotion / Canvas / HTML）。<br><sub>适合：讲解动画</sub> | TypeScript<br><sub>见仓库</sub> | 542 | 2026‑10 |
| **[xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video)** | 国人作品：用 Claude Opus 写代码做视频，先给三个方案和预览，确认后逐帧渲染成片。<br><sub>适合：短片 · 也在：[3D 渲染](../styles/3d.md)</sub> | Python<br><sub>MIT</sub> | 496 | 2026‑09 |
| **[What If Animation](https://github.com/kelano86/what-if-animation)** | 输入一个「如果……会怎样」的话题，出一支完整的讲解动画，不用图像或视频模型。<br><sub>适合：讲解短片</sub> | TypeScript<br><sub>MIT</sub> | 480 | 2026‑10 |
| **[lemo-wake](https://github.com/lemomo-ai/lemo-wake)** | 给 Claude Code 一张图，它把文字、物体和人物拆开用代码重建，做成约 5 秒、首尾无缝的循环动图。<br><sub>适合：照片动图 · Logo 动效 · 也在：[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ 代码和文档用 CC BY-NC 4.0，不能商用。可选的本地小模型负责抠图、估深度和补背景（LaMa），下载前会先询问；不用图像生成。</sub> | Python / HTML<br><sub>见仓库</sub> | 473 | 2026‑10 |
| **[animation-styles](https://github.com/deenukhan/animation-styles)** | 同一段倒茶动画用 39 种画风各画一遍：黑板、蓝图、水彩、浮世绘，可以换成自己的故事。<br><sub>适合：画风对照 · 短视频 · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)、[像素 · 复古](../styles/pixel.md)</sub> | TypeScript（Remotion）<br><sub>MIT</sub> | 473 | 2026‑12 |
| **[iso-figure](https://github.com/MrBongoC/ai-iso-skill)** | Claude 技能：说出一个物件，得到一个 HTML 文件，里面是细线等距图，按下零件会动、会出数字或声音。<br><sub>适合：等距插图 · 交互动画 · 也在：[等距 · 体素](../styles/iso.md)</sub> | SVG / 技能<br><sub>MIT</sub> | 409 | 2026‑10 |
| **[Wrap Anything](https://github.com/Butter-Creatives/wrap-anything)** | 把一份数据做成年度回顾竖屏短片：大数字、排行榜、开卡包，整支片子就是一个 p5.js 程序，点一下就能导出。<br><sub>适合：年度回顾 · 数据短片 · 也在：[数据可视化动画](../styles/data.md)、[短视频 · 字幕 · 快剪](../styles/short.md)</sub><br><sub>⚠️ 自带的模板照着 Spotify 年度回顾做的，商用最好换成自己的样式。</sub> | JavaScript（p5.js）<br><sub>MIT</sub> | 404 | 2026‑12 |
| **[shipvideo](https://github.com/diggerhq/shipvideo)** | 贴一个网址或一句话，Opus 写 HTML、云端渲染，得到 20–40 秒的发布视频，不用视频模型。<br><sub>适合：产品发布片</sub> | TypeScript<br><sub>见仓库</sub> | 388 | 2026‑10 |
| **[motion2code](https://github.com/lovisdotio/motion2code)** | 把一段动效视频复刻成循环的 SVG + GSAP 代码，并逐帧比对。<br><sub>适合：复刻动效</sub><br><sub>⚠️ 示例里的参考视频由视频模型生成；本技能只负责用代码复刻。</sub> | HTML<br><sub>MIT</sub> | 384 | 2026‑10 |
| **[HyperFrames Community Skills](https://github.com/heygen-com/hyperframes-community-skills)** | HyperFrames 的社区技能：人物身后的立体字幕、手绘墨线日记、拼贴讲解、随音符亮的代码。<br><sub>适合：短视频 · 字幕 · 也在：[动态文字 · 歌词](../styles/type.md)、[手绘 · 白板 · 水彩](../styles/hand.md)</sub> | HTML / 技能<br><sub>Apache-2.0</sub> | 356 | 2026‑11 |
| **[YouTube Motion Graphics](https://github.com/sirioberati/YouTube-AI-Motion-Graphics)** | 74 块 HTML 动画讲解板：图表、示意图、流程，给 YouTube 讲解视频用。<br><sub>适合：讲解视频素材 · 也在：[数据可视化动画](../styles/data.md)</sub> | HTML<br><sub>MIT</sub> | 310 | 2026‑10 |
| **[BB-Video](https://github.com/BubbleBrainBB/BB-Video)** | 纯代码做视频的技能：带配音的讲解片和产品宣传片，32 种画风。<br><sub>适合：讲解 · 宣传片 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 3D 吉祥物可选用 Blender 制作，不装 Blender 时用 three.js。</sub> | JavaScript<br><sub>MIT</sub> | 306 | 2026‑12 |
| **[html-anime](https://github.com/blixvip/html-anime)** | 把场景描述变成分镜表，再让编程助手用 HTML 把整部片画出来，不调用视频模型。<br><sub>适合：动画短片 · 也在：[二次元 · MMD · VRM](../styles/anime.md)</sub> | JavaScript<br><sub>MIT</sub> | 290 | 2026‑12 |
| **[Vibe 知识短片](https://github.com/xiazhuo123456789/vibe-knowledge-video)** | 国人作品：纯代码生成电影感知识短视频，双语字幕、合成配乐、历史文献再现。<br><sub>适合：知识短视频 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | Python<br><sub>见仓库</sub> | 284 | 2026‑12 |
| **[小耳公众号 SVG](https://github.com/Jane-xiaoer/xiaoer-wx-svg)** | 让公众号文章自己动：线稿一笔笔画出来、数字滚动、立体小场景一块块拼好。<br><sub>适合：公众号长图 · 也在：[等距 · 体素](../styles/iso.md)</sub> | Python / SVG<br><sub>MIT</sub> | 273 | 2026‑11 |
| **[HyperFrames Motion Reel](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill)** | Claude Code 技能：一句主题做出卡点的动态图形展示片，大字排版、变形转场和运镜，用 HyperFrames 渲染。<br><sub>适合：展示片 · 卡点 MG · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | HTML / GSAP<br><sub>MIT</sub> | 238 | 2026‑09 |
| **[code-brand-film](https://github.com/nutllwhy/code-brand-film)** | Agent 技能：用代码做 15 秒品牌宣传片。画面是一页 HTML，GSAP 时间轴驱动、HyperFrames 逐帧渲染，配乐用 Python 合成，带三道分别检查代码、摆位和成片画面的质量闸门。<br><sub>适合：15 秒品牌片</sub> | Python / JavaScript（HyperFrames + GSAP）<br><sub>MIT</sub> | 230 | 2026‑10 |
| **[RuiC Motion Reel](https://github.com/HRuiCcc/RuiC-motion-reel)** | 国人作品：一句话生成动效宣传片，时长按 BPM 和小节计算，常规宣传片走 Remotion 模板。<br><sub>适合：宣传片</sub> | Python<br><sub>见仓库</sub> | 211 | 2026‑11 |
| **[persian-motion-director](https://github.com/atmirrr/persian-motion-director)** | Claude 技能：做波斯语动态排版和动效短片，逐字母、逐点做动画也不会把字拆散，先定音乐再卡点。<br><sub>适合：波斯语字体动效 · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 代码为 MIT 许可，附带 Vazirmatn 字体（OFL）。</sub> | JavaScript（Remotion）<br><sub>见仓库</sub> | 154 | 2026‑10 |
| **[sy-style-100](https://github.com/xiaoxiong20xx-code/sy-style-100)** | 国人作品：100 条每一帧都由代码算出来的视频，20 种画风加 60 条行业广告，可商用。<br><sub>适合：画风样片</sub> | HTML<br><sub>MIT</sub> | 140 | 2026‑11 |
| **[Kalem](https://github.com/leodavincs/kalem)** | Claude Code 技能：把视频拆成场景，按每个场景的内容挑最合适的引擎来画（Paper.js、PixiJS、HyperFrames、three.js、Manim 等），再用翻页之类的转场接起来，配上对帧的音效。<br><sub>适合：分场景讲解视频 · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)</sub><br><sub>⚠️ 说明以土耳其语为主，有英文版。其中「levha」这一路的手稿风格要用 Codex 的图像生成出底图，可以用参数关掉，蓝图风格全靠代码；其余引擎都是代码渲染。</sub> | Python / JavaScript<br><sub>见仓库</sub> | 132 | 2026‑11 |
| **[DeepSeek Opus Motion](https://github.com/8533502-dev/deepseek-opus-motion-skill)** | 让 DeepSeek 用和 Claude Opus 同样的提示词做出接近的 Remotion 动效视频。<br><sub>适合：动效视频</sub> | TypeScript<br><sub>MIT</sub> | 111 | 2026‑10 |
| **[Drawn by Code](https://github.com/illodev/drawn-by-code)** | 一批手工感短片的源码：铜版画鲸鱼、金线刺绣、孔版印刷、蓝图，每种画风单独成套。<br><sub>适合：短片 · MV · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)、[Riso · 剪纸拼贴](../styles/riso.md)</sub><br><sub>⚠️ 部分配乐和音效用 ElevenLabs 制作；有两支是临摹 Kevin Ngo 的作品，原设计归他。</sub> | JavaScript<br><sub>MIT</sub> | 111 | 2026‑12 |
| **[Knowledge Explainer](https://github.com/znyupup/knowledge-explainer-skill)** | 把一份 Markdown 文稿自动做成讲解动画视频，用 Remotion 渲染。<br><sub>适合：讲解动画</sub> | JavaScript<br><sub>MIT</sub> | 84 | 2026‑04 |
| **[Motion Graphics MV (No Image)](https://github.com/makevoid/motion-graphics-music-video-skill-noimage)** | 给它一首歌，做成大字和图形踩着节拍走的 MV，用 Mac 自带的图形库画。<br><sub>适合：MV · 也在：[动态文字 · 歌词](../styles/type.md)、[音乐可视化](../styles/audio.md)</sub><br><sub>⚠️ 只支持 macOS；可选的 fal 只用来做音频。</sub> | Swift / Ruby<br><sub>MIT</sub> | 59 | 2026‑11 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [Konva](https://github.com/konvajs/konva) ↔ [PixiJS](https://github.com/pixijs/pixijs)：都是 2D Canvas 渲染；Konva 偏交互编辑，PixiJS 偏性能
- [Two.js](https://github.com/jonobr1/two.js) ↔ [Paper.js](https://github.com/paperjs/paper.js)：都是 2D 矢量绘图 API
- [HyperFrames](https://github.com/heygen-com/hyperframes) ↔ [Remotion](https://github.com/remotion-dev/remotion)：都把网页渲染成视频；HyperFrames 写 HTML/CSS，Remotion 写 React
- [Motion Canvas](https://github.com/motion-canvas/motion-canvas) ↔ [Remotion](https://github.com/remotion-dev/remotion)：都用 TypeScript 写视频
- [fframes](https://github.com/dmtrKovalenko/fframes) ↔ [Remotion](https://github.com/remotion-dev/remotion)：都用代码写视频；fframes 用 Rust + SVG，主打速度
- [anime.js](https://github.com/juliangarnier/anime) ↔ [GSAP](https://github.com/greensock/GSAP)：JS 动画引擎，更轻量
- [Motion](https://github.com/motiondivision/motion) ↔ [GSAP](https://github.com/greensock/GSAP)：JS / React 动画库
- [react-spring](https://github.com/pmndrs/react-spring) ↔ [Motion](https://github.com/motiondivision/motion)：都是 React 动画库；react-spring 以弹簧物理为主
- [reanimate](https://github.com/NiazMorshed2007/reanimate) ↔ [motion2code](https://github.com/lovisdotio/motion2code)：都是用代码逐帧复刻现成动画
- [MotionClone](https://github.com/blixvip/MotionClone) ↔ [reanimate](https://github.com/NiazMorshed2007/reanimate)：都是复刻参考视频
- [P(doom) MV（mexicat 版）](https://github.com/mexicat/pdoom-video) ↔ [P(doom) MV](https://github.com/JohnHeibel/PDoomVideo)：同一首歌，两位作者各自用代码做的 MV
- [Awesome Opus 5.5 Videos](https://github.com/yihui-dev/awesome-opus5-5-videos) ↔ [代码动画画风提示词](https://github.com/XiaoyeCodes/code-animation-prompts)：同样收集代码出片的提示词
- [Opus 5.5 视频提示词](https://github.com/joeseesun/opus-video-prompts) ↔ [Awesome Opus 5.5 Videos](https://github.com/yihui-dev/awesome-opus5-5-videos)：中文整理、数量更少，附写法经验

## 常放在一起用

- [代码动画画风提示词](https://github.com/XiaoyeCodes/code-animation-prompts) + [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)：画风提示词库，可以配合画风工具箱使用

## 归档

另有 5 个超过一年没更新的，放在[归档](../lists/archive.md)里：[Lottie](https://github.com/airbnb/lottie-web)、[Theatre.js](https://github.com/theatre-js/theatre)、[Zdog](https://github.com/metafizzy/zdog)、[Reanimate](https://github.com/reanimate/reanimate)、[frame.js](https://github.com/mrdoob/frame.js)。

---

← [数学讲解风](math.md) · [画风索引](../README.md#index) · [代码演示风](code.md) →
