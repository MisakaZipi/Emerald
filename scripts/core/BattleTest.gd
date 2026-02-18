extends Node

## 战斗系统测试脚本
## 用于验证伤害计算和存档系统

func _ready() -> void:
	print("========== 战斗系统测试 ==========")
	_test_damage_calculator()
	_test_type_effectiveness()
	_test_save_system()

func _test_damage_calculator() -> void:
	print("\n--- 伤害计算测试 ---")
	
	# 创建测试用的宝可梦
	var attacker := PokemonInstance.new()
	attacker.species_id = "m004_embercub"
	attacker.name = "小火熊"
	attacker.level = 5
	attacker.types = ["fire"]
	attacker.stats = {"hp": 39, "atk": 52, "def": 43, "spa": 60, "spd": 50, "spe": 65}
	attacker.moves = ["scratch", "ember", "tail_whip"]
	
	var defender := PokemonInstance.new()
	defender.species_id = "m001_sprouty"
	defender.name = "苗苗"
	defender.level = 5
	defender.types = ["grass"]
	defender.stats = {"hp": 45, "atk": 49, "def": 49, "spa": 65, "spd": 65, "spe": 45}
	defender.moves = ["tackle", "growl", "leaf_burst"]
	
	# 测试技能
	var ember_move := {
		"id": "ember",
		"name": "火花",
		"type": "fire",
		"category": "special",
		"power": 40,
		"accuracy": 100,
		"pp": 25
	}
	
	# 计算伤害
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	
	var result := BattleCalculator.calculate_damage(
		attacker, defender, ember_move, 
		BattleCalculator.Weather.NONE, rng
	)
	
	print("攻击方: %s (Lv.%d, %s)" % [attacker.name, attacker.level, "/".join(attacker.types)])
	print("防御方: %s (Lv.%d, %s)" % [defender.name, defender.level, "/".join(defender.types)])
	print("使用技能: %s (%s,威力%d)" % [ember_move["name"], ember_move["type"], ember_move["power"]])
	print("造成伤害: %d" % result.damage)
	print("属性相克: %.1fx" % result.effectiveness)
	print("STAB: %s" % ("是" if result.is_stab else "否"))
	print("关键一击: %s" % ("是" if result.is_critical else "否"))
	print("修正因子: " + ", ".join(result.modifiers))
	
	# 验证伤害范围
	assert(result.damage > 0, "伤害应该大于0")
	print("✓ 伤害计算测试通过")

func _test_type_effectiveness() -> void:
	print("\n--- 属性相克测试 ---")
	
	var test_cases := [
		{"attack": "fire", "defend": ["grass"], "expected": 2.0, "desc": "火克草"},
		{"attack": "water", "defend": ["fire"], "expected": 2.0, "desc": "水克火"},
		{"attack": "grass", "defend": ["water"], "expected": 2.0, "desc": "草克水"},
		{"attack": "electric", "defend": ["water"], "expected": 2.0, "desc": "电克水"},
		{"attack": "ground", "defend": ["electric"], "expected": 0.0, "desc": "地面克电(免疫)"},
		{"attack": "ghost", "defend": ["normal"], "expected": 0.0, "desc": "幽灵克普通(免疫)"},
		{"attack": "normal", "defend": ["rock"], "expected": 0.5, "desc": "普通克岩石(效果不佳)"},
		{"attack": "fire", "defend": ["water"], "expected": 0.5, "desc": "火被水克(效果不佳)"}
	]
	
	for test in test_cases:
		var effectiveness := BattleCalculator.get_type_effectiveness(
			test["attack"], test["defend"]
		)
		var text := BattleCalculator.get_effectiveness_text(
			test["attack"], test["defend"]
		)
		
		var passed := abs(effectiveness - test["expected"]) < 0.01
		var status := "✓" if passed else "✗"
		
		print("%s %s: %s -> %.1f (预期: %.1f)" % [
			status, test["desc"], test["attack"], effectiveness, test["expected"]
		])
		
		assert(passed, "属性相克计算错误: " + test["desc"])
	
	print("✓ 属性相克测试通过")

func _test_save_system() -> void:
	print("\n--- 存档系统测试 ---")
	
	# 检查SaveSystem是否可用
	if not SaveSystem.has_save():
		print("未找到存档文件 (正常)")
		print("✓ 存档系统初始化检查通过")
		return
	
	var info := SaveSystem.get_save_info()
	print("找到存档!")
	print("  玩家: %s" % info.get("player_name", "未知"))
	print("  位置: %s" % info.get("location", "未知"))
	print("  队伍: %d 只宝可梦" % info.get("party_count", 0))
	print("✓ 存档信息读取通过")
