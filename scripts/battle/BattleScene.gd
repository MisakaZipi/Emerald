extends CanvasLayer

@onready var label: Label = $Label

func _ready() -> void:
    hide()

func _on_state_changed(new_state: String) -> void:
    if new_state == Game.STATE_BATTLE:
        _refresh()

func _refresh() -> void:
    var enc := BattleSystem.current_encounter
    if enc.is_empty():
        label.text = "Battle (placeholder)\nPress Enter to exit"
        return
    var monster_id := String(enc.get("monster_id", ""))
    var level := int(enc.get("level", 1))
    var species := PokemonSystem.get_species(monster_id)
    var name := String(species.get("name", monster_id))
    label.text = "Wild %s Lv.%d\nPress Enter to exit" % [name, level]

func _unhandled_input(event: InputEvent) -> void:
    if not visible:
        return
    if event.is_action_pressed("ui_accept"):
        BattleSystem.end_battle()
