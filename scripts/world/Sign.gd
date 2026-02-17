extends Area2D

@export var text: String = ""

func _ready() -> void:
    add_to_group("interactable")

func interact(_player: Node) -> void:
    EventSystem.show_text([{ "speaker": "", "text": text }])
