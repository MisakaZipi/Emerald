extends CharacterBody2D

@export var speed: float = 120.0

@onready var interact_area: Area2D = $InteractArea
@onready var sprite: Sprite2D = $Sprite2D

var facing: Vector2 = Vector2.DOWN
var _walk_time: float = 0.0
var _last_tile: Vector2i = Vector2i(-999, -999)

signal stepped(world_pos: Vector2)

func _physics_process(delta: float) -> void:
    var input_dir := Vector2(
        Input.get_action_strength("ui_right") - Input.get_action_strength("ui_left"),
        Input.get_action_strength("ui_down") - Input.get_action_strength("ui_up")
    )

    if input_dir.length_squared() > 0.0:
        facing = input_dir.normalized()
        _walk_time += delta
    else:
        _walk_time = 0.0

    velocity = input_dir.normalized() * speed
    move_and_slide()
    _update_sprite(input_dir)
    _emit_step()

func _emit_step() -> void:
    var tile := Vector2i(int(floor(global_position.x / 16.0)), int(floor(global_position.y / 16.0)))
    if tile != _last_tile:
        _last_tile = tile
        stepped.emit(global_position)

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

func _unhandled_input(event: InputEvent) -> void:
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
