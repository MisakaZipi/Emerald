extends Node2D

@onready var world: Node2D = $World
@onready var battle: CanvasLayer = $Battle
@onready var dialogue: DialogueBox = $DialogueBox
@onready var bag_menu: CanvasLayer = $BagMenu

func _ready() -> void:
    Game.setup(self)
    Game.state_changed.connect(_on_state_changed)
    if battle.has_method("_on_state_changed"):
        Game.state_changed.connect(battle._on_state_changed)

    if bag_menu.has_signal("item_selected"):
        bag_menu.item_selected.connect(_on_bag_item_selected)
    if bag_menu.has_signal("closed"):
        bag_menu.closed.connect(_on_bag_closed)
    if dialogue != null:
        if dialogue.has_signal("dialogue_opened"):
            dialogue.dialogue_opened.connect(_on_dialogue_opened)
        if dialogue.has_signal("dialogue_closed"):
            dialogue.dialogue_closed.connect(_on_dialogue_closed)

    _on_state_changed(Game.state)

func _on_state_changed(new_state: String) -> void:
    match new_state:
        Game.STATE_FIELD:
            world.visible = true
            battle.visible = false
            bag_menu.visible = false
            if world.has_method("set_player_control_enabled"):
                world.set_player_control_enabled(true)
        Game.STATE_BATTLE:
            world.visible = false
            battle.visible = true
            if world.has_method("set_player_control_enabled"):
                world.set_player_control_enabled(false)
        Game.STATE_MENU:
            world.visible = false
            battle.visible = true
            bag_menu.visible = true
            if world.has_method("set_player_control_enabled"):
                world.set_player_control_enabled(false)
        _:
            world.visible = true
            battle.visible = false

func _on_bag_item_selected(item_id: String) -> void:
    BattleEngineBridge.player_choose_item(item_id)

func _on_bag_closed() -> void:
    Game.change_state(Game.STATE_BATTLE)

func _on_dialogue_opened() -> void:
    if world.has_method("set_player_control_enabled"):
        world.set_player_control_enabled(false)

func _on_dialogue_closed() -> void:
    if Game.state == Game.STATE_FIELD and world.has_method("set_player_control_enabled"):
        world.set_player_control_enabled(true)
