extends Node

const PHASE_COMMAND := 1

var engine = preload("res://scenes/battle/BattleEngine.tscn").instantiate()

signal battle_updated
signal battle_log(text: String)
signal battle_finished(result: String)

var battle_bg: String = ""

func _ready() -> void:
    add_child(engine)
    engine.battle_log.connect(_on_battle_log)
    engine.battle_ended.connect(_on_battle_end)
    engine.battle_started.connect(_on_battle_started)

func _on_battle_started(_type: String) -> void:
    battle_bg = engine.state.battle_bg
    battle_updated.emit()

func _on_battle_log(text: String) -> void:
    battle_log.emit(text)

func _on_battle_end(result: String) -> void:
    battle_finished.emit(result)
    await _maybe_show_trainer_dialogue(result)
    Game.change_state(Game.STATE_FIELD)

func start_wild(encounter: Dictionary, env: Dictionary = {}) -> void:
    engine.start_wild_battle(encounter, env)
    Game.change_state(Game.STATE_BATTLE)

func start_trainer(trainer_id: String) -> void:
    var trainer := Data.get_trainer(trainer_id)
    engine.start_trainer_battle(trainer)
    Game.change_state(Game.STATE_BATTLE)

func player_choose_item(item_id: String) -> void:
    engine.player_select_action({"type": "item", "item_id": item_id})

func player_choose_run() -> void:
    engine.player_select_action({"type": "run"})

func player_choose_move(index: int) -> void:
    var move_id := ""
    if engine.state.player_active != null and index >= 0 and index < engine.state.player_active.moves.size():
        move_id = String(engine.state.player_active.moves[index])
    engine.player_select_action({"type": "move", "move_id": move_id})

func player_pokemon() -> PokemonInstance:
    return engine.state.player_active

func enemy_pokemon() -> PokemonInstance:
    return engine.state.enemy_active

func is_trainer_battle() -> bool:
    return engine.state.battle_type == 1

func current_trainer() -> Dictionary:
    return engine.state.trainer

func state_phase() -> int:
    return int(engine.state.phase)

func _maybe_show_trainer_dialogue(result: String) -> void:
    if not is_trainer_battle():
        return
    var trainer := current_trainer()
    var dialogue_id := ""
    if result == "win":
        dialogue_id = String(trainer.get("win_dialogue", ""))
    elif result == "lose":
        dialogue_id = String(trainer.get("lose_dialogue", ""))
    if dialogue_id == "":
        return
    var dialogue := Data.get_dialogue(dialogue_id)
    if dialogue.has("lines") and DialogueBox.instance != null:
        DialogueBox.instance.show_lines(dialogue["lines"])
        while DialogueBox.instance.visible:
            await get_tree().process_frame
