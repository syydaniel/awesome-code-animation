[← 回到图鉴首页](../README.md#index) · [English](short.en.md)

# 短视频 · 字幕 · 快剪 · Shorts, Captions & Editing

<img src="../assets/styles/short.png" alt="短视频 · 字幕 · 快剪" width="420">

> 自动字幕、转场、用代码批量剪辑出片

36 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=short#table-sec) · 相近的画风：[扁平 MG 动效](mg.md)、[动态文字 · 歌词](type.md)、[3D 渲染](3d.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[Remotion](https://github.com/remotion-dev/remotion)** | 用 React 组件写视频，渲染成 MP4，可批量生成；官方有字幕、音频可视化、three.js 等扩展包。<br><sub>适合：MV · 短视频 · 批量出片 · 也在：[扁平 MG 动效](../styles/mg.md)、[动态文字 · 歌词](../styles/type.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 个人和小公司免费（含商用），较大的公司需购买公司授权。</sub> | React / TS<br><sub>Remotion 许可</sub> | 80.7k | 2026‑12 |
| **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** | 几乎所有代码出片工具的底层：转码、拼接、滤镜、字幕烧录都能用命令行完成。<br><sub>适合：剪辑合成 · 后期 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub><br><sub>⚠️ GitHub 上是镜像仓库。</sub> | C（命令行）<br><sub>见仓库</sub> | 70k | 2026‑12 |
| **[MoviePy](https://github.com/Zulko/moviepy)** | Python 视频剪辑库：切片、拼接、加字幕、合成都能用代码完成。<br><sub>适合：剪辑合成</sub> | Python<br><sub>MIT</sub> | 15.4k | 2026‑08 |
| **[Revideo](https://github.com/midrender/revideo)** | 从 Motion Canvas 分出来的版本，主打无界面渲染，可通过 API 批量生成视频。<br><sub>适合：短视频 · 批量出片 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | TypeScript<br><sub>MIT</sub> | 4.3k | 2026‑07 |
| **[GL Transitions](https://github.com/gl-transitions/gl-transitions)** | 开源 GLSL 转场合集，可以接进 editly 等剪辑工具使用。<br><sub>适合：转场 · 也在：[故障 · 后期特效](../styles/glitch.md)</sub> | GLSL<br><sub>见仓库</sub> | 2.3k | 2026‑12 |
| **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** | 给 AI 编程助手用的本地剪辑工具：42 个 FFmpeg 工具，切片、字幕、调色都能让助手完成。<br><sub>适合：剪辑</sub> | Python<br><sub>MIT</sub> | 18.2k | 2026‑12 |

## 其他在更新的工具 · 9

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[fframes](https://github.com/dmtrKovalenko/fframes)** | 用 Rust 和 SVG 写视频，在 GPU 上渲染，主打速度；也附带给 AI 编程助手用的技能。<br><sub>适合：批量出片 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | Rust / SVG<br><sub>MIT</sub> | 7.4k | 2026‑12 |
| **[remocn](https://github.com/Remocn/remocn)** | 给 Remotion 用的现成动画、转场、背景和场景组件。<br><sub>适合：MV · 短视频 · 也在：[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 需配合 Remotion 使用，Remotion 自身的授权条款仍然适用。</sub> | React / TS<br><sub>MIT</sub> | 2.3k | 2026‑12 |
| **[DepthFlow](https://github.com/BrokenSource/DepthFlow)** | 把一张照片变成有前后层次、镜头会晃动的视频，可以首尾循环。<br><sub>适合：照片动效 · 循环背景 · 也在：[着色器 · 迷幻光影](../styles/shader.md)、[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 会用深度估计模型算远近，画面由着色器渲染，不生成新图。</sub> | Python / GLSL<br><sub>AGPL-3.0</sub> | 1.6k | 2026‑11 |
| **[GitHub Unwrapped](https://github.com/remotion-dev/github-unwrapped)** | Remotion 官方的年度回顾：读一个人的 GitHub 数据，做成一支火箭主题的短片。<br><sub>适合：年度回顾视频 · 也在：[数据可视化动画](../styles/data.md)、[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 自己部署要配 AWS 和 MongoDB；配乐版权要另外买，公司用 Remotion 需付费授权。</sub> | TypeScript（Remotion）<br><sub>MIT</sub> | 1.4k | 2026‑12 |
| **[Etro](https://github.com/etro-js/etro)** | 在浏览器里用 TypeScript 合成视频：图层、特效、关键帧，可导出。<br><sub>适合：剪辑合成</sub> | TypeScript<br><sub>GPL-3.0</sub> | 1.2k | 2026‑12 |
| **[snapcn](https://github.com/shadcn-labs/snapcn)** | 做产品演示视频的 Remotion 组件库：AI 对话流、终端、设备外框、字幕等镜头，用 shadcn 命令装进项目。<br><sub>适合：产品演示视频 · 也在：[扁平 MG 动效](../styles/mg.md)、[代码演示风](../styles/code.md)</sub> | TypeScript（Remotion）<br><sub>MIT</sub> | 807 | 2026‑12 |
| **[Universal Transition Shader](https://github.com/cashew-olddew/Universal-Transition-Shader)** | 把常见转场效果做进一个 Godot 着色器里。<br><sub>适合：转场 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | Godot Shader<br><sub>CC0-1.0</sub> | 536 | 2026‑03 |
| **[Remotion TikTok 模板](https://github.com/remotion-dev/template-tiktok)** | Remotion 官方模板：语音自动识别，生成逐字跳动的短视频字幕。<br><sub>适合：短视频 · 也在：[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 授权条款同 Remotion。</sub> | React / TS<br><sub>Remotion 许可</sub> | 319 | 2026‑11 |
| **[Remotion 音频图模板](https://github.com/remotion-dev/template-audiogram)** | Remotion 官方模板：把播客音频做成带波形和字幕的短视频。<br><sub>适合：短视频 · 播客 · 也在：[音乐可视化](../styles/audio.md)</sub><br><sub>⚠️ 授权条款同 Remotion。</sub> | React / TS<br><sub>Remotion 许可</sub> | 283 | 2026‑11 |

## 让 AI 写代码的技能和作品 · 21

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[HyperFrames](https://github.com/heygen-com/hyperframes)** | HeyGen 开源，用 HTML/CSS 写画面、GSAP 做动画，直接渲染成 MP4，专门为 AI 编程助手设计。<br><sub>适合：MV · 短视频 · AI 生成 · 也在：[扁平 MG 动效](../styles/mg.md)、[动态文字 · 歌词](../styles/type.md)</sub><br><sub>⚠️ 官方技能包里的素材技能可以选择调用生成服务；画面渲染本身是 HTML 代码。</sub> | HTML / CSS / GSAP<br><sub>Apache-2.0</sub> | 111k | 2026‑12 |
| **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** | AI 编程助手技能：截取你的真实网页，用 Remotion 做成电影感的产品宣传片。<br><sub>适合：产品宣传片 · 也在：[扁平 MG 动效](../styles/mg.md)</sub> | React / TS<br><sub>Apache-2.0</sub> | 28.2k | 2026‑12 |
| **[Claude Animated Shorts](https://github.com/mromidev/claude-animated-shorts)** | Claude 技能：做一分钟的竖屏动画故事，2D 角色配彩色 3D 小镇、描边和运镜，three.js 加 Remotion 渲染。<br><sub>适合：竖屏故事短片 · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript（Remotion + three.js）<br><sub>MIT</sub> | 7.4k | 2026‑11 |
| **[Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit)** | 用 Codex 或 Claude Code 剪口播、Reels 和 YouTube Shorts 的技能包。<br><sub>适合：剪辑 · 短视频</sub> | HTML / 技能<br><sub>见仓库</sub> | 3.7k | 2026‑10 |
| **[video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft)** | 口播视频技能：按配音逐字对齐，用 Remotion 渲染动态字卡和运镜。<br><sub>适合：口播视频 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | React / TS<br><sub>见仓库</sub> | 2.9k | 2026‑12 |
| **[ReelMimic](https://github.com/edenfunf/reelmimic)** | 给它一支你喜欢的视频，AI 小组照着同样的风格用 HyperFrames 做一支新的。<br><sub>适合：仿风格短视频</sub><br><sub>⚠️ 2026 年 10 月仓库短暂设为私有，星数被清零过，实际关注度更高。</sub> | JavaScript<br><sub>MIT</sub> | 2.1k | 2026‑11 |
| **[Opus 5.5 视频提示词](https://github.com/joeseesun/opus-video-prompts)** | 中文整理的 Opus 5.5 代码出片案例：18 份完整提示词和 54 个公开案例，有线稿动画、科普讲解、发布片和歌词 MV。<br><sub>适合：提示词合集 · 讲解 · MV · 也在：[扁平 MG 动效](../styles/mg.md)、[手绘 · 白板 · 水彩](../styles/hand.md)</sub><br><sub>⚠️ 案例总览里有少数作品接了 Seedance、Runway 或 Blender，表格里写明了做法；精选提示词都是代码出画面。</sub> | 提示词 / HTML<br><sub>见仓库</sub> | 1.5k | 2026‑09 |
| **[adu-motion-video](https://github.com/adunext/adu-motion-video)** | 国人作品：AI 剪辑技能，模板采用 MotionGit .motion 开放格式。<br><sub>适合：剪辑 · 短视频</sub> | JavaScript<br><sub>MIT</sub> | 1.3k | 2026‑11 |
| **[video-spec-builder](https://github.com/feicaiclub/video-spec-builder)** | 国人作品：把「我想做个视频」逼成精确到秒的分镜脚本，再交给 HyperFrames 渲染。<br><sub>适合：分镜脚本</sub> | JavaScript<br><sub>MIT</sub> | 1.1k | 2026‑05 |
| **[shorts-studio-skills](https://github.com/fahniazz/shorts-studio-skills)** | 做竖屏 3D 小故事和方块世界短片，字幕逐字跟着念，附方块场景的渲染引擎。<br><sub>适合：竖屏短视频 · 也在：[3D 渲染](../styles/3d.md)、[等距 · 体素](../styles/iso.md)</sub><br><sub>⚠️ Minecraft 是微软的商标和 IP，商用前先看它的使用规定。</sub> | three.js / Remotion<br><sub>MIT</sub> | 1k | 2026‑12 |
| **[motlab](https://github.com/staryone/motlab)** | 给一包素材和一个方向，AI 编程助手把每个镜头写成画布页面，在播放器里逐帧看、提意见，再导出视频。<br><sub>适合：产品视频 · 短片 · 也在：[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 做三维素材时可以选用 Blender，默认不需要。</sub> | JavaScript（Canvas）<br><sub>Apache-2.0</sub> | 822 | 2026‑12 |
| **[FredTalk](https://github.com/njrhts2kvv-star/FredTalk)** | 国人作品：口播视频制作技能、可检索的动效库和 Remotion 审看流程。<br><sub>适合：口播视频 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | TypeScript<br><sub>MIT</sub> | 628 | 2026‑11 |
| **[Kinetograph](https://github.com/0xS4N4TG/kinetograph)** | 给 AI 编程助手用的高速代码视频引擎。<br><sub>适合：批量出片 · 也在：[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ PolyForm Small Business 许可：个人和小公司免费，较大公司需要商业授权。</sub> | TypeScript<br><sub>PolyForm Small Business</sub> | 583 | 2026‑12 |
| **[LiveCanvas 实况画布](https://github.com/pengchujin/livecanvas)** | 国人作品：一句话做成带封面和动画的苹果 Live 图，分镜、Remotion 动画、导出一条龙。<br><sub>适合：Live 图</sub> | Python<br><sub>MIT</sub> | 571 | 2026‑10 |
| **[HyperFrames Motion Director](https://github.com/geekjourneyx/hyperframes-motion-director)** | 国人作品：把文章、产品、网站或 README 做成中文优先的竖屏 HyperFrames 动效视频，交付前带检查。<br><sub>适合：竖屏宣传片 · 也在：[动态文字 · 歌词](../styles/type.md)</sub> | 技能<br><sub>AGPL-3.0</sub> | 491 | 2026‑07 |
| **[lemo-wake](https://github.com/lemomo-ai/lemo-wake)** | 给 Claude Code 一张图，它把文字、物体和人物拆开用代码重建，做成约 5 秒、首尾无缝的循环动图。<br><sub>适合：照片动图 · Logo 动效 · 也在：[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 代码和文档用 CC BY-NC 4.0，不能商用。可选的本地小模型负责抠图、估深度和补背景（LaMa），下载前会先询问；不用图像生成。</sub> | Python / HTML<br><sub>见仓库</sub> | 473 | 2026‑10 |
| **[Agentic Product Demo](https://github.com/Alexwtlf/agentic-product-demo)** | 让 AI 编程助手用 Remotion 做产品演示视频，界面是用代码重建的，不是录屏。<br><sub>适合：产品演示视频</sub> | TypeScript<br><sub>见仓库</sub> | 412 | 2026‑08 |
| **[Wrap Anything](https://github.com/Butter-Creatives/wrap-anything)** | 把一份数据做成年度回顾竖屏短片：大数字、排行榜、开卡包，整支片子就是一个 p5.js 程序，点一下就能导出。<br><sub>适合：年度回顾 · 数据短片 · 也在：[数据可视化动画](../styles/data.md)、[扁平 MG 动效](../styles/mg.md)</sub><br><sub>⚠️ 自带的模板照着 Spotify 年度回顾做的，商用最好换成自己的样式。</sub> | JavaScript（p5.js）<br><sub>MIT</sub> | 404 | 2026‑12 |
| **[eian-riso-broll](https://github.com/YIAN6557/eian-riso-broll)** | 把口播稿交给 AI 编程助手，它挑出该配画面的句子，做成双色孔版印刷风格的竖屏动画。<br><sub>适合：口播配图动画 · 也在：[Riso · 剪纸拼贴](../styles/riso.md)</sub><br><sub>⚠️ 许可证只允许个人非商业使用。</sub> | JavaScript<br><sub>见仓库</sub> | 381 | 2026‑10 |
| **[Papercut Explainer](https://github.com/0xS4N4TG/papercut-explainer)** | 剪纸风竖屏讲解短视频，9 个技能加 Remotion 模板，背景和音效都在仓库里。<br><sub>适合：竖屏讲解 · 也在：[Riso · 剪纸拼贴](../styles/riso.md)</sub> | TypeScript<br><sub>MIT</sub> | 321 | 2026‑12 |
| **[Creator Style Kit](https://github.com/threeaus/creator-style-kit)** | 18 套竖屏 HyperFrames 视频风格（字体、配色、动效、音效、构图）。<br><sub>适合：竖屏短视频</sub> | Python<br><sub>MIT</sub> | 65 | 2026‑10 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [HyperFrames](https://github.com/heygen-com/hyperframes) ↔ [Remotion](https://github.com/remotion-dev/remotion)：都把网页渲染成视频；HyperFrames 写 HTML/CSS，Remotion 写 React
- [fframes](https://github.com/dmtrKovalenko/fframes) ↔ [Remotion](https://github.com/remotion-dev/remotion)：都用代码写视频；fframes 用 Rust + SVG，主打速度
- [Universal Transition Shader](https://github.com/cashew-olddew/Universal-Transition-Shader) ↔ [GL Transitions](https://github.com/gl-transitions/gl-transitions)：都是着色器转场合集；一个用于 Godot

## 归档

另有 3 个超过一年没更新的，放在[归档](../lists/archive.md)里：[editly](https://github.com/mifi/editly)、[FFCreator](https://github.com/tnfe/FFCreator)、[Diffusion Studio Core](https://github.com/diffusionstudio/core)。

---

← [动态文字 · 歌词](type.md) · [画风索引](../README.md#index) · [手绘 · 白板 · 水彩](hand.md) →
