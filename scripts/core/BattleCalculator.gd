class_name BattleCalculator
extends RefCounted

## 战斗伤害计算器
## 实现第三代宝可梦伤害公式

# 属性相克表
const TYPE_CHART := {
	"normal": {
		"normal": 1.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 1.0, "fighting": 1.0, "poison": 1.0,
		"ground": 1.0, "flying": 1.0, "psychic": 1.0, "bug": 1.0,
		"rock": 0.5, "ghost": 0.0, "dragon": 1.0, "dark": 1.0,
		"steel": 0.5, "fairy": 1.0
	},
	"fire": {
		"normal": 1.0, "fire": 0.5, "water": 0.5, "electric": 1.0,
		"grass": 2.0, "ice": 2.0, "fighting": 1.0, "poison": 1.0,
		"ground": 1.0, "flying": 1.0, "psychic": 1.0, "bug": 2.0,
		"rock": 0.5, "ghost": 1.0, "dragon": 0.5, "dark": 1.0,
		"steel": 2.0, "fairy": 0.5
	},
	"water": {
		"normal": 1.0, "fire": 2.0, "water": 0.5, "electric": 1.0,
		"grass": 0.5, "ice": 1.0, "fighting": 1.0, "poison": 1.0,
		"ground": 2.0, "flying": 1.0, "psychic": 1.0, "bug": 1.0,
		"rock": 2.0, "ghost": 1.0, "dragon": 0.5, "dark": 1.0,
		"steel": 1.0, "fairy": 1.0
	},
	"electric": {
		"normal": 1.0, "fire": 1.0, "water": 2.0, "electric": 0.5,
		"grass": 0.5, "ice": 1.0, "fighting": 1.0, "poison": 1.0,
		"ground": 0.0, "flying": 2.0, "psychic": 1.0, "bug": 1.0,
		"rock": 1.0, "ghost": 1.0, "dragon": 0.5, "dark": 1.0,
		"steel": 1.0, "fairy": 1.0
	},
	"grass": {
		"normal": 1.0, "fire": 0.5, "water": 2.0, "electric": 1.0,
		"grass": 0.5, "ice": 1.0, "fighting": 1.0, "poison": 0.5,
		"ground": 2.0, "flying": 0.5, "psychic": 1.0, "bug": 0.5,
		"rock": 2.0, "ghost": 1.0, "dragon": 0.5, "dark": 1.0,
		"steel": 0.5, "fairy": 1.0
	},
	"ice": {
		"normal": 1.0, "fire": 0.5, "water": 0.5, "electric": 1.0,
		"grass": 2.0, "ice": 0.5, "fighting": 1.0, "poison": 1.0,
		"ground": 2.0, "flying": 2.0, "psychic": 1.0, "bug": 1.0,
		"rock": 1.0, "ghost": 1.0, "dragon": 2.0, "dark": 1.0,
		"steel": 0.5, "fairy": 1.0
	},
	"fighting": {
		"normal": 2.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 2.0, "fighting": 1.0, "poison": 0.5,
		"ground": 1.0, "flying": 0.5, "psychic": 0.5, "bug": 0.5,
		"rock": 2.0, "ghost": 0.0, "dragon": 1.0, "dark": 2.0,
		"steel": 2.0, "fairy": 0.5
	},
	"poison": {
		"normal": 1.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 2.0, "ice": 1.0, "fighting": 1.0, "poison": 0.5,
		"ground": 0.5, "flying": 1.0, "psychic": 1.0, "bug": 1.0,
		"rock": 0.5, "ghost": 0.5, "dragon": 1.0, "dark": 1.0,
		"steel": 0.0, "fairy": 2.0
	},
	"ground": {
		"normal": 1.0, "fire": 2.0, "water": 1.0, "electric": 2.0,
		"grass": 0.5, "ice": 1.0, "fighting": 1.0, "poison": 2.0,
		"ground": 1.0, "flying": 0.0, "psychic": 1.0, "bug": 0.5,
		"rock": 2.0, "ghost": 1.0, "dragon": 1.0, "dark": 1.0,
		"steel": 2.0, "fairy": 1.0
	},
	"flying": {
		"normal": 1.0, "fire": 1.0, "water": 1.0, "electric": 0.5,
		"grass": 2.0, "ice": 1.0, "fighting": 2.0, "poison": 1.0,
		"ground": 1.0, "flying": 1.0, "psychic": 1.0, "bug": 2.0,
		"rock": 0.5, "ghost": 1.0, "dragon": 1.0, "dark": 1.0,
		"steel": 0.5, "fairy": 1.0
	},
	"psychic": {
		"normal": 1.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 1.0, "fighting": 2.0, "poison": 2.0,
		"ground": 1.0, "flying": 1.0, "psychic": 0.5, "bug": 1.0,
		"rock": 1.0, "ghost": 1.0, "dragon": 1.0, "dark": 0.0,
		"steel": 0.5, "fairy": 1.0
	},
	"bug": {
		"normal": 1.0, "fire": 0.5, "water": 1.0, "electric": 1.0,
		"grass": 2.0, "ice": 1.0, "fighting": 0.5, "poison": 0.5,
		"ground": 1.0, "flying": 0.5, "psychic": 2.0, "bug": 1.0,
		"rock": 1.0, "ghost": 0.5, "dragon": 1.0, "dark": 2.0,
		"steel": 0.5, "fairy": 0.5
	},
	"rock": {
		"normal": 1.0, "fire": 2.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 2.0, "fighting": 0.5, "poison": 1.0,
		"ground": 0.5, "flying": 2.0, "psychic": 1.0, "bug": 2.0,
		"rock": 1.0, "ghost": 1.0, "dragon": 1.0, "dark": 1.0,
		"steel": 0.5, "fairy": 1.0
	},
	"ghost": {
		"normal": 0.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 1.0, "fighting": 1.0, "poison": 1.0,
		"ground": 1.0, "flying": 1.0, "psychic": 2.0, "bug": 1.0,
		"rock": 1.0, "ghost": 2.0, "dragon": 1.0, "dark": 0.5,
		"steel": 1.0, "fairy": 1.0
	},
	"dragon": {
		"normal": 1.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 1.0, "fighting": 1.0, "poison": 1.0,
		"ground": 1.0, "flying": 1.0, "psychic": 1.0, "bug": 1.0,
		"rock": 1.0, "ghost": 1.0, "dragon": 2.0, "dark": 1.0,
		"steel": 0.5, "fairy": 0.0
	},
	"dark": {
		"normal": 1.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 1.0, "fighting": 0.5, "poison": 1.0,
		"ground": 1.0, "flying": 1.0, "psychic": 2.0, "bug": 1.0,
		"rock": 1.0, "ghost": 2.0, "dragon": 1.0, "dark": 0.5,
		"steel": 1.0, "fairy": 0.5
	},
	"steel": {
		"normal": 1.0, "fire": 0.5, "water": 0.5, "electric": 0.5,
		"grass": 1.0, "ice": 2.0, "fighting": 1.0, "poison": 1.0,
		"ground": 1.0, "flying": 1.0, "psychic": 1.0, "bug": 1.0,
		"rock": 2.0, "ghost": 1.0, "dragon": 1.0, "dark": 1.0,
		"steel": 0.5, "fairy": 2.0
	},
	"fairy": {
		"normal": 1.0, "fire": 1.0, "water": 1.0, "electric": 1.0,
		"grass": 1.0, "ice": 1.0, "fighting": 2.0, "poison": 0.5,
		"ground": 1.0, "flying": 1.0, "psychic": 1.0, "bug": 1.0,
		"rock": 1.0, "ghost": 1.0, "dragon": 2.0, "dark": 2.0,
		"steel": 0.5, "fairy": 1.0
	}
}

# 天气效果常量
enum Weather {
	NONE,
	RAIN,
	SUNNY,
	HAIL,
	SANDSTORM
}

# 伤害计算结果
class DamageResult:
	var damage: int
	var effectiveness: float  # 属性相克倍率
	var is_critical: bool
	var is_stab: bool
	var modifiers: Array[String]  # 应用的修改器描述

	func _init(d: int, eff: float, crit: bool, stab: bool, mods: Array[String]) -> void:
		damage = d
		effectiveness = eff
		is_critical = crit
		is_stab = stab
		modifiers = mods

## 计算伤害
## attacker: 攻击方宝可梦实例
## defender: 防御方宝可梦实例
## move: 技能数据字典
## weather: 天气状态
## rng: 随机数生成器
func calculate_damage(
	attacker: PokemonInstance,
	defender: PokemonInstance,
	move: Dictionary,
	weather: Weather = Weather.NONE,
	rng: RandomNumberGenerator = null
) -> DamageResult:
	if rng == null:
		rng = RandomNumberGenerator.new()
		rng.randomize()
	
	var modifiers: Array[String] = []
	var effectiveness: float = 1.0
	var is_critical: bool = false
	var is_stab: bool = false
	
	# 获取技能威力和属性
	var power: int = int(move.get("power", 0))
	var move_type: String = String(move.get("type", "normal"))
	var category: String = String(move.get("category", "physical"))
	
	# 如果不是伤害技能，返回0
	if power == 0:
		return DamageResult.new(0, 1.0, false, false, ["非伤害技能"])
	
	# 获取攻击和防御属性
	var atk_stat: int
	var def_stat: int
	
	if category == "physical":
		atk_stat = attacker.get_stat("atk")
		def_stat = defender.get_stat("def")
	else:  # special
		atk_stat = attacker.get_stat("spa")
		def_stat = defender.get_stat("spd")
	
	# 计算等级修正
	var level: int = attacker.level
	
	# 应用能力等级修正（如果有）
	# TODO: 实现能力等级修正
	
	# 计算基础伤害
	# 伤害 = ((((2 * 等级 / 5 + 2) * 威力 * 攻击 / 防御) / 50) + 2) * 修正
	var base_damage := floor(((2.0 * level / 5.0 + 2.0) * float(power) * float(atk_stat) / float(def_stat)) / 50.0 + 2.0)
	
	# 修正1: 目标数量
	base_damage = floor(base_damage * 1.0)  # 单目标为1.0
	
	# 修正2: 天气
	match weather:
		Weather.SUNNY:
			if move_type == "fire":
				base_damage = floor(base_damage * 1.5)
				modifiers.append("晴天后火系技能1.5倍")
			elif move_type == "water":
				base_damage = floor(base_damage * 0.5)
				modifiers.append("晴天水系技能0.5倍")
		Weather.RAIN:
			if move_type == "water":
				base_damage = floor(base_damage * 1.5)
				modifiers.append("下雨后水系技能1.5倍")
			elif move_type == "fire":
				base_damage = floor(base_damage * 0.5)
				modifiers.append("下雨火系技能0.5倍")
	
	# 修正3: 关键一击 (1/16概率，第六代之后为1/24)
	# 这里使用第六代之后的概率
	if rng.randi() % 24 == 0:
		base_damage = floor(base_damage * 1.5)
		is_critical = true
		modifiers.append("关键一击1.5倍")
	
	# 修正4: 随机波动 (0.85 - 1.0)
	var random_factor: float = rng.randf_range(0.85, 1.0)
	base_damage = floor(base_damage * random_factor)
	
	# 修正5: STAB (Same Type Attack Bonus)
	if move_type in attacker.types:
		base_damage = floor(base_damage * 1.5)
		is_stab = true
		modifiers.append("STAB 1.5倍")
	
	# 修正6: 属性相克
	effectiveness = get_type_effectiveness(move_type, defender.types)
	base_damage = floor(base_damage * effectiveness)
	
	if effectiveness > 1.0:
		modifiers.append("效果拔群 %.1f倍" % effectiveness)
	elif effectiveness < 1.0 and effectiveness > 0.0:
		modifiers.append("效果不佳 %.1f倍" % effectiveness)
	elif effectiveness == 0.0:
		modifiers.append("没有效果")
	
	# 修正7: 灼伤状态 (物理技能威力减半)
	# TODO: 实现灼伤状态检查
	
	# 最终伤害
	var final_damage: int = max(1, base_damage)  # 最低为1
	
	return DamageResult.new(final_damage, effectiveness, is_critical, is_stab, modifiers)

## 获取属性相克倍率
## attack_type: 攻击技能属性
## defender_types: 防御方属性数组
func get_type_effectiveness(attack_type: String, defender_types: Array) -> float:
	if not TYPE_CHART.has(attack_type):
		return 1.0
	
	var type_defense := TYPE_CHART[attack_type]
	var effectiveness: float = 1.0
	
	for def_type in defender_types:
		if type_defense.has(def_type):
			effectiveness *= type_defense[def_type]
	
	return effectiveness

## 获取属性相克描述
## attack_type: 攻击技能属性
## defender_types: 防御方属性数组
func get_effectiveness_text(attack_type: String, defender_types: Array) -> String:
	var effectiveness: float = get_type_effectiveness(attack_type, defender_types)
	
	if effectiveness == 0.0:
		return "没有效果..."
	elif effectiveness < 1.0:
		return "效果不佳..."
	elif effectiveness > 1.0:
		return "效果拔群！"
	else:
		return ""

## 检查技能是否命中
## accuracy: 技能命中率
## attacker: 攻击方
## defender: 防御方
func check_hit(accuracy: int, attacker: PokemonInstance, defender: PokemonInstance) -> bool:
	# TODO: 实现闪避率计算
	# 基础命中率 = 技能命中率 * (1 - 闪避率/100)
	var hit_chance: float = float(accuracy) / 100.0
	return randf() < hit_chance
