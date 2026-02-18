extends Node

signal battle_started(battle_type: String)
signal turn_started(turn_number: int)
signal action_executed(action: Dictionary)
signal battle_ended(result: String)
signal battle_log(text: String)

const BattleStateScript = preload("res://scripts/gameplay/battle/battle_state.gd")

@onready var turn_manager: Node = $TurnManager
@onready var damage_calculator: Node = $DamageCalculator

var state: RefCounted = BattleStateScript.new()
var _rng := RandomNumberGenerator.new()
var _stages: Dictionary = {}

func _ready() -> void:
    _rng.randomize()

func start_wild_battle(encounter: Dictionary, env: Dictionary = {}) -> void:
    _reset_state()
    state.battle_type = BattleStateScript.BattleType.WILD
    state.battle_bg = String(env.get("battle_bg", ""))
    _setup_player_party()
    var monster_id := String(encounter.get("monster_id", ""))
    var level := int(encounter.get("level", 2))
    var enemy := PokemonSystem.create_instance(monster_id, level)
    if enemy == null:
        battle_ended.emit("no_enemy")
        return
    state.enemy_party = [enemy]
    state.enemy_active = enemy
    _enter_battle()

func start_trainer_battle(trainer: Dictionary) -> void:
    _reset_state()
    state.battle_type = BattleStateScript.BattleType.TRAINER
    state.trainer = trainer
    state.battle_bg = "res://assets/battle/bg_route.png"
    _setup_player_party()
    var team: Array = trainer.get("team", [])
    for entry in team:
        if not (entry is Dictionary):
            continue
        var mon_id := String(entry.get("monster_id", ""))
        var level := int(entry.get("level", 5))
        var inst := PokemonSystem.create_instance(mon_id, level)
        if inst != null and entry.has("moves") and entry["moves"] is Array:
            inst.moves = entry["moves"]
        if inst != null:
            state.enemy_party.append(inst)
    if state.enemy_party.is_empty():
        battle_ended.emit("no_enemy")
        return
    state.enemy_active = state.enemy_party[0]
    _enter_battle()

func player_select_action(action: Dictionary) -> void:
    if state.phase != BattleStateScript.Phase.COMMAND:
        return
    _resolve_turn(action)

func get_valid_actions() -> Array:
    return ["fight", "bag", "run"]

func _enter_battle() -> void:
    state.phase = BattleStateScript.Phase.START
    state.turn_count = 0
    battle_started.emit("wild" if state.battle_type == BattleStateScript.BattleType.WILD else "trainer")
    state.phase = BattleStateScript.Phase.COMMAND
    battle_log.emit(_intro_text())

func _intro_text() -> String:
    if state.battle_type == BattleStateScript.BattleType.WILD:
        return "A wild %s appeared!" % state.enemy_active.name
    return "%s challenges you!" % String(state.trainer.get("name", "Trainer"))

func _resolve_turn(player_action: Dictionary) -> void:
    state.phase = BattleStateScript.Phase.RESOLVE
    state.turn_count += 1
    turn_started.emit(state.turn_count)

    var enemy_action := _decide_enemy_action()
    var order: Array = turn_manager.get_turn_order(state.player_active, state.enemy_active, _get_priority(player_action), _get_priority(enemy_action))

    for side in order:
        if side == "player":
            if _execute_action(state.player_active, state.enemy_active, player_action, true):
                return
        else:
            if _execute_action(state.enemy_active, state.player_active, enemy_action, false):
                return

    state.phase = BattleStateScript.Phase.COMMAND

func _execute_action(attacker: PokemonInstance, defender: PokemonInstance, action: Dictionary, _is_player: bool) -> bool:
    var action_type := String(action.get("type", ""))
    if action_type == "run":
        if state.battle_type == BattleStateScript.BattleType.TRAINER:
            battle_log.emit("Can't run from a trainer battle!")
            return false
        if _attempt_escape():
            battle_log.emit("Got away safely!")
            battle_ended.emit("run")
            return true
        battle_log.emit("Can't escape!")
        return false

    if action_type == "item":
        return _use_item(action)

    if action_type == "move":
        var move_id := String(action.get("move_id", ""))
        var move := PokemonSystem.get_move(move_id)
        if move.is_empty():
            move = { "power": 40, "accuracy": 100, "category": "physical", "name": "Struggle", "effect_script": "damage/basic", "priority": 0 }
        battle_log.emit("%s used %s!" % [attacker.name, move.get("name", move_id)])
        var accuracy := int(move.get("accuracy", 100))
        if _rng.randi_range(0, 99) >= accuracy:
            battle_log.emit("It missed!")
            return false
        var mult := {
            "atk": _stat_multiplier(attacker, "atk"),
            "def": _stat_multiplier(defender, "def"),
            "spa": _stat_multiplier(attacker, "spa"),
            "spd2": _stat_multiplier(defender, "spd2")
        }
        var damage: int = damage_calculator.calculate(attacker, defender, move, mult)
        defender.current_hp = max(0, defender.current_hp - damage)
        battle_log.emit("It dealt %d damage." % damage)
        if defender.current_hp <= 0:
            return _on_faint(defender)
        return false

    return false

func _use_item(action: Dictionary) -> bool:
    var item_id := String(action.get("item_id", ""))
    var item: Dictionary = Data.get_item(item_id)
    if item.is_empty():
        battle_log.emit("Nothing happened.")
        return false
    if not InventorySystem.consume_item(item_id, 1):
        battle_log.emit("No usable item.")
        return false

    var item_type := String(item.get("type", ""))
    var effects: Array = item.get("effects", [])
    if item_type == "ball":
        if state.battle_type == BattleStateScript.BattleType.TRAINER:
            battle_log.emit("You can't catch a trainer's monster!")
            return false
        var rate := 1.0
        for eff in effects:
            if eff is Dictionary and eff.get("type") == "catch":
                rate = float(eff.get("rate", 1.0))
        if _attempt_capture(rate):
            battle_log.emit("Gotcha! %s was caught!" % state.enemy_active.name)
            battle_ended.emit("capture")
            return true
        battle_log.emit("Oh no! The monster broke free!")
        return false

    for eff2 in effects:
        if not (eff2 is Dictionary):
            continue
        var et := String(eff2.get("type", ""))
        if et == "heal_hp":
            var heal := int(eff2.get("value", 20))
            state.player_active.current_hp = min(state.player_active.get_max_hp(), state.player_active.current_hp + heal)
            battle_log.emit("%s recovered %d HP." % [state.player_active.name, heal])
            return false
        if et == "revive":
            if state.player_active.current_hp > 0:
                battle_log.emit("It won't have any effect.")
                return false
            var ratio := float(eff2.get("value", 0.5))
            var amount := int(state.player_active.get_max_hp() * ratio)
            state.player_active.current_hp = max(1, amount)
            battle_log.emit("%s was revived!" % state.player_active.name)
            return false
        if et == "heal_full":
            state.player_active.current_hp = state.player_active.get_max_hp()
            battle_log.emit("%s was fully restored!" % state.player_active.name)
            return false
        if et == "stat_up":
            var stat := String(eff2.get("stat", ""))
            var value := int(eff2.get("value", 1))
            _add_stage(state.player_active, stat, value)
            battle_log.emit("%s's %s rose!" % [state.player_active.name, stat])
            return false

    battle_log.emit("Nothing happened.")
    return false

func _decide_enemy_action() -> Dictionary:
    var moves: Array = state.enemy_active.moves
    var move_id := ""
    if not moves.is_empty():
        move_id = String(moves[0])
    return { "type": "move", "move_id": move_id }

func _get_priority(action: Dictionary) -> int:
    if action.get("type", "") != "move":
        return 0
    var move := PokemonSystem.get_move(String(action.get("move_id", "")))
    return int(move.get("priority", 0))

func _on_faint(fainted: PokemonInstance) -> bool:
    if fainted == state.enemy_active:
        battle_log.emit("%s fainted!" % fainted.name)
        if state.battle_type == BattleStateScript.BattleType.WILD:
            battle_ended.emit("win")
            return true
        var next := _next_enemy()
        if next == null:
            battle_log.emit("Trainer defeated!")
            battle_ended.emit("win")
            return true
        state.enemy_active = next
        battle_log.emit("Trainer sent out %s!" % next.name)
        return false
    battle_log.emit("%s fainted!" % fainted.name)
    battle_ended.emit("lose")
    return true

func _next_enemy() -> PokemonInstance:
    var idx: int = state.enemy_party.find(state.enemy_active)
    if idx == -1:
        return null
    if idx + 1 >= state.enemy_party.size():
        return null
    return state.enemy_party[idx + 1]

func _attempt_escape() -> bool:
    state.escape_attempts += 1
    var spd_p: int = state.player_active.get_stat("spd")
    var spd_w: int = state.enemy_active.get_stat("spd")
    if spd_p >= spd_w:
        return true
    var odds := int(floor(spd_p * 128.0 / max(1, spd_w)) + 30 * state.escape_attempts) % 256
    return _rng.randi_range(0, 255) < odds

func _attempt_capture(ball_bonus: float) -> bool:
    var species := PokemonSystem.get_species(state.enemy_active.species_id)
    var catch_rate := int(species.get("catch_rate", 200))
    var max_hp: int = state.enemy_active.get_max_hp()
    var cur_hp: int = state.enemy_active.current_hp
    var status_bonus := 1.0
    var x: float = (((3 * max_hp - 2 * cur_hp) * catch_rate * ball_bonus) / (3 * max_hp)) * status_bonus
    x = clamp(x, 1, 255)
    var y := int(floor(65536.0 / pow(255.0 / x, 0.1875)))
    for _i in range(4):
        if _rng.randi_range(0, 65535) >= y:
            return false
    return true

func _setup_player_party() -> void:
    if state.player_party.is_empty():
        if BattleSystem.player_party.is_empty():
            var starter := PokemonSystem.create_instance("m001_sprouty", 5)
            if starter != null:
                BattleSystem.player_party.append(starter)
        state.player_party = BattleSystem.player_party
    if not state.player_party.is_empty():
        state.player_active = state.player_party[0]

func _reset_state() -> void:
    state = BattleStateScript.new()
    _stages.clear()

func _get_stage(mon: PokemonInstance, stat: String) -> int:
    var key := mon
    if not _stages.has(key):
        _stages[key] = {}
    var bucket: Dictionary = _stages[key]
    return int(bucket.get(stat, 0))

func _add_stage(mon: PokemonInstance, stat: String, delta: int) -> void:
    var key := mon
    if not _stages.has(key):
        _stages[key] = {}
    var bucket: Dictionary = _stages[key]
    var cur := int(bucket.get(stat, 0))
    var next: int = int(clamp(cur + delta, -6, 6))
    bucket[stat] = next
    _stages[key] = bucket

func _stat_multiplier(mon: PokemonInstance, stat: String) -> float:
    var stage := _get_stage(mon, stat)
    if stage >= 0:
        return (2.0 + stage) / 2.0
    return 2.0 / (2.0 - stage)
