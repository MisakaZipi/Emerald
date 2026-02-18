# 开发Agent任务书 - 绿宝石架构重构

本文档详细描述开发Agent需要完成的具体任务、代码规范和技术要求。

---

## 任务概览

**目标**: 将现有代码重构为模块化、可扩展的架构
**优先级**: 高
**预计工时**: 3-5天

---

## 第一阶段: 基础设施层 (必须先完成)

### 任务 1.1: 创建目录结构

**要求**: 按照架构设计创建目录结构

```bash
# 在 scripts/ 下创建
core/
managers/
gameplay/
  battle/
  pokemon/
  world/
  systems/
presentation/
  ui/
  world/
autoload/
```

**验证标准**: 
- 所有目录存在
- 空目录包含 .gitkeep

---

### 任务 1.2: 重构 Data.gd → DataLoader

**原文件**: `scripts/core/Data.gd` (146行)
**新文件**: `scripts/core/data_loader.gd`

**要求**:
```gdscript
class_name DataLoader
extends Node

var _cache: Dictionary = {}

func load_json(path: String) -> Variant:
    # 现有逻辑，保持缓存机制
    pass

func clear_cache() -> void:
    _cache.clear()

func preload_common_data() -> void:
    # 预加载常用数据
    pass

# 类型安全的获取函数
func get_species(species_id: String) -> SpeciesData:
    pass
    
func get_move(move_id: String) -> MoveData:
    pass
    
func get_item(item_id: String) -> ItemData:
    pass
    
func get_trainer(trainer_id: String) -> TrainerData:
    pass
```

**数据结构定义** (新增文件 `scripts/core/data_types.gd`):
```gdscript
class_name SpeciesData
extends RefCounted

var id: String
var name: String
var types: Array[String]
var base_stats: Dictionary
var learnset: Array[Dictionary]
var evolution_rules: Array[Dictionary]
var catch_rate: int
var growth_rate: String

static func from_dict(dict: Dictionary) -> SpeciesData:
    var data = SpeciesData.new()
    data.id = dict.get("id", "")
    data.name = dict.get("name", "")
    data.types = dict.get("types", [])
    data.base_stats = dict.get("base_stats", {})
    data.learnset = dict.get("learnset", [])
    data.evolution_rules = dict.get("evolution_rules", [])
    data.catch_rate = dict.get("catch_rate", 255)
    data.growth_rate = dict.get("growth_rate", "medium")
    return data
```

**验收标准**:
- [ ] 所有现有功能正常工作
- [ ] 新增类型安全接口
- [ ] 缓存机制保留
- [ ] 向后兼容 (旧代码能跑)

---

## 第二阶段: 战斗系统重构 (核心)

### 任务 2.1: 创建 BattleState

**新文件**: `scripts/gameplay/battle/battle_state.gd`

**要求**:
```gdscript
class_name BattleState
extends RefCounted

enum BattleType { WILD, TRAINER }
enum Phase { START, COMMAND, RESOLVE, END }

# 基本信息
var battle_type: BattleType
var phase: Phase = Phase.START
var turn_count: int = 0

# 队伍
var player_party: Array[PokemonInstance] = []
var enemy_party: Array[PokemonInstance] = []

# 当前出战
var player_active: PokemonInstance = null
var enemy_active: PokemonInstance = null

# 状态
var escape_attempts: int = 0
var field_conditions: Dictionary = {}  # 天气、场地等

# 训练师信息 (仅训练师战)
var trainer_data: Dictionary = {}
var trainer_index: int = 0  # 当前出战的训练师怪物索引

func is_trainer_battle() -> bool:
    return battle_type == BattleType.TRAINER

func get_active_pokemon(side: String) -> PokemonInstance:
    if side == "player":
        return player_active
    return enemy_active

func set_active_pokemon(side: String, pokemon: PokemonInstance) -> void:
    if side == "player":
        player_active = pokemon
    else:
        enemy_active = pokemon

func is_battle_over() -> bool:
    # 检查是否所有怪物都倒下
    var player_all_fainted = player_party.all(func(p): return p.current_hp <= 0)
    var enemy_all_fainted = enemy_party.all(func(p): return p.current_hp <= 0)
    return player_all_fainted or enemy_all_fainted

func get_winner() -> String:
    var player_all_fainted = player_party.all(func(p): return p.current_hp <= 0)
    var enemy_all_fainted = enemy_party.all(func(p): return p.current_hp <= 0)
    
    if player_all_fainted:
        return "enemy"
    elif enemy_all_fainted:
        return "player"
    return ""
```

---

### 任务 2.2: 创建 DamageCalculator

**新文件**: `scripts/gameplay/battle/damage_calculator.gd`

**要求**:
```gdscript
class_name DamageCalculator
extends RefCounted

# 属性相克表 (从 data/type_chart.json 加载)
var type_chart: Dictionary = {}

func _init():
    _load_type_chart()

func calculate_damage(
    attacker: PokemonInstance,
    defender: PokemonInstance,
    move: MoveData
) -> DamageResult:
    
    var result = DamageResult.new()
    
    # 1. 检查是否命中
    if not _check_accuracy(move.accuracy, attacker, defender):
        result.missed = true
        return result
    
    # 2. 基础伤害计算 (宝可梦公式)
    var level = attacker.level
    var power = move.power
    var atk_stat = _get_attack_stat(attacker, move.category)
    var def_stat = _get_defense_stat(defender, move.category)
    
    var base_damage = int(
        ((2.0 * level / 5.0 + 2) * power * atk_stat / def_stat) / 50.0 + 2
    )
    
    # 3. 属性相克
    var type_effectiveness = _get_type_effectiveness(move.type, defender.types)
    
    # 4. 随机波动 (85-100%)
    var random_factor = randi_range(85, 100) / 100.0
    
    # 5. 会心一击 (1/16概率，2倍伤害)
    var crit = randf() < (1.0 / 16.0)
    var crit_multiplier = 2.0 if crit else 1.0
    
    # 6. 最终伤害
    var final_damage = int(base_damage * type_effectiveness * crit_multiplier * random_factor)
    final_damage = max(1, final_damage)
    
    result.damage = final_damage
    result.critical = crit
    result.type_effectiveness = type_effectiveness
    result.missed = false
    
    return result

func _check_accuracy(move_accuracy: int, attacker: PokemonInstance, defender: PokemonInstance) -> bool:
    # 简化版，可扩展命中率修正
    return randi_range(0, 99) < move_accuracy

func _get_attack_stat(pokemon: PokemonInstance, category: String) -> int:
    if category == "special":
        return pokemon.get_stat("spa")
    return pokemon.get_stat("atk")

func _get_defense_stat(pokemon: PokemonInstance, category: String) -> int:
    if category == "special":
        return pokemon.get_stat("spd")
    return pokemon.get_stat("def")

func _get_type_effectiveness(attack_type: String, defender_types: Array) -> float:
    var effectiveness = 1.0
    for def_type in defender_types:
        var multiplier = type_chart.get(attack_type, {}).get(def_type, 1.0)
        effectiveness *= multiplier
    return effectiveness

func _load_type_chart() -> void:
    # 默认相克表
    type_chart = {
        "normal": {"rock": 0.5, "ghost": 0.0, "steel": 0.5},
        "fire": {"fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 2.0, "bug": 2.0, "rock": 0.5, "dragon": 0.5, "steel": 2.0},
        "water": {"fire": 2.0, "water": 0.5, "grass": 0.5, "ground": 2.0, "rock": 2.0, "dragon": 0.5},
        "grass": {"fire": 0.5, "water": 2.0, "grass": 0.5, "poison": 0.5, "ground": 2.0, "flying": 0.5, "bug": 0.5, "rock": 2.0, "dragon": 0.5, "steel": 0.5},
        "electric": {"water": 2.0, "grass": 0.5, "electric": 0.5, "ground": 0.0, "flying": 2.0, "dragon": 0.5},
        "ice": {"fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 0.5, "ground": 2.0, "flying": 2.0, "dragon": 2.0, "steel": 0.5},
        "fighting": {"normal": 2.0, "ice": 2.0, "poison": 0.5, "flying": 0.5, "psychic": 0.5, "bug": 0.5, "rock": 2.0, "ghost": 0.0, "dark": 2.0, "steel": 2.0, "fairy": 0.5},
        "poison": {"grass": 2.0, "poison": 0.5, "ground": 0.5, "rock": 0.5, "ghost": 0.5, "steel": 0.0, "fairy": 2.0},
        "ground": {"fire": 2.0, "grass": 0.5, "electric": 2.0, "poison": 2.0, "flying": 0.0, "bug": 0.5, "rock": 2.0, "steel": 2.0},
        "flying": {"grass": 2.0, "electric": 0.5, "fighting": 2.0, "bug": 2.0, "rock": 0.5, "steel": 0.5},
        "psychic": {"fighting": 2.0, "poison": 2.0, "psychic": 0.5, "dark": 0.0, "steel": 0.5},
        "bug": {"fire": 0.5, "grass": 2.0, "fighting": 0.5, "poison": 0.5, "flying": 0.5, "psychic": 2.0, "ghost": 0.5, "dark": 2.0, "steel": 0.5, "fairy": 0.5},
        "rock": {"fire": 2.0, "ice": 2.0, "fighting": 0.5, "ground": 0.5, "flying": 2.0, "bug": 2.0, "steel": 0.5},
        "ghost": {"normal": 0.0, "psychic": 2.0, "ghost": 2.0, "dark": 0.5},
        "dragon": {"dragon": 2.0, "steel": 0.5, "fairy": 0.0},
        "dark": {"fighting": 0.5, "psychic": 2.0, "ghost": 2.0, "dark": 0.5, "fairy": 0.5},
        "steel": {"fire": 0.5, "water": 0.5, "electric": 0.5, "ice": 2.0, "rock": 2.0, "steel": 0.5, "fairy": 2.0},
        "fairy": {"fire": 0.5, "fighting": 2.0, "poison": 0.5, "dragon": 2.0, "dark": 2.0, "steel": 0.5}
    }

class DamageResult:
    var damage: int = 0
    var missed: bool = false
    var critical: bool = false
    var type_effectiveness: float = 1.0
    
    func get_effectiveness_text() -> String:
        if type_effectiveness == 0.0:
            return "没有效果..."
        elif type_effectiveness < 1.0:
            return "效果不太好..."
        elif type_effectiveness > 1.0:
            return "效果拔群!"
        return ""
```

---

### 任务 2.3: 创建 TurnManager

**新文件**: `scripts/gameplay/battle/turn_manager.gd`

**要求**:
```gdscript
class_name TurnManager
extends RefCounted

signal turn_started(turn_number: int)
signal turn_ended(turn_number: int)

var current_turn: int = 0
var action_queue: Array[BattleAction] = []
var state: BattleState = null

func setup(battle_state: BattleState) -> void:
    state = battle_state
    current_turn = 0

func start_turn() -> void:
    current_turn += 1
    action_queue.clear()
    turn_started.emit(current_turn)

func queue_action(action: BattleAction) -> void:
    action_queue.append(action)

func resolve_turn() -> Array[ActionResult]:
    # 按优先级排序行动
    _sort_actions_by_priority()
    
    var results: Array[ActionResult] = []
    
    for action in action_queue:
        var result = _execute_action(action)
        results.append(result)
        
        # 检查战斗是否结束
        if state.is_battle_over():
            break
    
    turn_ended.emit(current_turn)
    return results

func _sort_actions_by_priority() -> void:
    # 排序规则：优先级高的先动，相同则按速度
    action_queue.sort_custom(func(a, b):
        var priority_a = _get_action_priority(a)
        var priority_b = _get_action_priority(b)
        if priority_a != priority_b:
            return priority_a > priority_b
        # 优先级相同，比较速度
        var speed_a = state.get_active_pokemon(a.side).get_stat("spe")
        var speed_b = state.get_active_pokemon(b.side).get_stat("spe")
        return speed_a > speed_b
    )

func _get_action_priority(action: BattleAction) -> int:
    # 招式自带优先级
    if action.type == "move":
        var move = Data.get_move(action.data)
        return move.get("priority", 0)
    # 道具、逃跑等通常优先级为0
    return 0

func _execute_action(action: BattleAction) -> ActionResult:
    var result = ActionResult.new()
    result.action = action
    
    match action.type:
        "move":
            result = _execute_move_action(action)
        "item":
            result = _execute_item_action(action)
        "switch":
            result = _execute_switch_action(action)
        "run":
            result = _execute_run_action(action)
    
    return result

func _execute_move_action(action: BattleAction) -> ActionResult:
    var result = ActionResult.new()
    var attacker = state.get_active_pokemon(action.side)
    var defender = state.get_active_pokemon(_get_opposite_side(action.side))
    var move = Data.get_move(action.data)
    
    var damage_result = DamageCalculator.new().calculate_damage(attacker, defender, move)
    
    if damage_result.missed:
        result.success = false
        result.message = "%s的攻击没有命中!" % attacker.name
    else:
        defender.current_hp = max(0, defender.current_hp - damage_result.damage)
        result.success = true
        result.damage_dealt = damage_result.damage
        result.message = "%s使用了%s!" % [attacker.name, move.name]
        if damage_result.critical:
            result.message += " 会心一击!"
        if damage_result.type_effectiveness != 1.0:
            result.message += " " + damage_result.get_effectiveness_text()
    
    return result

func _get_opposite_side(side: String) -> String:
    return "enemy" if side == "player" else "player"

# 其他执行函数省略，根据现有逻辑实现
```

---

### 任务 2.4: 创建 BattleEngine (主控制器)

**新文件**: `scripts/gameplay/battle/battle_engine.gd`

**要求**:
```gdscript
class_name BattleEngine
extends Node

# 信号
signal battle_started(battle_type: String, opponent_name: String)
signal turn_started(turn_number: int)
signal action_executed(result: ActionResult)
signal battle_log(message: String)
signal battle_ended(result: BattleResult)

# 子系统
var state: BattleState = null
var turn_manager: TurnManager = null
var battle_ai: BattleAI = null

# 状态
var _waiting_for_player: bool = false
var _player_action: BattleAction = null

func _ready() -> void:
    turn_manager = TurnManager.new()
    turn_manager.turn_started.connect(_on_turn_started)
    turn_manager.turn_ended.connect(_on_turn_ended)
    battle_ai = BattleAI.new()

func start_wild_battle(encounter: Dictionary) -> void:
    state = BattleState.new()
    state.battle_type = BattleState.BattleType.WILD
    
    # 设置玩家队伍
    state.player_party = BattleSystem.player_party.duplicate()
    state.player_active = state.player_party[0]
    
    # 创建野生怪物
    var wild = PokemonSystem.create_instance(encounter.monster_id, encounter.level)
    state.enemy_party = [wild]
    state.enemy_active = wild
    
    battle_started.emit("wild", wild.name)
    _start_battle_loop()

func start_trainer_battle(trainer_id: String) -> void:
    var trainer_data = Data.get_trainer(trainer_id)
    
    state = BattleState.new()
    state.battle_type = BattleState.BattleType.TRAINER
    state.trainer_data = trainer_data
    
    # 设置玩家队伍
    state.player_party = BattleSystem.player_party.duplicate()
    state.player_active = state.player_party[0]
    
    # 设置训练师队伍
    for entry in trainer_data.get("team", []):
        var mon = PokemonSystem.create_instance(entry.monster_id, entry.level)
        if mon:
            state.enemy_party.append(mon)
    
    if not state.enemy_party.is_empty():
        state.enemy_active = state.enemy_party[0]
    
    battle_started.emit("trainer", trainer_data.get("name", "训练师"))
    _start_battle_loop()

func _start_battle_loop() -> void:
    turn_manager.setup(state)
    _run_turn()

func _run_turn() -> void:
    if state.is_battle_over():
        _end_battle()
        return
    
    turn_manager.start_turn()
    
    # 等待玩家输入
    _waiting_for_player = true
    _player_action = null
    
    # AI决策 (异步)
    var ai_action = battle_ai.decide_action(state, "enemy")
    turn_manager.queue_action(ai_action)

func submit_player_action(action: BattleAction) -> void:
    if not _waiting_for_player:
        return
    
    _player_action = action
    _waiting_for_player = false
    
    turn_manager.queue_action(action)
    
    # 执行回合
    var results = turn_manager.resolve_turn()
    
    for result in results:
        action_executed.emit(result)
        if not result.message.is_empty():
            battle_log.emit(result.message)
    
    # 延迟后下一回合
    await get_tree().create_timer(1.0).timeout
    _run_turn()

func _end_battle() -> void:
    var winner = state.get_winner()
    var result = BattleResult.new()
    result.winner = winner
    result.is_trainer_battle = state.is_trainer_battle()
    
    if winner == "player":
        result.exp_gained = _calculate_exp_reward()
        result.money_gained = _calculate_money_reward()
    
    battle_ended.emit(result)
    
    # 清理
    state = null
    Game.change_state(Game.STATE_FIELD)

func _calculate_exp_reward() -> int:
    # 简化经验计算
    return 50 * state.enemy_active.level

func _calculate_money_reward() -> int:
    if state.is_trainer_battle():
        return state.trainer_data.get("money", 100)
    return 0

func _on_turn_started(turn_number: int) -> void:
    turn_started.emit(turn_number)

func _on_turn_ended(turn_number: int) -> void:
    pass

func is_waiting_for_player() -> bool:
    return _waiting_for_player

# 便捷方法
func get_player_moves() -> Array[Dictionary]:
    if state == null or state.player_active == null:
        return []
    
    var moves: Array[Dictionary] = []
    for move_id in state.player_active.moves:
        moves.append(Data.get_move(move_id))
    return moves

func attempt_escape() -> bool:
    if state.is_trainer_battle():
        return false
    
    state.escape_attempts += 1
    var player_speed = state.player_active.get_stat("spe")
    var enemy_speed = state.enemy_active.get_stat("spe")
    
    if player_speed >= enemy_speed:
        return true
    
    var odds = int(floor(player_speed * 128.0 / enemy_speed) + 30 * state.escape_attempts) % 256
    return randi_range(0, 255) < odds
```

---

## 第三阶段: 存档系统

### 任务 3.1: 创建 SaveLoadSystem

**新文件**: `scripts/gameplay/systems/save_load_system.gd`

**要求**:
```gdscript
class_name SaveLoadSystem
extends Node

signal game_saved(slot: int)
signal game_loaded(slot: int)
signal save_deleted(slot: int)

const SAVE_DIR = "user://saves/"
const CURRENT_VERSION = "2.0"
const MAX_SLOTS = 3

func _ready() -> void:
    _ensure_save_dir()

func _ensure_save_dir() -> void:
    var dir = DirAccess.open("user://")
    if not dir.dir_exists("saves"):
        dir.make_dir("saves")

func save_game(slot: int = 0) -> bool:
    if slot < 0 or slot >= MAX_SLOTS:
        push_error("Invalid save slot: %d" % slot)
        return false
    
    var save_data = _gather_save_data()
    var json = JSON.stringify(save_data, "  ")
    
    var path = SAVE_DIR + "save_%d.json" % slot
    var file = FileAccess.open(path, FileAccess.WRITE)
    if file == null:
        push_error("Failed to open save file: %s" % path)
        return false
    
    file.store_string(json)
    file.close()
    
    game_saved.emit(slot)
    return true

func load_game(slot: int = 0) -> bool:
    if not has_save(slot):
        return false
    
    var path = SAVE_DIR + "save_%d.json" % slot
    var file = FileAccess.open(path, FileAccess.READ)
    if file == null:
        return false
    
    var json = file.get_as_text()
    file.close()
    
    var parse_result = JSON.parse_string(json)
    if parse_result == null:
        push_error("Failed to parse save file")
        return false
    
    _apply_save_data(parse_result)
    game_loaded.emit(slot)
    return true

func has_save(slot: int = 0) -> bool:
    var path = SAVE_DIR + "save_%d.json" % slot
    return FileAccess.file_exists(path)

func delete_save(slot: int = 0) -> bool:
    if not has_save(slot):
        return false
    
    var path = SAVE_DIR + "save_%d.json" % slot
    var dir = DirAccess.open(SAVE_DIR)
    var success = dir.remove(path) == OK
    
    if success:
        save_deleted.emit(slot)
    
    return success

func get_save_info(slot: int = 0) -> Dictionary:
    if not has_save(slot):
        return {}
    
    var path = SAVE_DIR + "save_%d.json" % slot
    var file = FileAccess.open(path, FileAccess.READ)
    var json = file.get_as_text()
    file.close()
    
    var data = JSON.parse_string(json)
    if data == null:
        return {}
    
    return {
        "slot": slot,
        "version": data.get("version", "unknown"),
        "timestamp": data.get("timestamp", ""),
        "player_name": data.get("data", {}).get("player", {}).get("name", "Unknown"),
        "playtime": data.get("data", {}).get("player", {}).get("playtime", 0),
        "badges": data.get("data", {}).get("player", {}).get("badges", []).size()
    }

func _gather_save_data() -> Dictionary:
    var data = {
        "version": CURRENT_VERSION,
        "timestamp": Time.get_datetime_string_from_system(),
        "data": {
            "player": _serialize_player(),
            "world": _serialize_world(),
            "settings": _serialize_settings()
        }
    }
    return data

func _serialize_player() -> Dictionary:
    return {
        "name": "Player",  # TODO: 从PlayerData获取
        "position": {
            "map_id": WorldSystem.map_id if WorldSystem else "",
            "x": int(Player.global_position.x / 16) if Player else 0,
            "y": int(Player.global_position.y / 16) if Player else 0
        },
        "party": _serialize_party(BattleSystem.player_party),
        "inventory": InventorySystem.items.duplicate(),
        "money": 0,  # TODO: 添加金钱系统
        "playtime": 0,  # TODO: 添加游戏时间
        "badges": []  # TODO: 从EventSystem获取
    }

func _serialize_party(party: Array) -> Array:
    var result = []
    for mon in party:
        result.append({
            "species_id": mon.species_id,
            "nickname": mon.nickname,
            "level": mon.level,
            "experience": mon.experience,
            "current_hp": mon.current_hp,
            "moves": mon.moves,
            "ivs": mon.ivs,
            "evs": mon.evs,
            "nature": mon.nature,
            "ability": mon.ability,
            "held_item": mon.held_item
        })
    return result

func _serialize_world() -> Dictionary:
    return {
        "flags": EventSystem._flags.duplicate(),
        "defeated_trainers": [],  # TODO: 实现
        "visited_maps": [],  # TODO: 实现
        "completed_events": [],  # TODO: 实现
        "active_quests": [],  # TODO: 实现
        "completed_quests": []  # TODO: 实现
    }

func _serialize_settings() -> Dictionary:
    return {
        "text_speed": 1,
        "battle_animations": true,
        "sound_volume": 0.8
    }

func _apply_save_data(data: Dictionary) -> void:
    var save_data = data.get("data", {})
    _deserialize_player(save_data.get("player", {}))
    _deserialize_world(save_data.get("world", {}))
    _deserialize_settings(save_data.get("settings", {}))

func _deserialize_player(player_data: Dictionary) -> void:
    # 恢复队伍
    var party_data = player_data.get("party", [])
    BattleSystem.player_party.clear()
    for mon_data in party_data:
        var mon = PokemonSystem.create_instance(mon_data.species_id, mon_data.level)
        if mon:
            mon.nickname = mon_data.get("nickname", "")
            mon.experience = mon_data.get("experience", 0)
            mon.current_hp = mon_data.get("current_hp", mon.get_max_hp())
            mon.moves = mon_data.get("moves", mon.moves)
            mon.ivs = mon_data.get("ivs", mon.ivs)
            mon.evs = mon_data.get("evs", mon.evs)
            mon.nature = mon_data.get("nature", "")
            mon.ability = mon_data.get("ability", "")
            mon.held_item = mon_data.get("held_item", "")
            BattleSystem.player_party.append(mon)
    
    # 恢复背包
    InventorySystem.items = player_data.get("inventory", {})
    
    # 恢复位置
    var pos = player_data.get("position", {})
    var map_id = pos.get("map_id", "map_town_01")
    var x = pos.get("x", 3)
    var y = pos.get("y", 10)
    # TODO: 传送到对应位置

func _deserialize_world(world_data: Dictionary) -> void:
    EventSystem._flags = world_data.get("flags", {}).duplicate()
    # TODO: 恢复其他世界状态

func _deserialize_settings(settings_data: Dictionary) -> void:
    # TODO: 应用设置
    pass
```

---

## 第四阶段: PokemonSystem 增强

### 任务 4.1: 重构 PokemonInstance

**新文件**: `scripts/gameplay/pokemon/pokemon_instance.gd`

**要求**:
```gdscript
class_name PokemonInstance
extends RefCounted

# 静态常量
const MAX_IV = 31
const MAX_EV = 255
const MAX_EV_TOTAL = 510
const NATURES = {
    "hardy": {},
    "lonely": {"atk": 1.1, "def": 0.9},
    "brave": {"atk": 1.1, "spe": 0.9},
    "adamant": {"atk": 1.1, "spa": 0.9},
    "naughty": {"atk": 1.1, "spd": 0.9},
    "bold": {"def": 1.1, "atk": 0.9},
    "docile": {},
    "relaxed": {"def": 1.1, "spe": 0.9},
    "impish": {"def": 1.1, "spa": 0.9},
    "lax": {"def": 1.1, "spd": 0.9},
    "timid": {"spe": 1.1, "atk": 0.9},
    "hasty": {"spe": 1.1, "def": 0.9},
    "serious": {},
    "jolly": {"spe": 1.1, "spa": 0.9},
    "naive": {"spe": 1.1, "spd": 0.9},
    "modest": {"spa": 1.1, "atk": 0.9},
    "mild": {"spa": 1.1, "def": 0.9},
    "quiet": {"spa": 1.1, "spe": 0.9},
    "bashful": {},
    "rash": {"spa": 1.1, "spd": 0.9},
    "calm": {"spd": 1.1, "atk": 0.9},
    "gentle": {"spd": 1.1, "def": 0.9},
    "sassy": {"spd": 1.1, "spe": 0.9},
    "careful": {"spd": 1.1, "spa": 0.9},
    "quirky": {}
}

# 基础信息
var species_id: String
var nickname: String = ""
var level: int = 1
var experience: int = 0

# 个体值 (Individual Values) - 创建时随机
var ivs: Dictionary = {
    "hp": 0, "atk": 0, "def": 0,
    "spa": 0, "spd": 0, "spe": 0
}

# 努力值 (Effort Values) - 击败怪物获得
var evs: Dictionary = {
    "hp": 0, "atk": 0, "def": 0,
    "spa": 0, "spd": 0, "spe": 0
}

# 当前状态
var current_hp: int = 0
var status: String = ""  # 异常状态: poison, burn, paralysis, sleep, freeze
var status_turns: int = 0  # 状态剩余回合

# 招式
var moves: Array[String] = []
var move_pp: Dictionary = {}  # 每个招式的剩余PP

# 性格
var nature: String = "hardy"

# 特性
var ability: String = ""

# 携带物品
var held_item: String = ""

# 缓存
var _cached_stats: Dictionary = {}
var _stats_dirty: bool = true

func _init():
    _randomize_ivs()
    _randomize_nature()

func setup_from_species(species_id: String, level: int) -> void:
    self.species_id = species_id
    self.level = level
    
    var species = PokemonSystem.get_species(species_id)
    if species.is_empty():
        push_error("Unknown species: %s" % species_id)
        return
    
    # 设置基础招式
    _setup_initial_moves(species)
    
    # 设置特性 (随机)
    var abilities = species.get("abilities", [])
    if not abilities.is_empty():
        ability = abilities[randi() % abilities.size()]
    
    # 计算初始HP
    current_hp = get_stat("hp")

func _randomize_ivs() -> void:
    for stat in ivs.keys():
        ivs[stat] = randi() % (MAX_IV + 1)

func _randomize_nature() -> void:
    var nature_list = NATURES.keys()
    nature = nature_list[randi() % nature_list.size()]

func _setup_initial_moves(species: Dictionary) -> void:
    var learnset = species.get("learnset", [])
    moves.clear()
    
    # 学习当前等级或以下的招式
    for entry in learnset:
        if entry.level <= level:
            if not moves.has(entry.move):
                if moves.size() < 4:
                    moves.append(entry.move)
                else:
                    # 替换最早的招式
                    moves.remove_at(0)
                    moves.append(entry.move)
    
    # 初始化PP
    for move_id in moves:
        var move = Data.get_move(move_id)
        move_pp[move_id] = move.get("pp", 20)

func get_name() -> String:
    if not nickname.is_empty():
        return nickname
    var species = PokemonSystem.get_species(species_id)
    return species.get("name", species_id)

func get_max_hp() -> int:
    var species = PokemonSystem.get_species(species_id)
    var base_hp = species.get("base_stats", {}).get("hp", 50)
    return _calculate_hp(base_hp)

func get_stat(stat_name: String) -> int:
    if _stats_dirty:
        _recalculate_stats()
    return _cached_stats.get(stat_name, 0)

func _recalculate_stats() -> void:
    var species = PokemonSystem.get_species(species_id)
    var base_stats = species.get("base_stats", {})
    
    for stat in ["hp", "atk", "def", "spa", "spd", "spe"]:
        var base = base_stats.get(stat, 50)
        var iv = ivs.get(stat, 0)
        var ev = evs.get(stat, 0)
        
        if stat == "hp":
            _cached_stats[stat] = _calculate_hp(base)
        else:
            _cached_stats[stat] = _calculate_other_stat(base, iv, ev, stat)
    
    _stats_dirty = false

func _calculate_hp(base: int) -> int:
    var iv = ivs.get("hp", 0)
    var ev = evs.get("hp", 0)
    return int(((2 * base + iv + ev / 4) * level) / 100) + level + 10

func _calculate_other_stat(base: int, iv: int, ev: int, stat_name: String) -> int:
    var nature_mult = _get_nature_multiplier(stat_name)
    var base_calc = int(((2 * base + iv + ev / 4) * level) / 100) + 5
    return int(base_calc * nature_mult)

func _get_nature_multiplier(stat: String) -> float:
    var nature_data = NATURES.get(nature, {})
    return nature_data.get(stat, 1.0)

func gain_experience(amount: int) -> bool:
    experience += amount
    var old_level = level
    
    while _can_level_up():
        level += 1
        _on_level_up()
    
    _stats_dirty = true
    return level > old_level

func _can_level_up() -> bool:
    return experience >= _get_exp_for_level(level + 1)

func _get_exp_for_level(target_level: int) -> int:
    # 中等速度成长曲线
    return int(pow(target_level, 3))

func _on_level_up() -> void:
    # 恢复HP (绿宝石机制)
    var old_max = get_max_hp()
    _stats_dirty = true
    var new_max = get_max_hp()
    current_hp += (new_max - old_max)
    
    # 检查新招式
    _check_new_moves()
    
    # 检查进化
    _check_evolution()

func _check_new_moves() -> void:
    var species = PokemonSystem.get_species(species_id)
    var learnset = species.get("learnset", [])
    
    for entry in learnset:
        if entry.level == level and not moves.has(entry.move):
            # 学习新招式
            if moves.size() < 4:
                moves.append(entry.move)
            else:
                # 需要替换，触发选择事件
                # TODO: 发出信号让玩家选择
                pass

func _check_evolution() -> void:
    var species = PokemonSystem.get_species(species_id)
    var rules = species.get("evolution_rules", [])
    
    for rule in rules:
        if rule.type == "level" and level >= rule.level:
            # 触发进化
            # TODO: 发出进化信号
            pass

evolve_to(target_species_id: String) -> void:
    species_id = target_species_id
    _stats_dirty = true
    # 重新计算HP (保持当前HP比例)
    var old_ratio = float(current_hp) / get_max_hp()
    current_hp = int(get_max_hp() * old_ratio)

func heal(amount: int) -> void:
    current_hp = min(get_max_hp(), current_hp + amount)

func damage(amount: int) -> void:
    current_hp = max(0, current_hp - amount)

func is_fainted() -> bool:
    return current_hp <= 0

func can_use_move(move_id: String) -> bool:
    return move_pp.get(move_id, 0) > 0 and not is_fainted()

func use_move(move_id: String) -> void:
    if move_pp.has(move_id):
        move_pp[move_id] = max(0, move_pp[move_id] - 1)

func restore_pp(move_id: String = "", amount: int = 999) -> void:
    if move_id.is_empty():
        # 恢复所有
        for m in moves:
            var max_pp = Data.get_move(m).get("pp", 20)
            move_pp[m] = max_pp
    else:
        var max_pp = Data.get_move(move_id).get("pp", 20)
        move_pp[move_id] = min(max_pp, move_pp.get(move_id, 0) + amount)

func full_restore() -> void:
    current_hp = get_max_hp()
    status = ""
    status_turns = 0
    restore_pp()
```

---

## 第五阶段: 整合与测试

### 任务 5.1: 更新项目配置

**文件**: `project.godot`

**要求**: 更新 autoload 顺序
```ini
[autoload]
Game="*res://scripts/autoload/game.gd"
Data="*res://scripts/core/data_loader.gd"
AudioManager="*res://scripts/managers/audio_manager.gd"
SceneManager="*res://scripts/managers/scene_manager.gd"
SaveLoadSystem="*res://scripts/gameplay/systems/save_load_system.gd"
InventorySystem="*res://scripts/gameplay/systems/inventory_system.gd"
PokemonSystem="*res://scripts/gameplay/pokemon/pokemon_system.gd"
BattleEngine="*res://scripts/gameplay/battle/battle_engine.gd"
EventSystem="*res://scripts/gameplay/systems/event_system.gd"
```

### 任务 5.2: 创建测试场景

**新文件**: `scenes/test/test_battle.tscn`

**要求**: 创建测试场景验证战斗系统
- 测试野生战斗
- 测试训练师战斗
- 测试逃跑
- 测试属性相克
- 测试捕捉

---

## 代码规范检查清单

每个任务完成后，请确认:

- [ ] **命名规范**: 类名 PascalCase, 函数/变量 snake_case, 常量 UPPER_SNAKE_CASE
- [ ] **类型安全**: 尽量使用静态类型声明 (: Type)
- [ ] **信号文档**: 每个信号添加注释说明触发时机和参数
- [ ] **空值检查**: 公共函数的参数做空值检查
- [ ] **错误处理**: 使用 push_error() 报告错误，不要静默失败
- [ ] **性能**: 避免在 _process 中做 heavy 计算
- [ ] **内存**: 使用 RefCounted 而非 Node 用于纯数据类

---

## 验收标准

### 功能验收
- [ ] 野生战斗完整流程
- [ ] 训练师战斗完整流程
- [ ] 存档/读档功能
- [ ] 属性相克正确计算
- [ ] 怪物升级/学习招式
- [ ] 逃跑成功率正确

### 代码验收
- [ ] 旧 BattleSystem.gd 已被新 BattleEngine 替代
- [ ] 没有循环依赖
- [ ] 所有信号正确连接和断开
- [ ] 内存无泄漏 (使用 Monitor 检查)

---

## 附录: 数据文件更新要求

### data/type_chart.json (新增)
```json
{
  "normal": {"rock": 0.5, "ghost": 0.0, "steel": 0.5},
  "fire": {"fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 2.0, "bug": 2.0, "rock": 0.5, "dragon": 0.5, "steel": 2.0},
  "water": {"fire": 2.0, "water": 0.5, "grass": 0.5, "ground": 2.0, "rock": 2.0, "dragon": 0.5},
  "grass": {"fire": 0.5, "water": 2.0, "grass": 0.5, "poison": 0.5, "ground": 2.0, "flying": 0.5, "bug": 0.5, "rock": 2.0, "dragon": 0.5, "steel": 0.5},
  "electric": {"water": 2.0, "grass": 0.5, "electric": 0.5, "ground": 0.0, "flying": 2.0, "dragon": 0.5}
}
```

### data/monsters/monsters.json 更新
每个怪物需要添加:
```json
{
  "abilities": ["overgrow"],
  "ev_yield": {"spa": 1},
  "catch_rate": 45,
  "gender_ratio": 0.5
}
```

---

**交付物**: 
1. 所有新脚本文件
2. 更新后的场景文件
3. 测试报告 (列出测试通过的项)
4. 已知问题清单 (如果有)
