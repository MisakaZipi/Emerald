extends CharacterBody2D

@export var speed: float = 120.0
@export var interact_distance: float = 12.0

@onready var interact_area: Area2D = $InteractArea
@onready var sprite: Sprite2D = $Sprite2D

var facing: Vector2 = Vector2.DOWN
var _walk_time: float = 0.0
var _last_tile: Vector2i = Vector2i(-999, -999)
var _control_enabled: bool = true

signal stepped(world_pos: Vector2)

func _physics_process(delta: float) -> void:
    if not _control_enabled:
        velocity = Vector2.ZERO
        move_and_slide()
        return
    var input_dir := Vector2(
        Input.get_action_strength("ui_right") - Input.get_action_strength("ui_left"),
        Input.get_action_strength("ui_down") - Input.get_action_strength("ui_up")
    )

    # Lock to 4-direction movement (no diagonals), Pokemon-style.
    if abs(input_dir.x) > abs(input_dir.y):
        input_dir.y = 0.0
        input_dir.x = sign(input_dir.x)
    elif abs(input_dir.y) > 0.0:
        input_dir.x = 0.0
        input_dir.y = sign(input_dir.y)

    if input_dir.length_squared() > 0.0:
        facing = input_dir.normalized()
        _walk_time += delta
    else:
        _walk_time = 0.0

    velocity = input_dir.normalized() * speed
    move_and_slide()
    _update_sprite(input_dir)
    _update_interact_area()
    _emit_step()

func _emit_step() -> void:
    var tile := Vector2i(int(floor(global_position.x / 16.0)), int(floor(global_position.y / 16.0)))
    if tile != _last_tile:
        _last_tile = tile
        stepped.emit(global_position)

func set_control_enabled(enabled: bool) -> void:
    _control_enabled = enabled

func _update_sprite(input_dir: Vector2) -> void:
    var row := 0
    if abs(facing.x) > abs(facing.y):
        row = 2 if facing.x > 0.0 else 1
    else:
        row = 0 if facing.y > 0.0 else 3

    var base := row * 3
    if input_dir.length_squared() == 0.0:
        sprite.frame = base + 1
        return

    var anim := [0, 1, 2, 1]
    var idx := int(_walk_time * 8.0) % 4
    sprite.frame = base + anim[idx]

func _update_interact_area() -> void:
    if interact_area == null:
        return
    var dir := facing
    if abs(dir.x) > abs(dir.y):
        dir = Vector2(sign(dir.x), 0)
    else:
        dir = Vector2(0, sign(dir.y))
    if dir == Vector2.ZERO:
        dir = Vector2.DOWN
    interact_area.position = dir * interact_distance

func _unhandled_input(event: InputEvent) -> void:
    if DialogueBox.instance != null and DialogueBox.instance.visible:
        return
    if event.is_action_pressed("ui_accept"):
        _try_interact()

func _try_interact() -> void:
    var areas := interact_area.get_overlapping_areas()
    if areas.is_empty():
        return
    for area in areas:
        if area.is_in_group("interactable") and area.has_method("interact"):
            area.interact(self)
            break
