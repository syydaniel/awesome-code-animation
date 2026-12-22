[← Back to the list](../README.en.md#index) · [Chinese version](vhs.md)

# VHS & Analog

<img src="../assets/styles/vhs.png" alt="VHS & Analog" width="420">

> Tape color bleed, signal jitter, scanlines and old TV texture

13 active projects · [Filter this style on the web version](https://syydaniel.github.io/awesome-code-animation/?lang=en&style=vhs#table-sec) · Close to: [Pixel & Retro](pixel.en.md), [Glitch & Post FX](glitch.en.md), [Shaders & Psychedelic](shader.en.md)

## Core: start with these

| Project | What it does | Written in, license | Stars | Updated |
| --- | --- | --- | ---: | --- |
| **[ntsc-rs](https://github.com/ntsc-rs/ntsc-rs)** | Open-source VHS effect: simulates NTSC signal and tape color bleed, jitter, and snow. Works standalone and as an AE, PR, and OFX plugin.<br><sub>Good for: VHS post-processing · Also in: [Glitch & Post FX](../styles/glitch.en.md)</sub> | Rust<br><sub>See repo</sub> | 2.8k | 2026‑12 |
| **[NTSC-CRT](https://github.com/LMP88959/NTSC-CRT)** | NTSC encoding/decoding simulation using only integer math, able to recreate how old consoles like the NES looked on a TV.<br><sub>Good for: CRT simulation · Also in: [Pixel & Retro](../styles/pixel.en.md)</sub> | C<br><sub>See repo</sub> | 587 | 2026‑07 |
| **[WebGL CRT Shader](https://github.com/gingerbeardman/webgl-crt-shader)** | Adjustable CRT shader for web canvas: scanlines, screen curvature, phosphor ghosting.<br><sub>Good for: CRT post-processing · Also in: [Shaders & Psychedelic](../styles/shader.en.md)</sub> | WebGL<br><sub>MIT</sub> | 186 | 2026‑01 |
| **[ShaderGlass](https://github.com/mausimus/ShaderGlass)** | Overlays retro shaders (CRT, pixel, and others) on the Windows desktop; screen-record to get a retro look.<br><sub>Good for: Retro post-processing · Also in: [Pixel & Retro](../styles/pixel.en.md), [Glitch & Post FX](../styles/glitch.en.md)</sub> | C++ (Windows)<br><sub>GPL-3.0</sub> | 4.5k | 2026‑12 |

## Other active tools · 9

| Project | What it does | Written in, license | Stars | Updated |
| --- | --- | --- | ---: | --- |
| **[cool-retro-term](https://github.com/Swordfish90/cool-retro-term)** | Terminal that imitates an old CRT monitor: scanlines, glow, screen curvature. Screen recordings come out looking retro.<br><sub>Good for: Retro terminals · Also in: [ASCII & Terminal](../styles/ascii.en.md), [Pixel & Retro](../styles/pixel.en.md)</sub> | QML / C++<br><sub>GPL-3.0</sub> | 26.6k | 2026‑05 |
| **[libretro GLSL Shaders](https://github.com/libretro/glsl-shaders)** | RetroArch shader collection: CRT scanlines, pixel upscaling, and other retro display effects.<br><sub>Good for: Retro post-processing · Also in: [Pixel & Retro](../styles/pixel.en.md), [Shaders & Psychedelic](../styles/shader.en.md)</sub> | GLSL<br><sub>See repo</sub> | 1.3k | 2026‑12 |
| **[NTSCRT](https://github.com/finnmckenty/NTSCRT)** | Retro TV / VHS image tool for macOS: ntsc-rs signal emulation plus RetroArch CRT shaders.<br><sub>Good for: Old TV look</sub> | Swift (macOS)<br><sub>GPL-3.0</sub> | 924 | 2026‑12 |
| **[GodotRetro](https://github.com/ahopness/GodotRetro)** | Retro post-processing effects pack for Godot: CRT, VHS, dithering, pixelation.<br><sub>Good for: Retro post-processing · Also in: [Shaders & Psychedelic](../styles/shader.en.md), [Pixel & Retro](../styles/pixel.en.md)</sub> | Godot Shader<br><sub>See repo</sub> | 831 | 2026‑07 |
| **[Retro Crisis Shaders](https://github.com/RetroCrisis/Retro-Crisis-GDV-NTSC)** | Collection of CRT shader presets for RetroArch, based on Guest Advanced NTSC. Recreates the look of various old TVs.<br><sub>Good for: CRT post-processing · Also in: [Pixel & Retro](../styles/pixel.en.md), [Shaders & Psychedelic](../styles/shader.en.md)</sub> | Slang Shader<br><sub>GPL-3.0</sub> | 487 | 2026‑09 |
| **[VHS Productions](https://github.com/dmitrykurash/vhs-productions)** | 69 filters modelled on the faults of real tape decks, picture tubes and video synths. Stack them in the browser and export an MP4.<br><sub>Good for: Video effects · Backgrounds · Also in: [Glitch & Post FX](../styles/glitch.en.md)</sub><br><sub>⚠️ It processes your own video rather than creating footage.</sub> | TypeScript (WebGL 2)<br><sub>MIT</sub> | 221 | 2026‑12 |
| **[NTSCplayer](https://github.com/ferropop/NTSCplayer)** | Media player that adds an NTSC / VHS look to video in real time during playback.<br><sub>Good for: Retro players</sub> | C++<br><sub>See repo</sub> | 145 | 2026‑10 |
| **[Ditherer](https://github.com/gyng/ditherer)** | A filter bench in the browser: stack dithering, palette reduction, glitch, VHS and print looks, let music drive the settings, and export GIF or video.<br><sub>Good for: Image and video filters · VJ · Also in: [Dither & 1-bit](../styles/dither.en.md), [Glitch & Post FX](../styles/glitch.en.md)</sub> | TypeScript (WebGL2 / WASM)<br><sub>MIT</sub> | 102 | 2026‑10 |
| **[VhsFx](https://github.com/NullTale/VhsFx)** | VHS post-processing effect for Unity URP.<br><sub>Good for: VHS post-processing · Also in: [Glitch & Post FX](../styles/glitch.en.md)</sub> | Unity<br><sub>See repo</sub> | 90 | 2026‑03 |

<sub>"See repo" means GitHub couldn't detect the license, so check the repository before commercial use.</sub>

## Swapping tools: these can stand in for each other

- [cool-retro-term](https://github.com/Swordfish90/cool-retro-term) ↔ [ShaderGlass](https://github.com/mausimus/ShaderGlass): Both can produce a CRT monitor look
- [Retro Crisis Shaders](https://github.com/RetroCrisis/Retro-Crisis-GDV-NTSC) ↔ [libretro GLSL Shaders](https://github.com/libretro/glsl-shaders): Both are retro shaders for RetroArch
- [WebGL CRT Shader](https://github.com/gingerbeardman/webgl-crt-shader) ↔ [cool-retro-term](https://github.com/Swordfish90/cool-retro-term): Both produce a CRT monitor look

## Archive

2 more with no update in over a year, kept in the [archive](../lists/archive.en.md): [ntscqt](https://github.com/JargeZ/ntscqt), [VHSEffect](https://github.com/zulubo/VHSEffect).

---

← [Flow & Wind Fields](flow.en.md) · [Style index](../README.en.md#index) · [Origami & Papercraft](origami.en.md) →
