extends Node

var _cache: Dictionary = {}
var _npcs: Dictionary = {}
var _dialogues: Dictionary = {}
var _items: Dictionary = {}
var _trainers: Dictionary = {}

func _ready() -> void:
	_load_npcs()
	_load_dialogues()
	_load_input_map()
	_load_items()
	_load_trainers()

func _load_npcs() -> void:
	var list = load_json("res://data/npcs/npcs.json")
	if list == null:
		return
	_npcs.clear()
	for npc in list:
		if npc is Dictionary and npc.has("id"):
			_npcs[npc["id"]] = npc

func _load_dialogues() -> void:
	_dialogues.clear()
	var dir := DirAccess.open("res://data/dialogue")
	if dir == null:
		push_error("Dialogue dir not found: res://data/dialogue")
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
		var path: String = "res://data/dialogue/%s" % file
		var data = load_json(path)
		if data is Dictionary and data.has("id"):
			_dialogues[String(data["id"])] = data
	dir.list_dir_end()

func _load_input_map() -> void:
	var data = load_json("res://data/input_map.json")
	if data == null:
		return
	if not (data is Dictionary):
		return
	_apply_input_map(data.get("input_map", {}))

func _apply_input_map(map_data: Dictionary) -> void:
	var key_map := {
		"Up": KEY_UP,
		"Down": KEY_DOWN,
		"Left": KEY_LEFT,
		"Right": KEY_RIGHT,
		"W": KEY_W,
		"A": KEY_A,
		"S": KEY_S,
		"D": KEY_D,
		"Enter": KEY_ENTER,
		"Space": KEY_SPACE,
		"Esc": KEY_ESCAPE,
		"Backspace": KEY_BACKSPACE
	}
	for name in map_data.keys():
		var entry = map_data[name]
		if not (entry is Dictionary):
			continue
		var action := String(entry.get("godot_action", ""))
		if action == "":
			continue
		if not InputMap.has_action(action):
			InputMap.add_action(action)
		for evt in InputMap.action_get_events(action):
			InputMap.action_erase_event(action, evt)
		var keys: Array = entry.get("keys", [])
		for key_name in keys:
			var code = key_map.get(String(key_name), null)
			if code == null:
				continue
			var ev := InputEventKey.new()
			ev.keycode = code
			InputMap.action_add_event(action, ev)

func _load_items() -> void:
	var list = load_json("res://data/items/items.json")
	if list == null:
		return
	_items.clear()
	for item in list:
		if item is Dictionary and item.has("id"):
			_items[String(item["id"])] = item

func _load_trainers() -> void:
	var list = load_json("res://data/trainers/trainers.json")
	if list == null:
		return
	_trainers.clear()
	for trainer in list:
		if trainer is Dictionary and trainer.has("id"):
			_trainers[String(trainer["id"])] = trainer

func get_item(id: String) -> Dictionary:
	return _items.get(id, {})

func get_trainer(id: String) -> Dictionary:
	return _trainers.get(id, {})

func to_res_path(path: String) -> String:
	if path.begins_with("res://"):
		return path
	return "res://" + path

func load_json(path: String) -> Variant:
	if _cache.has(path):
		return _cache[path]
	if not FileAccess.file_exists(path):
		push_error("JSON not found: %s" % path)
		return null
	var text := FileAccess.get_file_as_string(path)
	var data = JSON.parse_string(text)
	if data == null:
		push_error("JSON parse failed: %s" % path)
		return null
	_cache[path] = data
	return data

func get_tileset(id: String) -> Dictionary:
	return load_json("res://data/tilesets/%s.json" % id)

func get_map(id: String) -> Dictionary:
	return load_json("res://data/maps/%s.json" % id)

func get_dialogue(id: String) -> Dictionary:
	if _dialogues.has(id):
		return _dialogues[id]
	return {}

func get_npc(id: String) -> Dictionary:
	if _npcs.has(id):
		return _npcs[id]
	return {}

# 宝可梦数据缓存
var _species_cache: Dictionary = {}
# 技能数据缓存
var _moves_cache: Dictionary = {}

func _load_species() -> void:
	var list = load_json("res://data/monsters/monsters.json")
	if list == null:
		return
	_species_cache.clear()
	for species in list:
		if species is Dictionary and species.has("id"):
			_species_cache[String(species["id"])] = species

func _load_moves() -> void:
	var list = load_json("res://data/moves/moves.json")
	if list == null:
		return
	_moves_cache.clear()
	for move in list:
		if move is Dictionary and move.has("id"):
			_moves_cache[String(move["id"])] = move

func get_species(id: String) -> Dictionary:
	# 延迟加载物种数据
	if _species_cache.is_empty():
		_load_species()
	return _species_cache.get(id, {})

func get_all_species() -> Array:
	if _species_cache.is_empty():
		_load_species()
	var result: Array = []
	for key in _species_cache.keys():
		result.append(_species_cache[key])
	return result

func get_move(id: String) -> Dictionary:
	# 延迟加载技能数据
	if _moves_cache.is_empty():
		_load_moves()
	return _moves_cache.get(id, {})

func get_all_moves() -> Array:
	if _moves_cache.is_empty():
		_load_moves()
	var result: Array = []
	for key in _moves_cache.keys():
		result.append(_moves_cache[key])
	return result
