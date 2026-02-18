extends Area2D

@export var npc_id: String = ""

@onready var sprite: Sprite2D = $Sprite2D

var _lines: Array = []

func _ready() -> void:
    add_to_group("interactable")
    _load_data()

func _load_data() -> void:
    if npc_id == "":
        return
    var npc: Dictionary = Data.get_npc(npc_id)
    if npc.is_empty():
        return
    if npc.has("sprite"):
        var path: String = Data.to_res_path(String(npc["sprite"]))
        sprite.texture = load(path)
    if npc.has("dialogue"):
        var dialogue: Dictionary = Data.get_dialogue(String(npc["dialogue"]))
        if dialogue.has("lines"):
            _lines = dialogue["lines"]

func interact(_player: Node) -> void:
    if EventSystem.trigger_talk(npc_id):
        return
    if not _lines.is_empty():
        EventSystem.show_text(_lines)
