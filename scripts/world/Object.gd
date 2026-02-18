extends Area2D

@export var object_id: String = ""
@export var sprite_id: String = ""

@onready var sprite: Sprite2D = $Sprite2D

func _ready() -> void:
    add_to_group("interactable")
    _apply_sprite()

func _apply_sprite() -> void:
    if sprite_id == "":
        sprite.visible = false
        return
    var path: String = "res://assets/objects/%s.png" % sprite_id
    if ResourceLoader.exists(path):
        sprite.texture = load(path)
        sprite.visible = true
    else:
        sprite.visible = false

func set_sprite_id(new_id: String) -> void:
    sprite_id = new_id
    _apply_sprite()

func interact(_player: Node) -> void:
    if object_id != "" and EventSystem.trigger_interact(object_id):
        return
