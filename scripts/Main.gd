extends Node2D

@onready var world: Node2D = $World
@onready var battle: CanvasLayer = $Battle
@onready var dialogue: DialogueBox = $DialogueBox

func _ready() -> void:
    Game.setup(self)
    Game.state_changed.connect(_on_state_changed)
    if battle.has_method("_on_state_changed"):
        Game.state_changed.connect(battle._on_state_changed)
    _on_state_changed(Game.state)

func _on_state_changed(new_state: String) -> void:
    match new_state:
        Game.STATE_FIELD:
            world.visible = true
            battle.visible = false
        Game.STATE_BATTLE:
            world.visible = false
            battle.visible = true
        _:
            world.visible = true
            battle.visible = false
