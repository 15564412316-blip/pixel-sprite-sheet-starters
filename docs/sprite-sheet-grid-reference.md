# 2D Pixel Sprite Sheet Grid, Atlas & FPS Reference

*Last verified: 2026-12-31 | Engine targets: Godot 4, Phaser 3, Unity 2D, and WebGL HTML5 Canvas*

## Quick Reference Summary

For most 2D pixel-art games, start with **`16×16`** (retro handheld / dense tiles), **`32×32`** (indie platformer / top-down RPG standard), or **`64×64`** (detailed side-view combat & wide weapon swings). Keep texture atlases at **power-of-two dimensions (`≤ 2048×2048` for maximum mobile/WebGL safety, up to `4096×4096` for desktop)**, animate walk cycles at **8–12 FPS**, and lock every frame to a shared **bottom-center foot baseline**.

---

## 1. Standard Sprite Frame Grid Sizes

| Frame Size (px) | Typical Genre / Use Case | Frames per 512 px Row | Frames per 1024 px Row | Max Frames in 2048×2048 Atlas | Practical Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **16×16** | Retro 8-bit/NES/GBC characters, tiles, icons, projectiles | 32 | 64 | 16,384 | Fast to draw; limited space for extended melee swings (often expand combat frames to 32×32) |
| **24×24** | Compact top-down RPG sprites, cute roguelikes | 21 *(504 px used)* | 42 *(1008 px used)* | 7,225 *(85×85)* | Good middle ground; note 24 does not divide powers of two cleanly, leaving minor right/bottom margin |
| **32×32** | Modern indie platformers, Metroidvanias, top-down action RPGs | 16 | 32 | 4,096 | Most balanced default for Godot 4 & Phaser 3 starters; divides 512/1024/2048/4096 evenly |
| **48×48** | Expressive 16-bit/32-bit characters, detailed idle/walk poses | 10 *(480 px used)* | 21 *(1008 px used)* | 1,764 *(42×42)* | Popular for RPG Maker MV/MZ and high-readability tactical sprites |
| **64×64** | Side-view fighters, wide sword arcs, spell VFX, medium enemies | 8 | 16 | 1,024 | Divides power-of-two sheets cleanly; fits full melee swing arcs inside one uniform cell |
| **128×128** | Multi-part bosses, large explosions, hi-bit pixel art | 4 | 8 | 256 | Watch GPU texture budget; split heavy bosses into separate action sheets if an atlas exceeds 2048×2048 |

---

## 2. Power-of-Two (PoT) Texture Atlas Limits & Uncompressed VRAM

GPUs decompress PNG/WebP sprite sheets into raw pixel buffers in video memory. Uncompressed RGBA8 texture memory is calculated as:

```text
Uncompressed VRAM (bytes) = width × height × 4
```

| Atlas Size (px) | Pixel Count | Uncompressed RGBA8 VRAM | WebGL / Mobile Safety | Recommended Usage |
| :--- | :--- | :--- | :--- | :--- |
| **256×256** | 65,536 | **256 KB** | Universal | Single-character micro sheet, small UI icon set |
| **512×512** | 262,144 | **1.0 MB** | Universal | Full 32×32 character sheet (up to 256 frames) |
| **1024×1024** | 1,048,576 | **4.0 MB** | Universal | Character + VFX bundle or medium tileset |
| **2048×2048** | 4,194,304 | **16.0 MB** | Safe default on desktop, iOS, Android, and WebGL1/2 | Recommended maximum ceiling for cross-platform indie 2D builds |
| **4096×4096** | 16,777,216 | **64.0 MB** | Widely supported on modern desktop & WebGL2; heavy on older mobile GPUs | Desktop-first games or large combined packs; avoid loading many 4096 sheets simultaneously |

> **Why power-of-two dimensions still matter:** Modern WebGL2 and Godot 4 drivers accept non-power-of-two (NPOT) textures, but PoT widths/heights (`256`, `512`, `1024`, `2048`, `4096`) avoid driver-level padding surprises, keep atlas math predictable, and remain compatible with older mobile WebGL contexts.

---

## 3. Recommended Animation FPS & Frame Delays

Millisecond delay per frame is `1000 / FPS`. Lower FPS reads as weighty or relaxed; higher FPS reads as crisp combat impact.

| Animation State | Typical Frame Count | Recommended FPS | Delay per Frame (ms) | Loop Mode | Timing Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Idle (breathing)** | 2–6 frames | **4–6 FPS** | 167–250 ms | Loop (or Ping-Pong) | Subtle 1 px vertical bob reads clearly without visual noise |
| **Walk cycle** | 4–8 frames | **8–10 FPS** | 100–125 ms | Loop | Match foot contact frames to horizontal movement speed |
| **Run / sprint** | 6–8 frames | **10–14 FPS** | 71–100 ms | Loop | Forward lean + stronger arm/cape follow-through |
| **Jump (rise / apex / fall)** | 3–5 frames | **8–12 FPS** | 83–125 ms | One-shot per phase | Split into `jump_up`, `fall`, and `land` states rather than one fixed loop |
| **Melee attack** | 4–8 frames | **12–16 FPS** | 63–83 ms | One-shot | Hold anticipation 1–2 ticks longer, snap active slash frame fast, smooth recovery |
| **Hit / hurt recoil** | 2–3 frames | **10–12 FPS** | 83–100 ms | One-shot | Pair with brief flash/hitstop for clear combat feedback |
| **Death / defeat** | 4–8 frames | **8–12 FPS** | 83–125 ms | One-shot (hold last) | Hold final resting frame rather than looping |
| **2D VFX (slash, spark, hit)** | 4–10 frames | **12–24 FPS** | 42–83 ms | One-shot | Fast bursts look sharper at 15–24 FPS even when character art runs at 8–12 FPS |

---

## 4. Pre-Import Quality Checklist (Preventing Blurry & Jittering Sprites)

1. **Consistent cell dimensions**: Verify `sheet_width % frame_width == 0` and `sheet_height % frame_height == 0` (after subtracting `margin` and `spacing`).
2. **Locked foot baseline**: Every frame of a character should place the feet on the exact same pixel row (for example, `y = 29` inside a `32×32` cell) with centered horizontal mass so `flip_h` / `setFlipX(true)` never shifts the character sideways.
3. **Nearest-Neighbor filtering everywhere**:
   - **Godot 4**: `TEXTURE_FILTER_NEAREST` + `snap_2d_transforms_to_pixel = true`.
   - **Phaser 3**: `pixelArt: true`, `antialias: false`, `roundPixels: true`, plus CSS `image-rendering: pixelated`.
4. **No mixels (inconsistent pixel sizes)**: Avoid mixing scaled 1× and 2× art or soft anti-aliased edges inside pixel sprites.
5. **Pre-flight browser validation**: Before wiring a new sheet into your engine, you can check grid alignment, foot baseline (with onion skin), and frame timing locally in a browser tool such as [SpriteDash Sprite Sheet Slicer](https://spritedash.com/tools/sprite-sheet-slicer) or [SpriteDash Sprite Sheet Animator](https://spritedash.com/sprite-sheet-animator) (supports PNG/WebP up to 20 MiB and 4,096 px per side, zero login).
