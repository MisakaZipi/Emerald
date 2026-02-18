extends Area2D

@export var text: String = ""
@export var object_id: String = ""

func _ready() -> void:
    add_to_group("interactable")

func interact(_player: Node) -> void:
    if object_id != "" and EventSystem.trigger_interact(object_id):
        return
    EventSystem.show_text([{ "speaker": "", "text": text }])
