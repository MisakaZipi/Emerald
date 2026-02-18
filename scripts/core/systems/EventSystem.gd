extends Node

signal event_started(event_id: String)
signal event_finished(event_id: String)

var _flags: Dictionary = {}
var _events: Array = []
var _running: bool = false
var _last_badge_checked: String = ""

func _ready() -> void:
    _load_events()

func show_text(lines: Array) -> void:
    if DialogueBox.instance != null:
        DialogueBox.instance.show_lines(lines)

func set_flag(flag: String, value: bool) -> void:
    _flags[flag] = value

func get_flag(flag: String) -> bool:
    return bool(_flags.get(flag, false))

func trigger_enter_map(map_id: String, pos: Vector2i) -> bool:
    return _trigger_event({ "type": "enter_map", "map": map_id, "pos": [pos.x, pos.y] })

func trigger_talk(npc_id: String) -> bool:
    return _trigger_event({ "type": "talk", "target": npc_id })

func trigger_interact(object_id: String) -> bool:
    return _trigger_event({ "type": "interact", "object": object_id })

func _load_events() -> void:
    _events.clear()
    var dir := DirAccess.open("res://data/events")
    if dir == null:
        return
    dir.list_dir_begin()
    while true:
        var file := dir.get_next()
        if file == "":
            break
        if dir.current_is_dir():
            continue
        if not file.ends_with(".json"):
            continue
        var path: String = "res://data/events/%s" % file
        var data = Data.load_json(path)
        if data is Dictionary and data.has("id"):
            _events.append(data)
    dir.list_dir_end()

func _trigger_event(trigger: Dictionary) -> bool:
    if _running:
        return false
    for ev in _events:
        if _match_trigger(ev, trigger) and _check_conditions(ev):
            _run_event(ev)
            return true
    return false

func _match_trigger(ev: Dictionary, trigger: Dictionary) -> bool:
    if not ev.has("trigger"):
        return false
    var t: Dictionary = ev["trigger"]
    if String(t.get("type", "")) != String(trigger.get("type", "")):
        return false
    if t.has("map") and t["map"] != trigger.get("map", ""):
        return false
    if t.has("target") and t["target"] != trigger.get("target", ""):
        return false
    if t.has("object") and t["object"] != trigger.get("object", ""):
        return false
    if t.has("pos"):
        var pos: Array = t["pos"]
        var p: Array = trigger.get("pos", [])
        if pos.size() == 2 and p.size() == 2:
            if int(pos[0]) != int(p[0]) or int(pos[1]) != int(p[1]):
                return false
    return true

func _check_conditions(ev: Dictionary) -> bool:
    if not ev.has("conditions"):
        return true
    var cond: Dictionary = ev["conditions"]
    for key in cond.keys():
        if not key.begins_with("flag_"):
            continue
        var flag: String = key.replace("flag_", "")
        var want := bool(cond[key])
        if get_flag(flag) != want:
            return false
    return true

func _run_event(ev: Dictionary) -> void:
    _running = true
    var event_id := String(ev.get("id", ""))
    event_started.emit(event_id)
    var steps: Array = ev.get("steps", [])
    await _run_steps(steps)
    _running = false
    event_finished.emit(event_id)

func _run_steps(steps: Array) -> void:
    for step in steps:
        if not (step is Dictionary) or not step.has("action"):
            continue
        var action := String(step["action"])
        match action:
            "dialogue":
                var dialogue: Dictionary = Data.get_dialogue(String(step.get("dialogue_id", "")))
                if dialogue.has("lines"):
                    show_text(dialogue["lines"])
                    await _wait_dialogue()
            "set_flag":
                set_flag(String(step.get("flag", "")), bool(step.get("value", true)))
            "give_item":
                InventorySystem.add_item(String(step.get("item_id", "")), int(step.get("count", 1)))
            "give_monster":
                var mon_id := String(step.get("monster_id", ""))
                var lv := int(step.get("level", 5))
                var inst := PokemonSystem.create_instance(mon_id, lv)
                if inst != null:
                    BattleSystem.player_party.append(inst)
            "battle":
                var trainer_id := String(step.get("trainer_id", ""))
                if trainer_id != "":
                    BattleEngineBridge.start_trainer(trainer_id)
                    await BattleEngineBridge.battle_finished
                else:
                    var monster_id := String(step.get("monster_id", ""))
                    var lv2 := int(step.get("level", 3))
                    BattleEngineBridge.start_wild({ "monster_id": monster_id, "level": lv2 })
                    await BattleEngineBridge.battle_finished
            "warp":
                var to_map := String(step.get("to_map", ""))
                var to_pos: Array = step.get("to_pos", [])
                _warp(to_map, to_pos)
            "branch":
                var badge_id := String(step.get("badge", _last_badge_checked))
                var has_badge := badge_id != "" and get_flag(String("badge_%s" % badge_id))
                if has_badge:
                    await _run_steps(step.get("if_has_badge", []))
                else:
                    await _run_steps(step.get("else", []))
            "check_badge":
                _last_badge_checked = String(step.get("badge", ""))
            "move_npc":
                var npc_id := String(step.get("npc", ""))
                var path: Array = step.get("path", [])
                _move_npc(npc_id, path)
            "change_sprite":
                var object_id := String(step.get("object", ""))
                var to_sprite := String(step.get("to", ""))
                _change_sprite(object_id, to_sprite)
            "play_sfx":
                var sfx := String(step.get("sfx", ""))
                _play_sfx(sfx)

func _warp(map_id: String, to_pos: Array) -> void:
    var world := _get_world()
    if world != null and world.has_method("warp_to"):
        world.warp_to(map_id, to_pos)

func _wait_dialogue() -> void:
    while DialogueBox.instance != null and DialogueBox.instance.visible:
        await get_tree().process_frame

func _get_world() -> Node:
    var nodes := get_tree().get_nodes_in_group("world_system")
    if nodes.is_empty():
        return null
    return nodes[0]

func _move_npc(npc_id: String, path: Array) -> void:
    var world := _get_world()
    if world != null and world.has_method("move_npc"):
        world.move_npc(npc_id, path)

func _change_sprite(object_id: String, sprite_id: String) -> void:
    var world := _get_world()
    if world != null and world.has_method("change_object_sprite"):
        world.change_object_sprite(object_id, sprite_id)

func _play_sfx(sfx: String) -> void:
    if sfx == "":
        return
    var path: String = "res://assets/audio/sfx/%s.wav" % sfx
    if not ResourceLoader.exists(path):
        return
    var player := AudioStreamPlayer.new()
    player.stream = load(path)
    player.autoplay = false
    get_tree().current_scene.add_child(player)
    player.play()
    player.finished.connect(player.queue_free)
