# Godot 4 Pixel Sprite Sheet Starter

Minimal setup for crisp 2D pixel-art sprite sheets in **Godot 4.2 / 4.3+** using `AnimatedSprite2D`, `SpriteFrames`, and `TEXTURE_FILTER_NEAREST`.

## Files in This Folder

- [`player_sprite.gd`](player_sprite.gd) — `CharacterBody2D` script that drives `idle`, `walk`, and `attack` animations, enforces `CanvasItem.TEXTURE_FILTER_NEAREST`, flips horizontally on movement, and optionally slices a uniform PNG grid at runtime via `AtlasTexture`.
- Optional demo PNG generator: run `python3 ../scripts/generate_demo_sheet.py` from `godot4/` to generate a CC0 4-frame `128×32` test sheet (`assets/hero_32x32.png`, `4 columns × 1 row`, `32×32` frames: `0=idle`, `1-2=walk`, `3=attack`), or drop your own PNG into `assets/`.

## Step 1: Project Settings for Crisp Pixel Art

Open **Project → Project Settings** (enable **Advanced Settings**) and set:

| Setting Path | Value | Why |
| :--- | :--- | :--- |
| `rendering/textures/canvas_textures/default_texture_filter` | **Nearest** | Prevents blurry bilinear interpolation on pixel sprites |
| `rendering/2d/snap/snap_2d_transforms_to_pixel` | **On (`true`)** | Eliminates sub-pixel jitter on moving sprites |
| `rendering/2d/snap/snap_2d_vertices_to_pixel` | **On (`true`)** | Keeps pixel edges aligned on scaled viewports |
| `display/window/stretch/mode` | **`viewport`** *(or `canvas_items`)* | Preserves uniform pixel scale across resolutions |
| `display/window/stretch/scale_mode` | **`integer`** *(optional)* | Prevents uneven pixel sizes when scaling up |

## Step 2: Scene Setup (`AnimatedSprite2D` + `SpriteFrames`)

1. Create a new 2D scene with a `CharacterBody2D` root node (`Player`) and attach [`player_sprite.gd`](player_sprite.gd).
2. Add a child `AnimatedSprite2D` node (keep the default name `AnimatedSprite2D`).
3. Choose **either** workflow:
   - **Option A — Editor `SpriteFrames` (recommended for custom per-frame timing):**
     1. In the Inspector for `AnimatedSprite2D`, click **Sprite Frames → New SpriteFrames**, then open the **SpriteFrames** bottom panel.
     2. Create three animations: `idle` (4 FPS, loop on), `walk` (8 FPS, loop on), and `attack` (12 FPS, loop off).
     3. Click the **Add Frames from Sprite Sheet** grid icon, select `assets/hero_32x32.png`, set **Horizontal = 4** and **Vertical = 1**, then select the frames for each animation (`idle: 0`, `walk: 1, 2`, `attack: 0, 3, 0`).
   - **Option B — Zero-click runtime grid slice:**
     1. Leave `AnimatedSprite2D.sprite_frames` empty.
     2. Select `Player`, assign `assets/hero_32x32.png` to **Sprite Sheet Texture** in the Inspector, and confirm **Frame Size = (32, 32)**.
4. Set `AnimatedSprite2D → Texture → Filter` to **Nearest** (already enforced in `_ready()` by `player_sprite.gd`).
5. Add a `Camera2D` with `Zoom = Vector2(4, 4)` to inspect pixel crispness at 4× integer scale, then press **F6** to run the scene (`Arrow keys` to move, `Space`/`Enter` to attack).

## Common Godot 4 Pixel-Art Pitfalls

- **Blurry sprite in viewport despite Nearest project setting**: Check whether the parent `CanvasItem` overrides `Texture → Filter` to `Linear` instead of `Inherit` or `Nearest`.
- **Character hops vertically between frames**: Your sprite sheet frames do not share a consistent foot baseline. Inspect with onion skinning (e.g., via the free local [SpriteDash Sprite Sheet Slicer](https://spritedash.com/tools/sprite-sheet-slicer)) before importing.
- **Seam lines around tile or sprite edges**: Add 1–2 px transparent padding or edge extrusion when packing dense atlases, and keep `snap_2d_transforms_to_pixel` enabled.
