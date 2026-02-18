# 开发Agent任务书 V2.0

**基于当前交付情况，需要完成以下关键功能**

---

## 🔴 任务一: 属性相克系统 (紧急 - 4小时)

### 问题描述
当前 damage_calculator.gd 只有基础伤害计算，缺少属性相克倍率。

### 交付文件
- `scripts/core/type_chart.gd` - 属性相克数据
- 更新 `scripts/gameplay/battle/damage_calculator.gd`

### 详细要求

#### 1. 创建 type_chart.gd
```gdscript
class_name TypeChart
extends RefCounted

# 18种属性
enum Type {
    NORMAL, FIRE, WATER, GRASS, ELECTRIC, ICE,
    FIGHTING, POISON, GROUND, FLYING, PSYCHIC, BUG,
    ROCK, GHOST, DRAGON, DARK, STEEL, FAIRY
}

# 相克矩阵 (攻击方 -> 防御方 = 倍率)
const CHART: Dictionary = {
    Type.NORMAL: {
        Type.ROCK: 0.5, Type.GHOST: 0.0, Type.STEEL: 0.5
    },
    Type.FIRE: {
        Type.FIRE: 0.5, Type.WATER: 0.5, Type.GRASS: 2.0, 
        Type.ICE: 2.0, Type.BUG: 2.0, Type.ROCK: 0.5, 
        Type.DRAGON: 0.5, Type.STEEL: 2.0
    },
    Type.WATER: {
        Type.FIRE: 2.0, Type.WATER: 0.5, Type.GRASS: 0.5, 
        Type.GROUND: 2.0, Type.ROCK: 2.0, Type.DRAGON: 0.5
    },
    Type.GRASS: {
        Type.FIRE: 0.5, Type.WATER: 2.0, Type.GRASS: 0.5, 
        Type.POISON: 0.5, Type.GROUND: 2.0, Type.FLYING: 0.5, 
        Type.BUG: 0.5, Type.ROCK: 2.0, Type.DRAGON: 0.5, Type.STEEL: 0.5
    },
    Type.ELECTRIC: {
        Type.WATER: 2.0, Type.GRASS: 0.5, Type.ELECTRIC: 0.5, 
        Type.GROUND: 0.0, Type.FLYING: 2.0, Type.DRAGON: 0.5
    },
    Type.ICE: {
        Type.FIRE: 0.5, Type.WATER: 0.5, Type.GRASS: 2.0, 
        Type.ICE: 0.5, Type.GROUND: 2.0, Type.FLYING: 2.0, 
        Type.DRAGON: 2.0, Type.STEEL: 0.5
    },
    Type.FIGHTING: {
        Type.NORMAL: 2.0, Type.ICE: 2.0, Type.POISON: 0.5, 
        Type.FLYING: 0.5, Type.PSYCHIC: 0.5, Type.BUG: 0.5, 
        Type.ROCK: 2.0, Type.GHOST: 0.0, Type.DARK: 2.0, 
        Type.STEEL: 2.0, Type.FAIRY: 0.5
    },
    Type.POISON: {
        Type.GRASS: 2.0, Type.POISON: 0.5, Type.GROUND: 0.5, 
        Type.ROCK: 0.5, Type.GHOST: 0.5, Type.STEEL: 0.0, 
        Type.FAIRY: 2.0
    },
    Type.GROUND: {
        Type.FIRE: 2.0, Type.GRASS: 0.5, Type.ELECTRIC: 2.0, 
        Type.POISON: 2.0, Type.FLYING: 0.0, Type.BUG: 0.5, 
        Type.ROCK: 2.0, Type.STEEL: 2.0
    },
    Type.FLYING: {
        Type.GRASS: 2.0, Type.ELECTRIC: 0.5, Type.FIGHTING: 2.0, 
        Type.BUG: 2.0, Type.ROCK: 0.5, Type.STEEL: 0.5
    },
    Type.PSYCHIC: {
        Type.FIGHTING: 2.0, Type.POISON: 2.0, Type.PSYCHIC: 0.5, 
        Type.DARK: 0.0, Type.STEEL: 0.5
    },
    Type.BUG: {
        Type.FIRE: 0.5, Type.GRASS: 2.0, Type.FIGHTING: 0.5, 
        Type.POISON: 0.5, Type.FLYING: 0.5, Type.PSYCHIC: 2.0, 
        Type.GHOST: 0.5, Type.DARK: 2.0, Type.STEEL: 0.5, Type.FAIRY: 0.5
    },
    Type.ROCK: {
        Type.FIRE: 2.0, Type.ICE: 2.0, Type.FIGHTING: 0.5, 
        Type.GROUND: 0.5, Type.FLYING: 2.0, Type.BUG: 2.0, 
        Type.STEEL: 0.5
    },
    Type.GHOST: {
        Type.NORMAL: 0.0, Type.PSYCHIC: 2.0, Type.GHOST: 2.0, 
        Type.DARK: 0.5
    },
    Type.DRAGON: {
        Type.DRAGON: 2.0, Type.STEEL: 0.5, Type.FAIRY: 0.0
    },
    Type.DARK: {
        Type.FIGHTING: 0.5, Type.PSYCHIC: 2.0, Type.GHOST: 2.0, 
        Type.DARK: 0.5, Type.FAIRY: 0.5
    },
    Type.STEEL: {
        Type.FIRE: 0.5, Type.WATER: 0.5, Type.ELECTRIC: 0.5, 
        Type.ICE: 2.0, Type.ROCK: 2.0, Type.STEEL: 0.5, 
        Type.FAIRY: 2.0
    },
    Type.FAIRY: {
        Type.FIRE: 0.5, Type.FIGHTING: 2.0, Type.POISON: 0.5, 
        Type.DRAGON: 2.0, Type.DARK: 2.0, Type.STEEL: 0.5
    }
}

# 将字符串转为枚举
static func string_to_type(type_str: String) -> int:
    match type_str.to_lower():
        "normal": return Type.NORMAL
        "fire": return Type.FIRE
        "water": return Type.WATER
        "grass": return Type.GRASS
        "electric": return Type.ELECTRIC
        "ice": return Type.ICE
        "fighting": return Type.FIGHTING
        "poison": return Type.POISON
        "ground": return Type.GROUND
        "flying": return Type.FLYING
        "psychic": return Type.PSYCHIC
        "bug": return Type.BUG
        "rock": return Type.ROCK
        "ghost": return Type.GHOST
        "dragon": return Type.DRAGON
        "dark": return Type.DARK
        "steel": return Type.STEEL
        "fairy": return Type.FAIRY
    return Type.NORMAL

# 计算属性相克倍率
static func get_effectiveness(attack_type: String, defender_types: Array) -> float:
    var atk = string_to_type(attack_type)
    var effectiveness = 1.0
    
    for def_type_str in defender_types:
        var def = string_to_type(def_type_str)
        var multiplier = CHART.get(atk, {}).get(def, 1.0)
        effectiveness *= multiplier
    
    return effectiveness

# 获取效果文本
static func get_effectiveness_text(effectiveness: float) -> String:
    if effectiveness == 0.0:
        return "没有效果..."
    elif effectiveness < 1.0:
        return "效果不太好..."
    elif effectiveness > 1.0:
        return "效果拔群!"
    return ""
```

#### 2. 更新 damage_calculator.gd
```gdscript
class_name DamageCalculator
extends Node

func calculate(
    attacker: PokemonInstance, 
    defender: PokemonInstance, 
    move: Dictionary, 
    multipliers: Dictionary = {}
) -> DamageResult:
    
    var result = DamageResult.new()
    
    # 基础参数
    var power := int(move.get("power", 40))
    var category := String(move.get("category", "physical"))
    var move_type := String(move.get("type", "normal"))
    
    # 攻击力/防御力
    var atk := attacker.get_stat("atk") if category == "physical" else attacker.get_stat("spa")
    var def := defender.get_stat("def") if category == "physical" else defender.get_stat("spd2")
    
    # 应用能力阶级修正
    var atk_mul := float(multipliers.get("atk" if category == "physical" else "spa", 1.0))
    var def_mul := float(multipliers.get("def" if category == "physical" else "spd2", 1.0))
    atk = int(max(1, atk * atk_mul))
    def = int(max(1, def * def_mul))
    
    # 基础伤害公式
    var damage := int(((2 * attacker.level / 5.0 + 2) * power * atk / max(1, def)) / 50.0) + 2
    
    # === 新增: 属性相克 ===
    var type_effectiveness = TypeChart.get_effectiveness(move_type, defender.types)
    damage = int(damage * type_effectiveness)
    result.type_effectiveness = type_effectiveness
    
    # === 新增: 随机波动 (85-100%) ===
    var random_factor = randi_range(85, 100) / 100.0
    damage = int(damage * random_factor)
    
    # === 新增: 会心一击 (1/16概率) ===
    var crit_chance = 1.0 / 16.0
    if move.get("high_crit", false):
        crit_chance = 1.0 / 8.0
    
    if randf() < crit_chance:
        damage = int(damage * 1.5)
        result.critical = true
    
    result.damage = max(1, damage)
    return result

class DamageResult:
    var damage: int = 0
    var critical: bool = false
    var type_effectiveness: float = 1.0
    var missed: bool = false
    
    func get_type_text() -> String:
        return TypeChart.get_effectiveness_text(type_effectiveness)
```

#### 3. 更新 battle_engine.gd 中的伤害调用
```gdscript
# 在 _execute_action 方法中
var damage_result = damage_calculator.calculate(attacker, defender, move, mult)
defender.current_hp = max(0, defender.current_hp - damage_result.damage)

# 显示伤害
battle_log.emit("It dealt %d damage." % damage_result.damage)

# 显示属性相克
if damage_result.type_effectiveness != 1.0:
    battle_log.emit(damage_result.get_type_text())

# 显示会心
if damage_result.critical:
    battle_log.emit("会心一击!")
```

**验收标准**:
- [ ] 火系打水系伤害减半
- [ ] 水系打火系伤害加倍
- [ ] 普通系打鬼系无效果
- [ ] 会心一击有提示
- [ ] 效果拔群/不好有提示

---

## 🔴 任务二: 存档系统 (紧急 - 6小时)

### 交付文件
- `scripts/gameplay/systems/save_load_system.gd`
- `scenes/ui/save_menu.tscn` (简化版)

### 详细要求

```gdscript
class_name SaveLoadSystem
extends Node

signal game_saved(slot: int)
signal game_loaded(slot: int)
signal save_deleted(slot: int)

const SAVE_DIR = "user://saves/"
const MAX_SLOTS = 3

func _ready() -> void:
    _ensure_save_dir()

func save_game(slot: int = 0) -> bool:
    # 序列化所有游戏状态
    # 保存为JSON
    pass

func load_game(slot: int = 0) -> bool:
    # 读取JSON
    # 反序列化到游戏系统
    pass

func has_save(slot: int) -> bool:
    pass

func delete_save(slot: int) -> bool:
    pass

# 序列化/反序列化辅助函数
func _serialize_player() -> Dictionary:
    return {
        "party": _serialize_party(BattleSystem.player_party),
        "inventory": InventorySystem.items.duplicate(),
        "position": {
            "map": WorldSystem.map_id,
            "x": int(Player.global_position.x / 16),
            "y": int(Player.global_position.y / 16)
        },
        "money": PlayerData.money if has_node("/root/PlayerData") else 0,
        "playtime": PlayerData.playtime if has_node("/root/PlayerData") else 0
    }

func _serialize_party(party: Array) -> Array:
    var result = []
    for mon in party:
        result.append({
            "species_id": mon.species_id,
            "nickname": mon.nickname if "nickname" in mon else "",
            "level": mon.level,
            "current_hp": mon.current_hp,
            "moves": mon.moves,
            # 新系统字段 (如果存在)
            "experience": mon.experience if "experience" in mon else 0,
            "ivs": mon.ivs if "ivs" in mon else {},
            "evs": mon.evs if "evs" in mon else {},
            "nature": mon.nature if "nature" in mon else "hardy"
        })
    return result
```

**存档数据结构**:
```json
{
  "version": "2.0",
  "timestamp": "2026-02-18T22:00:00",
  "player": {
    "party": [...],
    "inventory": {"monster_ball": 5, "potion": 3},
    "position": {"map": "map_town_01", "x": 10, "y": 12},
    "money": 3000,
    "badges": ["badge_1"],
    "playtime": 3600
  },
  "world": {
    "flags": {"has_starter": true},
    "defeated_trainers": ["trainer_001"],
    "visited_maps": ["map_town_01", "map_route_01"]
  },
  "settings": {
    "text_speed": 1
  }
}
```

**触发存档的时机**:
- 手动存档 (玩家打开菜单选择)
- 战斗结束后自动存档 (可选)
- 进入建筑时自动存档 (可选)

**验收标准**:
- [ ] 可以保存游戏到3个槽位
- [ ] 可以从3个槽位读取
- [ ] 保存后数据正确恢复
- [ ] 队伍、背包、位置都正确保存

---

## 🟡 任务三: PokemonInstance升级 (重要 - 1天)

### 问题描述
当前 PokemonInstance 过于简化，没有IV/EV/性格/经验系统。

### 交付文件
- 更新 `scripts/core/pokemon/PokemonInstance.gd`
- 可选: `scripts/gameplay/pokemon/experience_system.gd`

### 详细要求

```gdscript
class_name PokemonInstance
extends RefCounted

# === 基础信息 ===
var species_id: String
var nickname: String = ""
var level: int = 1
var experience: int = 0

# === 个体值 (0-31, 随机生成) ===
var ivs: Dictionary = {
    "hp": 0, "atk": 0, "def": 0,
    "spa": 0, "spd": 0, "spe": 0
}

# === 努力值 (0-255每项, 总和最大510) ===
var evs: Dictionary = {
    "hp": 0, "atk": 0, "def": 0,
    "spa": 0, "spd": 0, "spe": 0
}

# === 性格 (影响成长) ===
const NATURES = {
    "hardy": {}, "docile": {}, "serious": {}, "bashful": {}, "quirky": {},  # 无变化
    "lonely": {"atk": 1.1, "def": 0.9},
    "brave": {"atk": 1.1, "spe": 0.9},
    "adamant": {"atk": 1.1, "spa": 0.9},
    "naughty": {"atk": 1.1, "spd": 0.9},
    "bold": {"def": 1.1, "atk": 0.9},
    "relaxed": {"def": 1.1, "spe": 0.9},
    "impish": {"def": 1.1, "spa": 0.9},
    "lax": {"def": 1.1, "spd": 0.9},
    "timid": {"spe": 1.1, "atk": 0.9},
    "hasty": {"spe": 1.1, "def": 0.9},
    "jolly": {"spe": 1.1, "spa": 0.9},
    "naive": {"spe": 1.1, "spd": 0.9},
    "modest": {"spa": 1.1, "atk": 0.9},
    "mild": {"spa": 1.1, "def": 0.9},
    "quiet": {"spa": 1.1, "spe": 0.9},
    "rash": {"spa": 1.1, "spd": 0.9},
    "calm": {"spd": 1.1, "atk": 0.9},
    "gentle": {"spd": 1.1, "def": 0.9},
    "sassy": {"spd": 1.1, "spe": 0.9},
    "careful": {"spd": 1.1, "spa": 0.9}
}
var nature: String = "hardy"

# === 状态 ===
var current_hp: int = 0
var status: String = ""  # poison, burn, paralysis, sleep, freeze
var moves: Array = []
var move_pp: Dictionary = {}

# === 缓存 ===
var _cached_stats: Dictionary = {}
var _stats_dirty: bool = true

func _init():
    _randomize_ivs()
    _randomize_nature()

func setup(species: Dictionary, lv: int) -> void:
    species_id = species.get("id", "")
    level = lv
    
    # 从物种数据获取招式
    _setup_moves(species)
    
    # 计算初始HP
    current_hp = get_stat("hp")

func _randomize_ivs() -> void:
    for stat in ivs.keys():
        ivs[stat] = randi() % 32  # 0-31

func _randomize_nature() -> void:
    var nature_list = NATURES.keys()
    nature = nature_list[randi() % nature_list.size()]

func _setup_moves(species: Dictionary) -> void:
    var learnset = species.get("learnset", [])
    moves.clear()
    
    # 学习当前等级或以下的招式
    for entry in learnset:
        if entry.level <= level:
            if moves.size() < 4:
                moves.append(entry.move)
            else:
                # 替换最早的
                moves.remove_at(0)
                moves.append(entry.move)
    
    # 默认招式
    if moves.is_empty():
        moves = species.get("moves", ["tackle"])
    
    # 初始化PP
    for move_id in moves:
        var move = PokemonSystem.get_move(move_id)
        move_pp[move_id] = move.get("pp", 20) if not move.is_empty() else 20

# === 完整能力值计算公式 ===
func get_stat(stat_name: String) -> int:
    if _stats_dirty:
        _recalculate_stats()
    return _cached_stats.get(stat_name, 0)

func _recalculate_stats() -> void:
    var species = PokemonSystem.get_species(species_id)
    var base = species.get("base_stats", {})
    
    for stat in ["hp", "atk", "def", "spa", "spd", "spe"]:
        var base_stat = base.get(stat, 50)
        var iv = ivs.get(stat, 0)
        var ev = evs.get(stat, 0)
        
        # 性格修正
        var nature_mult = NATURES.get(nature, {}).get(stat, 1.0)
        
        if stat == "hp":
            _cached_stats[stat] = _calculate_hp(base_stat, iv, ev)
        else:
            _cached_stats[stat] = _calculate_other_stat(base_stat, iv, ev, nature_mult)
    
    _stats_dirty = false

func _calculate_hp(base: int, iv: int, ev: int) -> int:
    # HP公式: ((2 * Base + IV + EV/4) * Level) / 100 + Level + 10
    return int(((2 * base + iv + ev / 4) * level) / 100) + level + 10

func _calculate_other_stat(base: int, iv: int, ev: int, nature_mult: float) -> int:
    # 其他属性: ((2 * Base + IV + EV/4) * Level) / 100 + 5
    var base_calc = int(((2 * base + iv + ev / 4) * level) / 100) + 5
    return int(base_calc * nature_mult)

# === 经验/升级系统 ===
func gain_exp(amount: int) -> bool:
    experience += amount
    var old_level = level
    
    # 检查升级
    while experience >= _exp_for_next_level():
        experience -= _exp_for_next_level()
        level_up()
    
    return level > old_level

func _exp_for_next_level() -> int:
    # 中等速度成长曲线
    return int(pow(level + 1, 3))

func level_up() -> void:
    var old_max_hp = get_stat("hp")
    level += 1
    _stats_dirty = true
    
    # HP增加时保持当前HP比例
    var new_max_hp = get_stat("hp")
    var hp_diff = new_max_hp - old_max_hp
    current_hp += hp_diff
    
    # 检查新招式
    _check_new_moves()
    
    # 检查进化
    _check_evolution()

func _check_new_moves() -> void:
    var species = PokemonSystem.get_species(species_id)
    var learnset = species.get("learnset", [])
    
    for entry in learnset:
        if entry.level == level and not moves.has(entry.move):
            # TODO: 发出信号通知UI显示"学习新招式"
            if moves.size() < 4:
                moves.append(entry.move)
                move_pp[entry.move] = PokemonSystem.get_move(entry.move).get("pp", 20)
            # else: 提示替换招式

func _check_evolution() -> void:
    var species = PokemonSystem.get_species(species_id)
    var rules = species.get("evolution_rules", [])
    
    for rule in rules:
        if rule.type == "level" and level >= rule.level:
            # TODO: 发出进化信号
            pass

func evolve_to(new_species_id: String) -> void:
    species_id = new_species_id
    _stats_dirty = true
    # 重新计算HP，保持比例
    var ratio = float(current_hp) / get_stat("hp")
    current_hp = int(get_stat("hp") * ratio)

# === 辅助方法 ===
func get_name() -> String:
    if not nickname.is_empty():
        return nickname
    var species = PokemonSystem.get_species(species_id)
    return species.get("name", species_id)

func get_max_hp() -> int:
    return get_stat("hp")

func heal(amount: int) -> void:
    current_hp = min(get_max_hp(), current_hp + amount)

func damage(amount: int) -> void:
    current_hp = max(0, current_hp - amount)

func is_fainted() -> bool:
    return current_hp <= 0

func full_restore() -> void:
    current_hp = get_max_hp()
    status = ""
    # 恢复PP
    for move_id in moves:
        var move = PokemonSystem.get_move(move_id)
        move_pp[move_id] = move.get("pp", 20) if not move.is_empty() else 20
```

**验收标准**:
- [ ] 每只怪物IV不同 (随机)
- [ ] 性格影响能力值 (±10%)
- [ ] 升级后能力值正确增加
- [ ] 经验值累积正确
- [ ] 学习招式逻辑正确

---

## 📋 任务优先级和时间估算

| 任务 | 优先级 | 预计时间 | 依赖 |
|------|--------|----------|------|
| 属性相克 | 🔴 P0 | 4小时 | 无 |
| 存档系统 | 🔴 P0 | 6小时 | 无 |
| PokemonInstance | 🟡 P1 | 1天 | 无 |

**总计**: 约2天工作量

---

## ✅ 验收检查清单

### 属性相克
- [ ] 创建 `type_chart.gd`
- [ ] 更新 `damage_calculator.gd`
- [ ] 更新 `battle_engine.gd` 显示效果文本
- [ ] 测试: 草打水(减半), 火打草(加倍), 普通打鬼(0)

### 存档系统
- [ ] 创建 `save_load_system.gd`
- [ ] 实现 save_game(slot)
- [ ] 实现 load_game(slot)
- [ ] 实现 has_save(slot)
- [ ] 测试: 保存后退出，读取后数据一致

### PokemonInstance
- [ ] 添加IV系统
- [ ] 添加性格系统
- [ ] 添加经验/升级系统
- [ ] 添加学习招式逻辑
- [ ] 测试: 击败敌人获得经验并升级

---

## 💡 实现建议

1. **先实现属性相克** - 这是战斗核心，测试容易
2. **然后存档系统** - 有了存档才能完整测试
3. **最后Pokemon升级** - 依赖前两个系统稳定

**测试方法**:
```gdscript
# 属性相克测试
func test_type_chart():
    assert(TypeChart.get_effectiveness("fire", ["grass"]) == 2.0)
    assert(TypeChart.get_effectiveness("water", ["fire"]) == 2.0)
    assert(TypeChart.get_effectiveness("normal", ["ghost"]) == 0.0)
    print("Type chart tests passed!")
```
