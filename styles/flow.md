[← 回到图鉴首页](../README.md#index) · [English](flow.en.md)

# 流场 · 风场 · Flow & Wind Fields

<img src="../assets/styles/flow.png" alt="流场 · 风场" width="420">

> 成千上万的粒子顺着矢量场流动，像丝线、像风

13 个在更新的项目 · [在网页版里筛选这种画风](https://syydaniel.github.io/awesome-code-animation/?lang=zh&style=flow#table-sec) · 相近的画风：[3D 渲染](3d.md)、[数学讲解风](math.md)、[生成艺术 · 几何](gen.md)

## 核心：先用这几个

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[webgl-wind](https://github.com/mapbox/webgl-wind)** | Mapbox 的 WebGL 风场粒子可视化，几十万个粒子在地图上随风流动。<br><sub>适合：风场动画 · 也在：[地图 · 路线动画](../styles/map.md)</sub> | JavaScript / WebGL<br><sub>ISC</sub> | 1.1k | 2026‑08 |
| **[FieldPlay](https://github.com/anvaka/fieldplay)** | 写一个向量场公式，成千上万的粒子就沿着它流动，画面像流动的丝线。<br><sub>适合：矢量场动画 · 也在：[数学讲解风](../styles/math.md)</sub> | JavaScript / GLSL<br><sub>MIT</sub> | 1.3k | 2026‑11 |
| **[flow-fields](https://github.com/romellogoodman/flow-fields)** | 创建流场的 JavaScript 库，画出顺着噪声流动的线条。<br><sub>适合：流场生成艺术 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | JavaScript<br><sub>MIT</sub> | 310 | 2026‑09 |
| **[Cyber Ocean](https://github.com/SahilK-027/Cyber-Ocean)** | three.js 做的 3D 流场粒子海洋，配自定义后期效果。<br><sub>适合：3D 粒子 · 也在：[3D 渲染](../styles/3d.md)、[粒子 · 流体 · 物理](../styles/particle.md)</sub> | three.js<br><sub>见仓库</sub> | 82 | 2026‑06 |

## 其他在更新的工具 · 9

| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |
| --- | --- | --- | ---: | --- |
| **[living-ascii](https://github.com/yusen-dev/living-ascii)** | 丢一张图进去，变成像草一样随风摆的字符画，能导出首尾接得上的 MP4。<br><sub>适合：循环背景 · 封面动图 · 也在：[ASCII · 终端](../styles/ascii.md)、[着色器 · 迷幻光影](../styles/shader.md)</sub> | JavaScript（three.js）<br><sub>MIT</sub> | 921 | 2026‑11 |
| **[WebGPU Water](https://github.com/jeantimex/webgpu-water)** | 一池能用手搅动的水，水面有反射折射，池底有跟着晃的光斑。把经典的 WebGL Water 搬到了 WebGPU。<br><sub>适合：互动场景 · 学习 · 也在：[3D 渲染](../styles/3d.md)</sub> | TypeScript（WebGPU）<br><sub>MIT</sub> | 291 | 2026‑06 |
| **[WebGPU Fluid](https://github.com/jeantimex/fluid)** | 几万个粒子当水来算，能推能拉能放障碍物，同一份水有小球、透明水体、体积渲染几种画法。<br><sub>适合：互动场景 · 学习 · 也在：[粒子 · 流体 · 物理](../styles/particle.md)</sub> | TypeScript（WebGPU）<br><sub>MIT</sub> | 140 | 2026‑04 |
| **[Globes](https://github.com/willwaltz/globes)** | 一个装着水的玻璃球，歪一歪水就晃，摇一摇会起泡沫、挂水珠，里面还能换成锦鲤或者海草。<br><sub>适合：互动场景 · 背景素材 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 要支持 WebGPU 的浏览器和比较好的显卡。</sub> | TypeScript（three.js、WebGPU）<br><sub>MIT</sub> | 76 | 2026‑10 |
| **[wet-paint-flow](https://github.com/simonxxooxxoo/wet-paint-flow)** | 实时 three.js 流场画笔，画出带湿润厚涂质感的贝塞尔笔触。<br><sub>适合：流场绘画 · 也在：[手绘 · 白板 · 水彩](../styles/hand.md)</sub> | three.js<br><sub>MIT</sub> | 74 | 2026‑08 |
| **[spectrometry.mp4](https://github.com/ec175/spectrometry_public)** | 一个科普视频号的全套画面代码：风洞、电场线、示波器、分子轨道，每个都能单独跑出一段视频。<br><sub>适合：科普短片 · 学习 · 也在：[示波器 · 矢量光线](../styles/scope.md)、[数学讲解风](../styles/math.md)</sub> | Python<br><sub>MIT</sub> | 62 | 2026‑11 |
| **[neon](https://github.com/Stanko/neon)** | 用二维向量场生成的霓虹线条生成艺术。<br><sub>适合：生成艺术 · 也在：[生成艺术 · 几何](../styles/gen.md)</sub> | JavaScript<br><sub>见仓库</sub> | 44 | 2026‑01 |
| **[墨韵](https://github.com/axtonliu/moyun)** | 打开网页，一支看不见的笔自己画山水：先远山后皴染，最后题诗盖章。墨会在纸上晕开，也能自己动手画。<br><sub>适合：互动场景 · 背景素材 · 也在：[水墨 · 水彩](../styles/ink.md)</sub> | HTML（WebGL2）<br><sub>MIT</sub> | 34 | 2026‑09 |
| **[Vector Space Adventure](https://github.com/anvaka/vector-space-adventure)** | 开着飞船在三维、四维矢量场里飞，按住鼠标就放出一束束线，看它们顺着场流动。<br><sub>适合：3D 流场 · 也在：[3D 渲染](../styles/3d.md)</sub><br><sub>⚠️ 需要支持 WebGPU 的浏览器。</sub> | JavaScript（WebGPU）<br><sub>MIT</sub> | 29 | 2026‑11 |

<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>

## 归档

另有 1 个超过一年没更新的，放在[归档](../lists/archive.md)里：[earth](https://github.com/cambecc/earth)。

---

← [落沙 · 像素物理](sand.md) · [画风索引](../README.md#index) · [VHS · 模拟信号](vhs.md) →
