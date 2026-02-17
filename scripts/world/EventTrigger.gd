extends Area2D

@export var trigger_type: String = "battle"
@export var one_shot: bool = true

var _triggered := false

func _ready() -> void:
    body_entered.connect(_on_body_entered)

func _on_body_entered(body: Node) -> void:
    if _triggered and one_shot:
        return
    if body is CharacterBody2D:
        _triggered = true
        if trigger_type == "battle":
            Game.change_state(Game.STATE_BATTLE)
