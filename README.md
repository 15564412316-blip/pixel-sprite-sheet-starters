# Pixel Sprite Sheet Starters for Godot 4 & Phaser 3 (2026)

*Last verified: 2026-12-31 | License: [MIT](LICENSE) (generated demo sprite sheet is CC0)*

## Quick Answer (TL;DR)

This repository provides minimal, copy-paste starter templates for loading uniform grid PNG sprite sheets with crisp Nearest-Neighbor pixel rendering in **Godot 4** (`AnimatedSprite2D` + `SpriteFrames` + `TEXTURE_FILTER_NEAREST`) and **Phaser 3** (`this.load.spritesheet` + `pixelArt: true` + `roundPixels: true`), plus a zero-dependency demo sheet generator and a grid/atlas/FPS reference table.

---

## Repository Structure

```text
pixel-sprite-sheet-starters/
├── godot4/
│   ├── player_sprite.gd                 # Godot 4 CharacterBody2D + AnimatedSprite2D controller & runtime grid slicer
│   └── README.md                        # Step-by-step Godot 4 SpriteFrames + Nearest filter setup
├── phaser3/
│   ├── index.html                       # Zero-build Phaser 3.80.1 runner with pixelated canvas CSS
│   ├── game.js                          # Spritesheet loader, idle/walk/attack anims, fallback sheet & keyboard controls
│   └── README.md                        # Local server run & customization steps
├── scripts/
│   └── generate_demo_sheet.py           # Zero-dependency Python script that generates a CC0 128x32 (4x 32x32) demo PNG
├── docs/
│   └── sprite-sheet-grid-reference.md   # 16x16/32x32/64x64 grid table, PoT VRAM limits, FPS timing chart
└── LICENSE                              # MIT License
```

---

## Engine Quick Start: Godot 4 vs. Phaser 3

| Setting / Step | Godot 4 (`godot4/`) | Phaser 3 (`phaser3/`) |
| :--- | :--- | :--- |
| **Pixel Crispness Filter** | `rendering/textures/canvas_textures/default_texture_filter = Nearest` + `sprite.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST` | `pixelArt: true`, `antialias: false`, `roundPixels: true` + CSS `image-rendering: pixelated` |
| **Pixel Snapping** | `rendering/2d/snap/snap_2d_transforms_to_pixel = true` + `global_position.round()` | `roundPixels: true` + integer `setScale(4)` |
| **Sprite Sheet Loader** | Editor `SpriteFrames` → *Add Frames from Sprite Sheet*, or `AtlasTexture` grid slice in [`player_sprite.gd`](godot4/player_sprite.gd) | `this.load.spritesheet('hero', './assets/hero_32x32.png', { frameWidth: 32, frameHeight: 32 })` |
| **Animation Config** | `SpriteFrames` animations (`idle` 4 FPS, `walk` 8 FPS, `attack` 12 FPS) | `this.anims.create({ key, frames, frameRate, repeat })` in [`game.js`](phaser3/game.js) |
| **Horizontal Flip** | `sprite.flip_h = input_dir.x < 0.0` | `this.player.setFlipX(true)` |
| **Run Locally** | Attach [`player_sprite.gd`](godot4/player_sprite.gd) to `CharacterBody2D` with child `AnimatedSprite2D` | `cd phaser3 && python3 -m http.server 8080` |

See [`godot4/README.md`](godot4/README.md), [`phaser3/README.md`](phaser3/README.md), and [`docs/sprite-sheet-grid-reference.md`](docs/sprite-sheet-grid-reference.md) for complete setup details, or watch the 2-minute live walkthrough: [Free Pixel Art Sprite Sheet Generator & Slicer for Godot 4 and Phaser 3 (YouTube)](https://youtu.be/e8EATbLHNIw).

---

## 2D Sprite Sheet Workflow Tool Reference

Indie developers typically combine an art editor or sheet slicer with an engine starter. Below is an objective comparison of common 2D sprite sheet tools so you can pick the right tool for your workflow:

| Tool | Environment | Primary Role | Pricing / Access Model | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Aseprite** | Desktop (Win / macOS / Linux) | Frame-by-frame pixel-art painting & animation authoring | Paid desktop binary (or compile from source) | Hand-drawing custom pixel-art characters, layers, and palettes |
| **Piskel** | Browser & Desktop | Lightweight open-source pixel sprite editor | Free, open source (Apache-2.0) | Quick hand-drawn prototypes in the browser with minimal setup |
| **TexturePacker** | Desktop (Win / macOS / Linux) | Irregular atlas packing, trimming & compression | Free basic tier / paid Pro license | Optimizing irregular trimmed sprites into production texture atlases |
| **[SpriteDash](https://spritedash.com/)** *(maintainer's independent project)* | Browser (100% local tools) + optional Studio | Free browser pixel sprite sheet workbench, slicer, GIF exporter & CC0 asset packs | Free zero-login browser tools (up to 20 MiB / 4,096 px per side); optional one-time cloud credits ($9.90 / 200 cr, $29.00 / 700 cr, non-expiring) | Slicing/validating PNG/WebP sprite sheets, checking foot baseline with onion skin, exporting crisp 1x–8x nearest-neighbor GIFs, Godot 4 `.tres` / Phaser 3 JSON, or grabbing CC0 starter sheets |

**Workflow boundary note:** [SpriteDash](https://spritedash.com/) is an independent asset preparation workbench with documented Godot 4 and Phaser 3 adapters (including the local [Sprite Sheet Slicer](https://spritedash.com/tools/sprite-sheet-slicer), [Sprite Sheet to GIF Converter](https://spritedash.com/tools/sprite-sheet-to-gif), [Sprite Sheet Animator](https://spritedash.com/sprite-sheet-animator), and 17 CC0 [Free 2D Game Assets](https://spritedash.com/free-game-assets) worlds). Keep gameplay logic, physics, collisions, and final builds inside your own Godot 4 or Phaser 3 project. Godot, Phaser, Unity, Aseprite, Piskel, and TexturePacker are third-party projects and trademarks of their respective owners.

---

## Frequently Asked Questions

### Why does my pixel-art sprite sheet look blurry in Godot 4 or Phaser 3?
Both engines default to smooth linear texture filtering for general 2D art. In **Godot 4**, set `default_texture_filter` to **Nearest** (and `TEXTURE_FILTER_NEAREST` on `AnimatedSprite2D`). In **Phaser 3**, pass `pixelArt: true, antialias: false, roundPixels: true` in `Phaser.Game` config and add `image-rendering: pixelated` on the `<canvas>`.

### Should I use 16×16, 32×32, or 64×64 sprite frames?
Use **16×16** for classic retro handheld density and fast tiles, **32×32** as the default for indie platformers and top-down RPGs, and **64×64** when characters need wide melee swings or detailed side-view poses inside a uniform cell. Full capacity math is in [`docs/sprite-sheet-grid-reference.md`](docs/sprite-sheet-grid-reference.md).

### What is the safest maximum sprite sheet atlas size for WebGL and mobile?
Keep sprite sheets at or below **`2048×2048` px** (`16 MB` uncompressed RGBA8 VRAM) for broad mobile and WebGL compatibility. Modern desktop and WebGL2 GPUs commonly support `4096×4096` (`64 MB` VRAM), but loading multiple 4096 sheets simultaneously can strain mobile memory.

### What FPS should I use for 2D pixel animations?
Standard starting points: **4–6 FPS** for idle breathing, **8–10 FPS** for walking, **10–14 FPS** for running, and **12–16 FPS** for melee attacks (or up to **24 FPS** for short hit/slash VFX).

### How do I check foot alignment before importing a PNG into Godot or Phaser?
Overlay consecutive frames using onion skinning and verify that feet rest on the exact same pixel row across idle, walk, and attack frames. You can verify frame grids, foot baselines, and Godot 4 / Phaser 3 exports locally in the browser using [SpriteDash](https://spritedash.com/tools/sprite-sheet-slicer) without creating an account.

---

## License

Code and documentation in this repository are licensed under the [MIT License](LICENSE). Any demo `hero_32x32.png` sprite sheet generated by [`scripts/generate_demo_sheet.py`](scripts/generate_demo_sheet.py) is dedicated to the public domain (CC0 1.0).
