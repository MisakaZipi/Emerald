extends Node

signal battle_updated
signal battle_log(text: String)
signal battle_finished(result: String)

const STATE_START := "start"
const STATE_COMMAND := "command"
const STATE_RESOLVE := "resolve"
const STATE_END := "end"

var current_encounter: Dictionary = {}
var player_party: Array = []
var wild_pokemon: PokemonInstance = null
var player_pokemon: PokemonInstance = null
var trainer: Dictionary = {}
var trainer_team: Array = []
var trainer_index: int = 0
var state: String = STATE_START
var escape_attempts: int = 0
var battle_bg: String = ""
var _rng := RandomNumberGenerator.new()
var _bag_target: String = ""

func _ready() -> void:
    _rng.randomize()

func start_wild(encounter: Dictionary, env: Dictionary = {}) -> void:
    current_encounter = encounter
    battle_bg = String(env.get("battle_bg", ""))
    trainer = {}
    trainer_team = []
    trainer_index = 0
    if _setup_battle():
        Game.change_state(Game.STATE_BATTLE)
    else:
        end_battle()

func start_trainer(trainer_id: String) -> void:
    trainer = Data.get_trainer(trainer_id)
    trainer_team = trainer.get("team", [])
    trainer_index = 0
    battle_bg = "res://assets/battle/bg_route.png"
    current_encounter = {}
    if _setup_trainer_battle():
        Game.change_state(Game.STATE_BATTLE)
    else:
        end_battle()

func on_battle_entered() -> void:
    if wild_pokemon == null:
        _emit_log("No encounter found.")
        end_battle()
        return
    if trainer.is_empty():
        _emit_log("A wild %s appeared!" % wild_pokemon.name)
    else:
        _emit_log("%s challenges you!" % String(trainer.get("name", "Trainer")))
    state = STATE_COMMAND
    battle_updated.emit()

func end_battle() -> void:
    current_encounter = {}
    wild_pokemon = null
    player_pokemon = null
    trainer = {}
    trainer_team = []
    trainer_index = 0
    state = STATE_END
    Game.change_state(Game.STATE_FIELD)

func _setup_battle() -> bool:
    if player_party.is_empty():
        var starter := PokemonSystem.create_instance("m001_sprouty", 5)
        if starter != null:
            player_party.append(starter)
    if player_party.is_empty():
        return false
    player_pokemon = player_party[0]

    var monster_id := String(current_encounter.get("monster_id", ""))
    var level := int(current_encounter.get("level", 2))
    wild_pokemon = PokemonSystem.create_instance(monster_id, level)
    if wild_pokemon == null:
        return false
    escape_attempts = 0
    state = STATE_START
    return true

func _setup_trainer_battle() -> bool:
    if player_party.is_empty():
        var starter := PokemonSystem.create_instance("m001_sprouty", 5)
        if starter != null:
            player_party.append(starter)
    if player_party.is_empty():
        return false
    player_pokemon = player_party[0]
    wild_pokemon = _trainer_next_pokemon()
    if wild_pokemon == null:
        return false
    escape_attempts = 0
    state = STATE_START
    return true

func player_choose_move(index: int) -> void:
    if state != STATE_COMMAND:
        return
    var move_id := ""
    if index >= 0 and index < player_pokemon.moves.size():
        move_id = String(player_pokemon.moves[index])
    _resolve_turn({ "type": "move", "move_id": move_id })

func player_choose_run() -> void:
    if state != STATE_COMMAND:
        return
    if not trainer.is_empty():
        _emit_log("Can't run from a trainer battle!")
        return
    _resolve_turn({ "type": "run" })

func player_choose_ball() -> void:
    if state != STATE_COMMAND:
        return
    if not trainer.is_empty():
        _emit_log("You can't catch a trainer's monster!")
        return
    if InventorySystem.get_count("monster_ball") <= 0:
        _emit_log("No Monster Balls left!")
        return
    _resolve_turn({ "type": "item", "item_id": "monster_ball" })

func player_choose_potion() -> void:
    if state != STATE_COMMAND:
        return
    if InventorySystem.get_count("potion") <= 0:
        _emit_log("No Potions left!")
        return
    _resolve_turn({ "type": "item", "item_id": "potion" })

func player_choose_item(item_id: String) -> void:
    if state != STATE_COMMAND:
        return
    if InventorySystem.get_count(item_id) <= 0:
        _emit_log("Item not available.")
        return
    _resolve_turn({ "type": "item", "item_id": item_id })

func _resolve_turn(player_action: Dictionary) -> void:
    state = STATE_RESOLVE
    var wild_action := { "type": "move", "move_id": _get_wild_move_id() }

    if player_action["type"] == "run":
        if _attempt_escape():
            _emit_log("Got away safely!")
            battle_finished.emit("run")
            end_battle()
            return
        _emit_log("Can't escape!")
    elif player_action["type"] == "item":
        var item_id := String(player_action.get("item_id", ""))
        _use_item_in_battle(item_id)
    else:
        _execute_move(player_pokemon, wild_pokemon, player_action.get("move_id", ""))

    if wild_pokemon == null or wild_pokemon.current_hp <= 0:
        if trainer.is_empty():
            _emit_log("Wild %s fainted!" % wild_pokemon.name)
            battle_finished.emit("win")
            end_battle()
            return
        _emit_log("%s fainted!" % wild_pokemon.name)
        wild_pokemon = _trainer_next_pokemon()
        if wild_pokemon == null:
            _emit_log("Trainer defeated!")
            battle_finished.emit("win")
            end_battle()
            return
        _emit_log("Trainer sent out %s!" % wild_pokemon.name)
        state = STATE_COMMAND
        battle_updated.emit()
        return

    _execute_move(wild_pokemon, player_pokemon, wild_action.get("move_id", ""))
    if player_pokemon.current_hp <= 0:
        _emit_log("%s fainted!" % player_pokemon.name)
        battle_finished.emit("lose")
        end_battle()
        return

    state = STATE_COMMAND
    battle_updated.emit()

func _execute_move(attacker: PokemonInstance, defender: PokemonInstance, move_id: String) -> void:
    var move := PokemonSystem.get_move(move_id)
    if move.is_empty():
        _emit_log("%s used Struggle!" % attacker.name)
        move = { "power": 40, "accuracy": 100, "category": "physical", "name": "Struggle" }
    else:
        _emit_log("%s used %s!" % [attacker.name, move.get("name", move_id)])

    var accuracy := int(move.get("accuracy", 100))
    if _rng.randi_range(0, 99) >= accuracy:
        _emit_log("It missed!")
        return

    var power := int(move.get("power", 40))
    var category := String(move.get("category", "physical"))
    var atk := attacker.get_stat("atk")
    var def := defender.get_stat("def")
    if category == "special":
        atk = attacker.get_stat("spa")
        def = defender.get_stat("spd2")

    var damage := int(((2 * attacker.level / 5.0 + 2) * power * atk / max(1, def)) / 50.0) + 2
    damage = max(1, damage)
    defender.current_hp = max(0, defender.current_hp - damage)
    _emit_log("It dealt %d damage." % damage)

func _get_wild_move_id() -> String:
    if wild_pokemon.moves.is_empty():
        return ""
    return String(wild_pokemon.moves[0])

func _trainer_next_pokemon() -> PokemonInstance:
    if trainer_index >= trainer_team.size():
        return null
    var entry: Dictionary = trainer_team[trainer_index]
    trainer_index += 1
    var mon_id := String(entry.get("monster_id", ""))
    var lv := int(entry.get("level", 5))
    var inst := PokemonSystem.create_instance(mon_id, lv)
    if inst != null and entry.has("moves") and entry["moves"] is Array:
        inst.moves = entry["moves"]
    return inst

func _attempt_escape() -> bool:
    escape_attempts += 1
    var spd_p := player_pokemon.get_stat("spd")
    var spd_w := wild_pokemon.get_stat("spd")
    if spd_p >= spd_w:
        return true
    var odds := int(floor(spd_p * 128.0 / max(1, spd_w)) + 30 * escape_attempts) % 256
    return _rng.randi_range(0, 255) < odds

func _attempt_capture(ball_bonus: float) -> bool:
    var species := PokemonSystem.get_species(wild_pokemon.species_id)
    var catch_rate := int(species.get("catch_rate", 200))
    var max_hp := wild_pokemon.get_max_hp()
    var cur_hp := wild_pokemon.current_hp
    var status_bonus := 1.0
    var x := (((3 * max_hp - 2 * cur_hp) * catch_rate * ball_bonus) / (3 * max_hp)) * status_bonus
    x = clamp(x, 1, 255)
    var y := int(floor(65536.0 / pow(255.0 / x, 0.1875)))
    for _i in range(4):
        if _rng.randi_range(0, 65535) >= y:
            return false
    return true

func _use_item_in_battle(item_id: String) -> void:
    var item: Dictionary = Data.get_item(item_id)
    if item.is_empty():
        _emit_log("Nothing happened.")
        return
    if not InventorySystem.consume_item(item_id, 1):
        _emit_log("No usable item.")
        return

    var item_type := String(item.get("type", ""))
    var effects: Array = item.get("effects", [])
    if item_type == "ball":
        if not trainer.is_empty():
            _emit_log("You can't catch a trainer's monster!")
            return
        var rate := 1.0
        for eff in effects:
            if eff is Dictionary and eff.get("type") == "catch":
                rate = float(eff.get("rate", 1.0))
        if _attempt_capture(rate):
            _emit_log("Gotcha! %s was caught!" % wild_pokemon.name)
            battle_finished.emit("capture")
            end_battle()
            return
        _emit_log("Oh no! The monster broke free!")
        return

    for eff2 in effects:
        if not (eff2 is Dictionary):
            continue
        var et := String(eff2.get("type", ""))
        if et == "heal_hp":
            var heal := int(eff2.get("value", 20))
            player_pokemon.current_hp = min(player_pokemon.get_max_hp(), player_pokemon.current_hp + heal)
            _emit_log("%s recovered %d HP." % [player_pokemon.name, heal])
            return

    _emit_log("Nothing happened.")

func _emit_log(text: String) -> void:
    battle_log.emit(text)
