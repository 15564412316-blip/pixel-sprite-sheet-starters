extends CharacterBody2D
class_name PixelPlayerSprite

## Minimal Godot 4 (4.2 / 4.3+) pixel-art sprite sheet controller.
##
## Works in two ways:
## 1. Editor workflow: assign a pre-built SpriteFrames resource to your
##    child AnimatedSprite2D node (named "AnimatedSprite2D").
## 2. Programmatic grid workflow: assign `sprite_sheet_texture` (for example
##    `res://assets/hero_32x32.png`, 128x32 = 4 frames of 32x32) and leave
##    `AnimatedSprite2D.sprite_frames` empty — this script slices it into
##    AtlasTexture frames at startup with Nearest-Neighbor pixel filtering.

@export_group("Movement")
@export var move_speed: float = 120.0

@export_group("Sprite Sheet Grid (Optional Runtime Slice)")
@export var sprite_sheet_texture: Texture2D
@export var frame_size: Vector2i = Vector2i(32, 32)
@export var idle_fps: float = 4.0
@export var walk_fps: float = 8.0
@export var attack_fps: float = 12.0

@onready var sprite: AnimatedSprite2D = $AnimatedSprite2D

var _is_attacking: bool = false


func _ready() -> void:
	# Enforce crisp Nearest-Neighbor filtering so pixel art never blurs when scaled.
	sprite.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST

	if sprite.sprite_frames == null and sprite_sheet_texture != null:
		sprite.sprite_frames = build_sprite_frames_from_grid(
			sprite_sheet_texture,
			frame_size,
			{
				"idle": {"frames": [0], "fps": idle_fps, "loop": true},
				"walk": {"frames": [1, 2], "fps": walk_fps, "loop": true},
				"attack": {"frames": [0, 3, 0], "fps": attack_fps, "loop": false},
			}
		)

	sprite.animation_finished.connect(_on_animation_finished)
	if sprite.sprite_frames != null and sprite.sprite_frames.has_animation(&"idle"):
		sprite.play(&"idle")


func _physics_process(_delta: float) -> void:
	if Input.is_action_just_pressed(&"ui_accept") and not _is_attacking:
		_trigger_attack()
		return

	if _is_attacking:
		velocity = Vector2.ZERO
		move_and_slide()
		return

	var input_dir := Input.get_vector(&"ui_left", &"ui_right", &"ui_up", &"ui_down")
	velocity = input_dir * move_speed
	move_and_slide()

	# Snap rendered position to whole pixels to prevent sub-pixel shimmer.
	global_position = global_position.round()

	if input_dir.x != 0.0:
		sprite.flip_h = input_dir.x < 0.0

	if input_dir.length_squared() > 0.0:
		_play_if_available(&"walk")
	else:
		_play_if_available(&"idle")


func _trigger_attack() -> void:
	if sprite.sprite_frames == null or not sprite.sprite_frames.has_animation(&"attack"):
		return
	_is_attacking = true
	sprite.play(&"attack")


func _on_animation_finished() -> void:
	if sprite.animation == &"attack":
		_is_attacking = false
		_play_if_available(&"idle")


func _play_if_available(anim_name: StringName) -> void:
	if sprite.sprite_frames == null or not sprite.sprite_frames.has_animation(anim_name):
		return
	if sprite.animation != anim_name or not sprite.is_playing():
		sprite.play(anim_name)


static func build_sprite_frames_from_grid(
	sheet: Texture2D,
	cell_size: Vector2i,
	animations: Dictionary
) -> SpriteFrames:
	var frames := SpriteFrames.new()
	if frames.has_animation(&"default"):
		frames.remove_animation(&"default")

	var tex_size := sheet.get_size()
	var cols := maxi(1, int(tex_size.x) / maxi(1, cell_size.x))
	var rows := maxi(1, int(tex_size.y) / maxi(1, cell_size.y))
	var total_cells := cols * rows

	for anim_key in animations.keys():
		var anim_name := StringName(anim_key)
		var cfg: Dictionary = animations[anim_key]
		frames.add_animation(anim_name)
		frames.set_animation_speed(anim_name, float(cfg.get("fps", 8.0)))
		frames.set_animation_loop(anim_name, bool(cfg.get("loop", true)))

		for raw_idx in cfg.get("frames", []):
			var idx := int(raw_idx)
			if idx < 0 or idx >= total_cells:
				continue
			var col := idx % cols
			var row := idx / cols
			var atlas := AtlasTexture.new()
			atlas.atlas = sheet
			atlas.region = Rect2(
				Vector2(col * cell_size.x, row * cell_size.y),
				Vector2(cell_size.x, cell_size.y)
			)
			frames.add_frame(anim_name, atlas)

	return frames
