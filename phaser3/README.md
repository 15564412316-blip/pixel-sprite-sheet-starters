# Phaser 3 Pixel Sprite Sheet Starter

Minimal zero-build HTML5 + Phaser 3 starter for loading a uniform PNG sprite sheet with crisp Nearest-Neighbor pixel scaling.

## Files in This Folder

- [`index.html`](index.html) — Loads Phaser 3.80.1 from CDN with `image-rendering: pixelated` canvas CSS.
- [`game.js`](game.js) — Configures `pixelArt: true`, `antialias: false`, `roundPixels: true`, loads `assets/hero_32x32.png` via `this.load.spritesheet()` (with an automatic 128×32 4-frame fallback canvas spritesheet if the PNG has not been generated yet), registers `hero-idle`, `hero-walk`, and `hero-attack` animations, and binds keyboard movement (`Arrow Keys` / `A`, `D`, `Space`, `1/2/3`).

## Run Locally

```bash
# Optional: generate the CC0 128x32 demo PNG into godot4/assets/ and phaser3/assets/
python3 scripts/generate_demo_sheet.py

# Serve phaser3/ over local HTTP
cd phaser3
python3 -m http.server 8080
# Open http://localhost:8080 in your browser
```

## Replacing the Demo Sheet with Your Own PNG

1. Drop your PNG into `phaser3/assets/` and update `SHEET_CONFIG` at the top of [`game.js`](game.js):
   - Set `frameWidth` and `frameHeight` to your exact cell dimensions (for example `16`, `32`, `48`, or `64`).
   - If your sheet has outer border padding or gaps between cells, set `margin` and `spacing` in pixels.
2. Update the `frames` indices and `frameRate` values in `this.anims.create(...)`.
3. Keep `setOrigin(0.5, 1)` so sprites stand cleanly on ground lines when switching between frames of different heights.
