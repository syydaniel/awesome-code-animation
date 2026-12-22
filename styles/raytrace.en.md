[← Back to the list](../README.en.md#index) · [Chinese version](raytrace.md)

# Path Tracing

<img src="../assets/styles/raytrace.png" alt="Path Tracing" width="420">

> Physically correct light bounces, with soft shadows, caustics and depth of field

10 active projects · [Filter this style on the web version](https://syydaniel.github.io/awesome-code-animation/?lang=en&style=raytrace#table-sec) · Close to: [3D](3d.en.md), [Motion Graphics](mg.en.md), [Shaders & Psychedelic](shader.en.md)

## Core: start with these

| Project | What it does | Written in, license | Stars | Updated |
| --- | --- | --- | ---: | --- |
| **[three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer)** | GPU path tracing renderer for three.js, giving web 3D scenes realistic lighting, reflections, and depth of field.<br><sub>Good for: Realistic rendering · Also in: [3D](../styles/3d.en.md)</sub> | JavaScript<br><sub>MIT</sub> | 2.2k | 2026‑12 |
| **[THREE.js PathTracing Renderer](https://github.com/erichlof/THREE.js-PathTracing-Renderer)** | Real-time path tracing in the browser with bounced light, glass and depth of field, plus a long list of demos you can walk around in.<br><sub>Good for: Interactive scenes · Learning · Also in: [3D](../styles/3d.en.md)</sub> | GLSL (three.js)<br><sub>CC0-1.0</sub> | 2.3k | 2026‑11 |
| **[Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3)** | Research-grade physically based renderer. Build scenes and render frame-by-frame animation with Python scripts.<br><sub>Good for: Realistic rendering · Also in: [3D](../styles/3d.en.md)</sub> | C++ / Python<br><sub>See repo</sub> | 3.1k | 2026‑12 |
| **[mutracer](https://github.com/pissang/mutracer)** | WebGPU physically based path tracer, written by one of the ECharts authors.<br><sub>Good for: Realistic rendering · Also in: [3D](../styles/3d.en.md)</sub> | TypeScript / WebGPU<br><sub>MIT</sub> | 272 | 2026‑12 |
| **[retrace.gl](https://github.com/stasilo/retrace.gl)** | Define signed distance field CSG shapes in code, ray trace them, and export the result.<br><sub>Good for: Ray-traced 3D · Also in: [Shaders & Psychedelic](../styles/shader.en.md), [3D](../styles/3d.en.md)</sub> | JavaScript<br><sub>GPL-3.0</sub> | 197 | 2026‑10 |

## Other active tools · 2

| Project | What it does | Written in, license | Stars | Updated |
| --- | --- | --- | ---: | --- |
| **[CPU Path Tracing Course](https://github.com/HeaoYe/CPUPathTracing)** | Code for a Bilibili course: write a realistic renderer from scratch, lecture by lecture, up to metal, glass, environment lighting and spectral rendering.<br><sub>Good for: Chinese tutorials</sub><br><sub>⚠️ It renders single still frames.</sub> | C++<br><sub>MIT</sub> | 68 | 2026‑08 |
| **[ShadyTracer](https://github.com/lampmaker/ShadyTracer)** | A path tracer that runs in a web page. Shapes are written as code, prisms split light, and you can keyframe camera and lights to export MP4 or GIF.<br><sub>Good for: 3D shorts · Product shots · Also in: [3D](../styles/3d.en.md)</sub><br><sub>⚠️ Built mainly for lighting design, so you can ignore the measuring tools. Still in development.</sub> | JavaScript (WebGPU)<br><sub>MIT</sub> | 32 | 2026‑12 |

## Skills and films where AI writes the code · 3

| Project | What it does | Written in, license | Stars | Updated |
| --- | --- | --- | ---: | --- |
| **[vork](https://github.com/voyager-so/vork)** | The agent writes the scene and your own GPU renders it: ray-traced glass and metal, water, fire and smoke, plus titles and charts.<br><sub>Good for: 3D shorts · VFX · Also in: [3D](../styles/3d.en.md), [Motion Graphics](../styles/mg.en.md)</sub><br><sub>⚠️ Needs an Apple Silicon Mac or a recent NVIDIA / AMD GPU. Paid cloud rendering is optional.</sub> | Rust<br><sub>MIT OR Apache-2.0</sub> | 2.8k | 2026‑12 |
| **[Robot Vacuum POV](https://github.com/moritzkremb/robovac-pov)** | A 53-second short from a robot vacuum's point of view that looks filmed. Room, rug, sunlight and camera shake are all computed in code; renderer source and prompt included.<br><sub>Good for: Realistic short film · Also in: [3D](../styles/3d.en.md)</sub><br><sub>⚠️ Renders only on Apple silicon Macs (about an hour on the author's M5). No license in the repo.</sub> | C++ / Metal<br><sub>See repo</sub> | 45 | 2026‑11 |
| **[Higgsfield Video Engineer](https://github.com/higgsfield-ai/higgsfield-video-engineer)** | Has a coding agent build characters and sets in code, then renders them with its own path tracer. It handles felt, paper, clay and glass.<br><sub>Good for: Shorts · Also in: [3D](../styles/3d.en.md)</sub><br><sub>⚠️ The workflow uses generated images as references to compare against; they never appear in the film.</sub> | JavaScript (WebGPU)<br><sub>MIT</sub> | 31 | 2026‑12 |

<sub>"See repo" means GitHub couldn't detect the license, so check the repository before commercial use.</sub>

## Swapping tools: these can stand in for each other

- [mutracer](https://github.com/pissang/mutracer) ↔ [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer): Both do path tracing in the browser

## Archive

3 more with no update in over a year, kept in the [archive](../lists/archive.en.md): [Yocto/GL](https://github.com/xelatihy/yocto-gl), [GLSL-PathTracer](https://github.com/knightcrawler25/GLSL-PathTracer), [ToyPathTracer](https://github.com/aras-p/ToyPathTracer).

---

← [Geometric & Low-poly](geo.en.md) · [Style index](../README.en.md#index) · [Space & Stars](space.en.md) →
