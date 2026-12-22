[← 回到图鉴首页](../README.md#index) · [English](procgen.en.md)

# 程序化生成 · 波函数坍缩 · Procedural Generation

<img src="../assets/styles/procgen.png" alt="程序化生成 · 波函数坍缩" width="420">

> 从小样图长出地图、城市和迷宫，生成过程本身就是动画

18 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=procgen#table-sec) · 相近的画风：[3D 渲染](3d.md)、[地图 · 路线动画](map.md)、[着色器 · 迷幻光影](shader.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse)** | 波函数坍缩算法：从一张小样图生成无限变化的像素图和地图，生成过程本身就很好看。<br><sub>适合：程序化生成 · 也在：[像素 · 复古](../styles/pixel.md)</sub> | C#<br><sub>见仓库</sub> | 25.7k | 2026‑10 |
| **[MarkovJunior](https://github.com/mxgmn/MarkovJunior)** | 同作者的程序化生成语言，用重写规则逐步长出迷宫、城市、体素建筑，附 153 个示例动画。<br><sub>适合：程序化生成 · 也在：[像素 · 复古](../styles/pixel.md)、[等距 · 体素](../styles/iso.md)</sub> | C#<br><sub>MIT</sub> | 8.7k | 2026‑03 |
| **[Fantasy Map Generator](https://github.com/Azgaar/Fantasy-Map-Generator)** | 程序化生成可交互的奇幻世界地图：大陆、河流、国家、城镇都能调。<br><sub>适合：奇幻地图 · 也在：[地图 · 路线动画](../styles/map.md)</sub> | JavaScript<br><sub>见仓库</sub> | 6.3k | 2026‑12 |
| **[mapgen4](https://github.com/redblobgames/mapgen4)** | Red Blob Games 的程序化荒野地图生成器，手绘风等高线和河流。<br><sub>适合：程序化地图 · 也在：[地图 · 路线动画](../styles/map.md)</sub> | TypeScript<br><sub>Apache-2.0</sub> | 993 | 2026‑12 |

## 其他在更新的工具 · 12

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[FastNoiseLite](https://github.com/Auburn/FastNoiseLite)** | 跨语言的噪声函数库（C#、C++、GLSL、JS、Rust 等），流场、地形、纹理的基础材料。<br><sub>适合：噪声函数 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | 多语言<br><sub>MIT</sub> | 3.7k | 2026‑10 |
| **[GLSL Studies](https://github.com/gokayfem/glsl-studies)** | 一千段会动的着色器小品：地形、织物、毛发、齿轮都有，点开就能播，代码随便翻。<br><sub>适合：着色器素材 · 学习 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | GLSL<br><sub>MIT</sub> | 2.3k | 2026‑12 |
| **[Bonsai](https://github.com/scallyw4g/bonsai)** | 程序化生成的体素引擎，地形和建筑都由代码长出来。<br><sub>适合：程序化体素 · 也在：[等距 · 体素](../styles/iso.md)、[3D 渲染](../styles/3d.md)</sub> | C<br><sub>WTFPL</sub> | 1.5k | 2026‑12 |
| **[TerraForge3D](https://github.com/Jaysmito101/TerraForge3D)** | 程序化地形生成和贴图工具，节点式编辑。<br><sub>适合：程序化地形 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 以图形界面为主。</sub> | C++<br><sub>MIT</sub> | 1.3k | 2026‑10 |
| **[THREE.Terrain](https://github.com/IceCreamYou/THREE.Terrain)** | 给 three.js 用的程序化地形生成引擎。<br><sub>适合：程序化地形 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript<br><sub>MIT</sub> | 940 | 2026‑12 |
| **[Procedural Terrains](https://github.com/ZyFou/ProceduralTerrains)** | three.js 程序化地形工作室：高度和地貌在 GPU 上计算，能做地块、无限地形、星球和微缩场景，带水面和体积云。<br><sub>适合：地形 · 微缩场景 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 附带可选的 Unity 和 Blender 导出插件，画面本身由 three.js 渲染。</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 782 | 2026‑11 |
| **[mote](https://github.com/3merillon/mote)** | 一整颗星球在浏览器里现算出来，从太空一路飞到脚边的石子，还能拖动太阳看日落。<br><sub>适合：星球航拍 · 背景 · 也在：[3D 渲染](../styles/3d.md)、[星空 · 宇宙](../styles/space.md)</sub><br><sub>⚠️ 只支持电脑版 Chrome / Edge 157 以上，1080p 约占 5 GB 显存。</sub> | TypeScript / WebGPU<br><sub>MIT</sub> | 351 | 2026‑12 |
| **[TSL Textures](https://github.com/boytchev/tsl-textures)** | three.js 着色语言 TSL 的程序化纹理合集：大理石、木纹、云、星空。<br><sub>适合：程序化纹理 · 也在：[着色器 · 迷幻光影](../styles/shader.md)</sub> | three.js / TSL<br><sub>MIT</sub> | 299 | 2026‑12 |
| **[csakura](https://github.com/realstrawhat/csakura)** | 在终端里种一棵樱花树，每次长得都不一样，花瓣被风吹落，积在地上再慢慢消失。<br><sub>适合：终端动画 · 背景素材 · 也在：[ASCII · 终端](../styles/ascii.md)</sub> | C<br><sub>MIT</sub> | 272 | 2026‑12 |
| **[World Orogen](https://github.com/raguilar011095/planet_heightmap_generation)** | 在浏览器里造一颗星球：先算板块怎么撞，再长出山脉、气候、冰川和河流，拉几下滑块就换一颗。<br><sub>适合：地图 · 场景素材 · 也在：[地图 · 路线动画](../styles/map.md)</sub> | JavaScript<br><sub>GPL-3.0</sub> | 173 | 2026‑11 |
| **[Galaxy Explorer](https://github.com/zjoooooo/galaxy-explorer)** | 像油画一样的银河系，笔触由显卡现画。能从旋臂一路飞进太阳系，路上有流星、彗星和超新星。<br><sub>适合：互动场景 · 背景素材 · 也在：[星空 · 宇宙](../styles/space.md)</sub><br><sub>⚠️ 行星表面用了 NASA 的贴图，几个邻近星系参考了真实照片。</sub> | HTML（three.js）<br><sub>MIT</sub> | 103 | 2026‑10 |
| **[Sakura Realm](https://github.com/Leonxlnx/sakura-realm)** | 一棵用代码长出来的樱花树，几十万朵花，周围是随风起伏的草地和会变天的云，没用一张图片文件。<br><sub>适合：互动场景 · 背景素材 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 30 | 2026‑08 |

## 让 AI 写代码的技能和作品 · 2

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[fable51-worlds](https://github.com/PhiloLabs/fable51-worlds)** | 一句话或一张照片交给一群 AI 助手，搭出能走进去的旧金山广场、京都老街，每栋楼都是代码生成的。<br><sub>适合：互动场景 · 短片 · 也在：[3D 渲染](../styles/3d.md)</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 539 | 2026‑09 |
| **[The Golden Line](https://github.com/StarKnightt/golden-line)** | 一趟开不完的蒸汽火车，从傍晚一直开到天黑，沿途是麦田、湖和石桥，画面和声音全是代码做的。<br><sub>适合：短片 · 互动场景 · 也在：[3D 渲染](../styles/3d.md)</sub> | HTML（three.js、WebGPU）<br><sub>MIT</sub> | 432 | 2026‑12 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 想换工具：这些可以互相替换

- [mapgen4](https://github.com/redblobgames/mapgen4) ↔ [Fantasy Map Generator](https://github.com/Azgaar/Fantasy-Map-Generator)：都是程序化地图生成

## 常放在一起用

- [FastNoiseLite](https://github.com/Auburn/FastNoiseLite) + [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse)：都是程序化生成的基础工具

## 归档

另有 3 个超过一年没更新的，放在[归档](../lists/archive.md)里：[WFC 无限城市](https://github.com/marian42/wavefunctioncollapse)、[webgl-noise](https://github.com/ashima/webgl-noise)、[NoiseShader](https://github.com/keijiro/NoiseShader)。

---

← [人工生命 · 生长形态](alife.md) · [画风索引](../README.md#index) · [分形 · 混沌 · 数学艺术](fractal.md) →
