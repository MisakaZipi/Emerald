extends Node

var current_encounter: Dictionary = {}
var player_party: Array = []

func start_wild(encounter: Dictionary) -> void:
    current_encounter = encounter
    Game.change_state(Game.STATE_BATTLE)

func on_battle_entered() -> void:
    pass

func end_battle() -> void:
    current_encounter = {}
    Game.change_state(Game.STATE_FIELD)
