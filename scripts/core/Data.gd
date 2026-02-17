extends Node

var _cache: Dictionary = {}
var _npcs: Dictionary = {}
var _dialogues: Dictionary = {}

func _ready() -> void:
	_load_npcs()
	_load_dialogues()
	_load_input_map()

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
		var path := "res://data/dialogue/%s" % file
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
