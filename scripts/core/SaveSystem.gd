class_name SaveSystem
extends Node

## 存档管理系统
## 处理游戏数据的序列化和反序列化

# 存档文件路径
const SAVE_FILE_PATH := "user://savegame.json"
const SAVE_BACKUP_PATH := "user://savegame_backup.json"

# 单例实例
static var instance: SaveSystem = null

# 当前存档数据
var current_save: Dictionary = {}

# 游戏标志位 (剧情进度等)
var flags: Dictionary = {}

func _ready() -> void:
	instance = self

## 保存游戏
## 返回是否成功
func save_game() -> bool:
	var save_data := _collect_save_data()
	
	# 验证数据
	if not _validate_save_data(save_data):
		push_error("Save data validation failed!")
		return false
	
	# 写入存档文件
	var result := _write_save_file(SAVE_FILE_PATH, save_data)
	if not result:
		# 尝试写入备份
		push_warning("Primary save failed, trying backup...")
		result = _write_save_file(SAVE_BACKUP_PATH, save_data)
	
	if result:
		current_save = save_data
		print("[SaveSystem] Game saved successfully!")
		return true
	else:
		push_error("[SaveSystem] Failed to save game!")
		return false

## 加载游戏
## 返回是否成功
func load_game() -> bool:
	# 优先尝试主存档
	var save_data := _read_save_file(SAVE_FILE_PATH)
	
	# 如果主存档失败，尝试备份
	if save_data.is_empty():
		save_data = _read_save_file(SAVE_BACKUP_PATH)
	
	if save_data.is_empty():
		print("[SaveSystem] No save file found!")
		return false
	
	# 验证存档数据
	if not _validate_save_data(save_data):
		push_error("Save data is corrupted!")
		return false
	
	# 应用存档数据
	var result := _apply_save_data(save_data)
	
	if result:
		current_save = save_data
		print("[SaveSystem] Game loaded successfully!")
		return true
	else:
		push_error("[SaveSystem] Failed to load game!")
		return false

## 检查存档是否存在
func has_save() -> bool:
	return FileAccess.file_exists(SAVE_FILE_PATH) or FileAccess.file_exists(SAVE_BACKUP_PATH)

## 获取存档信息 (用于显示存档列表)
func get_save_info() -> Dictionary:
	var save_data := _read_save_file(SAVE_FILE_PATH)
	if save_data.is_empty():
		save_data = _read_save_file(SAVE_BACKUP_PATH)
	
	if save_data.is_empty():
		return {}
	
	var info: Dictionary = {
		"timestamp": Time.get_unix_time_from_system(),
		"play_time": save_data.get("play_time", 0),
		"player_name": save_data.get("player_name", "Player"),
		"party_count": 0,
		"badges": [],
		"location": save_data.get("location", {}).get("map_name", "Unknown")
	}
	
	# 统计队伍数量
	if save_data.has("party"):
		info["party_count"] = save_data["party"].size()
	
	# 获取徽章
	if save_data.has("badges"):
		info["badges"] = save_data["badges"]
	
	# 如果有存档时间
	if save_data.has("timestamp"):
		info["timestamp"] = save_data["timestamp"]
	
	return info

## 设置游戏标志位
func set_flag(flag_name: String, value: Variant) -> void:
	flags[flag_name] = value

## 获取游戏标志位
func get_flag(flag_name: String, default: Variant = null) -> Variant:
	return flags.get(flag_name, default)

## 清除所有标志位
func clear_flags() -> void:
	flags.clear()

## 收集需要保存的数据
func _collect_save_data() -> Dictionary:
	var save_data: Dictionary = {
		"version": "1.0.0",  # 存档版本
		"timestamp": Time.get_unix_time_from_system(),
		"play_time": 0,  # TODO: 计算游玩时间
		"player_name": "Player",
		"location": _get_player_location(),
		"party": _get_party_data(),
		"inventory": _get_inventory_data(),
		"flags": flags.duplicate(true),
		"badges": _get_badges(),
		"money": _get_money(),
		"pc_boxes": []  # TODO: PC盒子数据
	}
	
	return save_data

## 获取玩家位置信息
func _get_player_location() -> Dictionary:
	var location: Dictionary = {
		"map_name": "town_01",
		"scene_path": "res://scenes/world/World.tscn",
		"position": Vector2(128, 128),
		"facing": Vector2(0, 1)
	}
	
	# 从World获取当前地图
	var world = _get_world_node()
	if world != null and is_instance_valid(world):
		location["map_name"] = world.current_map_name
		location["scene_path"] = world.scene_file_path
		
		# 获取玩家位置
		var player = _get_player_node()
		if player != null and is_instance_valid(player):
			location["position"] = player.global_position
			if "facing" in player:
				location["facing"] = player.facing
	
	return location

## 获取队伍数据
func _get_party_data() -> Array:
	var party_data: Array = []
	
	# 从战斗系统获取队伍
	var battle_system = _get_battle_system()
	if battle_system != null and not battle_system.player_party.is_empty():
		for pokemon in battle_system.player_party:
			party_data.append(_serialize_pokemon(pokemon))
	
	return party_data

## 序列化宝可梦数据
func _serialize_pokemon(pokemon: PokemonInstance) -> Dictionary:
	var data: Dictionary = {
		"species_id": pokemon.species_id,
		"name": pokemon.name,
		"level": pokemon.level,
		"types": pokemon.types.duplicate(),
		"current_hp": pokemon.current_hp,
		"moves": pokemon.moves.duplicate()
	}
	
	# 添加额外数据 (如果有)
	if "ivs" in pokemon:
		data["ivs"] = pokemon.ivs.duplicate()
	if "evs" in pokemon:
		data["evs"] = pokemon.evs.duplicate()
	if "friendship" in pokemon:
		data["friendship"] = pokemon.friendship
	if "status" in pokemon:
		data["status"] = pokemon.status
	
	return data

## 获取背包数据
func _get_inventory_data() -> Dictionary:
	var inventory: Dictionary = {}
	
	var inv_system = _get_inventory_system()
	if inv_system != null:
		inventory = inv_system.items.duplicate(true)
	
	return inventory

## 获取徽章数据
func _get_badges() -> Array:
	# TODO: 实现徽章系统后，从游戏状态获取
	var badges: Array = []
	
	# 检查道馆挑战标志
	for i in range(8):
		var gym_flag := "gym_%d_defeated" % i
		if flags.get(gym_flag, false):
			badges.append("gym_%d" % i)
	
	return badges

## 获取金钱
func _get_money() -> int:
	# TODO: 实现金钱系统
	return flags.get("money", 0)

## 应用存档数据
func _apply_save_data(save_data: Dictionary) -> bool:
	# 应用标志位
	if save_data.has("flags"):
		flags = save_data["flags"].duplicate(true)
	else:
		flags.clear()
	
	# 应用背包
	var inv_system = _get_inventory_system()
	if inv_system != null and save_data.has("inventory"):
		inv_system.items = save_data["inventory"].duplicate(true)
		inv_system.inventory_changed.emit()
	
	# 应用队伍
	if save_data.has("party"):
		var battle_system = _get_battle_system()
		if battle_system != null:
			battle_system.player_party = _deserialize_party(save_data["party"])
	
	# 加载地图和玩家位置
	if save_data.has("location"):
		yield(get_tree(), "idle_frame")  # 等待一帧
		_apply_player_location(save_data["location"])
	
	return true

## 反序列化队伍
func _deserialize_party(party_data: Array) -> Array:
	var party: Array = []
	var pokemon_system = _get_pokemon_system()
	
	for pkmn_data in party_data:
		if pokemon_system != null:
			var pokemon = pokemon_system.create_instance(
				pkmn_data.get("species_id", "m001_sprouty"),
				pkmn_data.get("level", 5)
			)
			if pokemon != null:
				# 恢复数据
				if pkmn_data.has("current_hp"):
					pokemon.current_hp = pkmn_data["current_hp"]
				if pkmn_data.has("moves"):
					pokemon.moves = pkmn_data["moves"].duplicate()
				# TODO: 恢复其他数据
				party.append(pokemon)
	
	# 如果队伍为空，创建初始宝可梦
	if party.is_empty():
		var pokemon_system = _get_pokemon_system()
		if pokemon_system != null:
			var starter = pokemon_system.create_instance("m001_sprouty", 5)
			if starter != null:
				party.append(starter)
	
	return party

## 应用玩家位置
func _apply_player_location(location: Dictionary) -> bool:
	var world = _get_world_node()
	if world == null:
		return false
	
	# 加载指定地图
	var map_name: String = location.get("map_name", "town_01")
	world.load_map(map_name)
	
	# 设置玩家位置
	var player = _get_player_node()
	if player != null and is_instance_valid(player):
		var pos = location.get("position", Vector2(128, 128))
		player.global_position = pos
		
		if "facing" in player and location.has("facing"):
			player.facing = location["facing"]
	
	return true

## 写入存档文件
func _write_save_file(path: String, data: Dictionary) -> bool:
	var json_string := JSON.stringify(data, "\t")
	
	var file := FileAccess.open(path, FileAccess.WRITE)
	if file == null:
		push_error("Failed to open save file: " + path)
		return false
	
	file.store_string(json_string)
	file.close()
	
	return true

## 读取存档文件
func _read_save_file(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		return {}
	
	var file := FileAccess.open(path, FileAccess.READ)
	if file == null:
		push_error("Failed to open save file: " + path)
		return {}
	
	var json_string := file.get_as_text()
	file.close()
	
	var json := JSON.new()
	var parse_result := json.parse(json_string)
	
	if parse_result != OK:
		push_error("Failed to parse save JSON!")
		return {}
	
	var data = json.get_data()
	if typeof(data) != TYPE_DICTIONARY:
		push_error("Save data is not a dictionary!")
		return {}
	
	return data

## 验证存档数据
func _validate_save_data(data: Dictionary) -> bool:
	# 检查必要字段
	var required_fields := ["version", "location", "party"]
	
	for field in required_fields:
		if not data.has(field):
			push_warning("Save data missing field: " + field)
			# 允许旧存档缺少某些字段
	
	return true

## 获取相关节点
func _get_world_node() -> Node:
	var root = get_tree().root
	if root == null:
		return null
	
	# 查找World节点
	var world = root.find_child("World", true, false)
	if world == null:
		# 尝试从Main场景获取
		var main = root.find_child("Main", true, false)
		if main != null and "world" in main:
			world = main.get("world")
	
	return world

func _get_player_node() -> Node:
	var world = _get_world_node()
	if world == null:
		return null
	
	return world.find_child("Player", true, false)

func _get_battle_system() -> Node:
	var root = get_tree().root
	if root == null:
		return null
	
	return root.find_child("BattleSystem", true, false)

func _get_inventory_system() -> Node:
	var root = get_tree().root
	if root == null:
		return null
	
	return root.find_child("InventorySystem", true, false)

func _get_pokemon_system() -> Node:
	var root = get_tree().root
	if root == null:
		return null
	
	return root.find_child("PokemonSystem", true, false)
