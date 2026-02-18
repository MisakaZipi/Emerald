class_name PokemonInstance
extends RefCounted

## 宝可梦实例
## 表示玩家队伍中的一只宝可梦

# 基础数据
var species_id: String = ""
var level: int = 1
var name: String = ""
var types: Array = []
var stats: Dictionary = {}
var moves: Array = []
var current_hp: int = 1

# 扩展数据 (用于存档)
var ivs: Dictionary = {}  # 个体值
var evs: Dictionary = {}   # 努力值
var friendship: int = 70    # 亲密度
var status: String = ""     # 异常状态
var exp: int = 0           # 经验值
var pokerus: bool = false  # 病毒

func _init(species: Dictionary = {}, lv: int = 1) -> void:
	if not species.is_empty():
		species_id = String(species.get("id", ""))
		name = String(species.get("name", ""))
		types = species.get("types", []).duplicate()
		level = lv
		stats = species.get("base_stats", {}).duplicate()
		moves = species.get("moves", []).duplicate()
		
		# 初始化个体值 (随机)
		_init_ivs()
		
		# 初始化努力值 (全0)
		_init_evs()
		
		# 计算当前HP
		current_hp = get_max_hp()

## 初始化个体值
func _init_ivs() -> void:
	ivs = {
		"hp": randi() % 32,
		"atk": randi() % 32,
		"def": randi() % 32,
		"spa": randi() % 32,
		"spd": randi() % 32,
		"spe": randi() % 32
	}

## 初始化努力值
func _init_evs() -> void:
	evs = {
		"hp": 0,
		"atk": 0,
		"def": 0,
		"spa": 0,
		"spd": 0,
		"spe": 0
	}

## 获取最大HP
func get_max_hp() -> int:
	var base := int(stats.get("hp", 10))
	# 第三代HP公式: (2 * 基础值 + 个体值 + 努力值/4) * 等级/100 + 等级 + 10
	var hp_iv := ivs.get("hp", 0)
	var hp_ev := evs.get("hp", 0)
	return max(1, int((2 * base + hp_iv + floor(hp_ev / 4.0)) * level / 100.0) + level + 10)

## 获取指定属性
func get_stat(stat_name: String) -> int:
	var base := int(stats.get(stat_name, 10))
	
	# 属性名称映射
	var stat_key := stat_name
	if stat_name == "spa":
		stat_key = "spa"
	elif stat_name == "spd":
		stat_key = "spd"
	elif stat_name == "spe":
		stat_key = "spe"
	
	var iv := ivs.get(stat_key, 0)
	var ev := evs.get(stat_key, 0)
	
	# 第三代属性公式: (2 * 基础值 + 个体值 + 努力值/4) * 等级/100 + 5
	var stat_value := max(1, int((2 * base + iv + floor(ev / 4.0)) * level / 100.0) + 5)
	
	return stat_value

## 获取经验值 (升级所需)
func get_exp_for_level(lvl: int) -> int:
	var growth_rate := "medium"  # 默认中等成长
	
	# 获取物种数据中的成长率
	var species_data := Data.get_species(species_id)
	if species_data != null and "growth" in species_data:
		growth_rate = species_data["growth"]
	
	# 第三代经验公式
	match growth_rate:
		"fast":
			return int(0.8 * pow(lvl, 3))
		"medium_fast":
			return int(pow(lvl, 3))
		"slow":
			return int(1.2 * pow(lvl, 3)) - 15 * pow(lvl, 2) + 100 * lvl - 140
		"medium_slow":
			return int(1.2 * pow(lvl, 3)) - 15 * pow(lvl, 2) + 100 * lvl - 140
		"fluctuating":
			return int(0.8 * pow(lvl, 3))
		_:
			return int(pow(lvl, 3))

## 获取当前经验值
func get_current_exp() -> int:
	return exp

## 升级检查
func check_level_up() -> bool:
	var exp_needed := get_exp_for_level(level + 1)
	if exp >= exp_needed:
		level += 1
		# TODO: 触发升级动画和学习新技能
		return true
	return false

## 治愈异常状态
func cure_status() -> void:
	status = ""

## 治愈所有HP
func heal() -> void:
	current_hp = get_max_hp()
	status = ""

## 是否处于异常状态
func has_status() -> bool:
	return status != ""

## 是否处于战斗不能状态
func is_fainted() -> bool:
	return current_hp <= 0

## 获取属性文本描述
func get_types_text() -> String:
	if types.is_empty():
		return "未知"
	return "/".join(types)

## 复制实例
func duplicate() -> PokemonInstance:
	var copy = PokemonInstance.new()
	copy.species_id = species_id
	copy.level = level
	copy.name = name
	copy.types = types.duplicate()
	copy.stats = stats.duplicate()
	copy.moves = moves.duplicate()
	copy.current_hp = current_hp
	copy.ivs = ivs.duplicate()
	copy.evs = evs.duplicate()
	copy.friendship = friendship
	copy.status = status
	copy.exp = exp
	copy.pokerus = pokerus
	return copy

## 序列化 (用于存档)
func to_dict() -> Dictionary:
	return {
		"species_id": species_id,
		"name": name,
		"level": level,
		"types": types,
		"current_hp": current_hp,
		"max_hp": get_max_hp(),
		"moves": moves,
		"ivs": ivs,
		"evs": evs,
		"friendship": friendship,
		"status": status,
		"exp": exp,
		"pokerus": pokerus
	}

## 反序列化 (用于加载存档)
static func from_dict(data: Dictionary) -> PokemonInstance:
	var pokemon = PokemonInstance.new()
	
	pokemon.species_id = data.get("species_id", "m001_sprouty")
	pokemon.level = data.get("level", 5)
	pokemon.name = data.get("name", "未知宝可梦")
	pokemon.types = data.get("types", []).duplicate()
	pokemon.current_hp = data.get("current_hp", 1)
	pokemon.moves = data.get("moves", []).duplicate()
	pokemon.ivs = data.get("ivs", {}).duplicate()
	pokemon.evs = data.get("evs", {}).duplicate()
	pokemon.friendship = data.get("friendship", 70)
	pokemon.status = data.get("status", "")
	pokemon.exp = data.get("exp", 0)
	pokemon.pokerus = data.get("pokerus", false)
	
	# 从物种数据获取基础属性
	var species_data = Data.get_species(pokemon.species_id)
	if species_data != null:
		pokemon.stats = species_data.get("base_stats", {}).duplicate()
		pokemon.name = species_data.get("name", pokemon.name)
		if pokemon.types.is_empty():
			pokemon.types = species_data.get("types", []).duplicate()
	
	return pokemon
