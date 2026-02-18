# 绿宝石项目架构设计总览 (v2.0)

本文档是项目最高层级的设计蓝图，定义整体架构、模块划分、数据流转和规范标准。

---

## 1. 架构总览

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              PRESENTATION 层                                 │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │  WorldScene  │ │ BattleScene  │ │  MenuScene   │ │DialogueScene │       │
│  │  世界表现     │ │  战斗表现     │ │  菜单表现     │ │  对话表现     │       │
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘       │
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              MANAGER 层                                      │
│  ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐            │
│  │   SceneManager   │ │   InputManager   │ │   AudioManager   │            │
│  │   场景切换/过渡   │ │   输入路由/映射   │ │   BGM/SFX管理     │            │
│  └──────────────────┘ └──────────────────┘ └──────────────────┘            │
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              GAMEPLAY 层                                     │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │BattleEngine  │ │PokemonSystem │ │QuestSystem   │ │EventSystem   │       │
│  │战斗核心引擎   │ │怪物数据管理   │ │任务追踪系统   │ │事件脚本系统   │       │
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘       │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │InventorySys  │ │EncounterSys  │ │SaveLoadSys   │ │WorldSystem   │       │
│  │背包管理系统   │ │遭遇系统       │ │存档系统       │ │世界地图系统   │       │
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘       │
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              DATA 层                                         │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │  GameState   │ │  PlayerData  │ │  WorldData   │ │ BattleState  │       │
│  │  全局状态     │ │  玩家数据     │ │  世界状态     │ │ 战斗状态      │       │
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘       │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐                        │
│  │ StaticData   │ │ ConfigData   │ │  TextData    │                        │
│  │ 静态配置      │ │ 游戏设置      │ │  本地化文本   │                        │
│  └──────────────┘ └──────────────┘ └──────────────┘                        │
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              INFRASTRUCTURE 层                               │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │  DataLoader  │ │   Logger     │ │   TimerSys   │ │   Utils      │       │
│  │  JSON/资源加载│ │   日志系统    │ │   定时系统    │ │   工具函数    │       │
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘       │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. 全局规范

### 2.1 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 类名 | PascalCase | `BattleEngine`, `PokemonInstance` |
| 函数 | snake_case | `calculate_damage()`, `load_game()` |
| 变量 | snake_case | `player_party`, `current_hp` |
| 常量 | UPPER_SNAKE_CASE | `MAX_PARTY_SIZE`, `TYPE_CHART` |
| 信号 | snake_case + 动词过去式 | `battle_ended`, `item_used` |
| 文件 | snake_case.gd | `battle_engine.gd`, `inventory_system.gd` |
| 场景 | PascalCase.tscn | `BattleScene.tscn`, `Player.tscn` |

### 2.2 目录结构规范

```
scripts/
  core/                    # 基础设施层
    data_loader.gd
    logger.gd
    timer_system.gd
    utils.gd
    
  managers/                # 管理层
    scene_manager.gd
    input_manager.gd
    audio_manager.gd
    
  gameplay/                # 游戏逻辑层
    battle/
      battle_engine.gd
      battle_state.gd
      turn_manager.gd
      damage_calculator.gd
      battle_ai.gd
    pokemon/
      pokemon_system.gd
      pokemon_instance.gd
      evolution_system.gd
      experience_system.gd
    world/
      world_system.gd
      encounter_system.gd
      map_loader.gd
    systems/
      inventory_system.gd
      quest_system.gd
      event_system.gd
      save_load_system.gd
      
  presentation/            # 表现层
    ui/
      dialogue_box.gd
      bag_menu.gd
      battle_ui.gd
      party_menu.gd
    world/
      player_controller.gd
      npc_controller.gd
      camera_controller.gd
      
  autoload/                # 自动加载的单例
    game.gd                 # 游戏主控制器
    data.gd                 # 数据管理器

scenes/
  main.tscn
  world/
    world.tscn
    player.tscn
    npc.tscn
  battle/
    battle_scene.tscn
  ui/
    dialogue_box.tscn
    bag_menu.tscn
    party_menu.tscn

data/
  maps/                    # 地图数据
  monsters/                # 怪物数据
  moves/                   # 招式数据
  items/                   # 物品数据
  trainers/                # 训练师数据
  encounters/              # 遭遇表
  events/                  # 事件脚本
  quests/                  # 任务配置
  dialogues/               # 对话文本
  save/                    # 存档目录 (运行时生成)

assets/
  characters/              # 角色精灵
  monsters/                # 怪物图
  tilesets/                # 瓦片集
  ui/                      # UI素材
  battle/                  # 战斗素材
  audio/                   # 音频
```

### 2.3 代码组织原则

1. **单一职责**: 一个类只做一件事
2. **依赖倒置**: 高层模块不依赖低层模块，都依赖抽象
3. **数据驱动**: 游戏逻辑尽量通过配置数据控制
4. **信号解耦**: 模块间通过信号通信，避免直接引用
5. **状态分离**: 数据状态 (State) 与逻辑处理 (System) 分离

---

## 3. 核心模块详细设计

### 3.1 BattleEngine (战斗引擎)

**职责**: 管理整个战斗流程，协调各个子系统

**核心类**:
```gdscript
class_name BattleEngine
extends Node

# 子系统引用
@onready var turn_manager: TurnManager
@onready var damage_calculator: DamageCalculator
@onready var battle_ai: BattleAI
@onready var state: BattleState

# 信号
signal battle_started(battle_type: String)
signal turn_started(turn_number: int)
signal action_executed(action: BattleAction)
signal battle_ended(result: BattleResult)

# 公共接口
func start_wild_battle(encounter: EncounterData) -> void
func start_trainer_battle(trainer: TrainerData) -> void
func player_select_action(action: BattleAction) -> void
func get_valid_actions() -> Array[BattleAction]
```

**BattleState 数据结构**:
```gdscript
class_name BattleState
extends RefCounted

enum BattleType { WILD, TRAINER }
enum Phase { START, COMMAND, RESOLVE, END }

var battle_type: BattleType
var phase: Phase
var turn_count: int
var player_party: Array[PokemonInstance]
var enemy_party: Array[PokemonInstance]
var player_active: PokemonInstance
var enemy_active: PokemonInstance
var field_effects: Dictionary  # 天气、场地等
var escape_attempts: int
```

### 3.2 PokemonSystem (怪物系统)

**职责**: 怪物数据管理、创建、进化、升级

**核心数据结构**:
```gdscript
class_name PokemonInstance
extends RefCounted

# 基础信息
var species_id: String
var nickname: String
var level: int
var experience: int

# 个体值 (0-31，创建时随机)
var ivs: Dictionary = {
    "hp": 0, "atk": 0, "def": 0, 
    "spa": 0, "spd": 0, "spe": 0
}

# 努力值 (0-255每项，最多510总和)
var evs: Dictionary = {
    "hp": 0, "atk": 0, "def": 0, 
    "spa": 0, "spd": 0, "spe": 0
}

# 当前状态
var current_hp: int
var status: StatusCondition
var moves: Array[MoveInstance]

# 性格
var nature: String  # 影响成长率

# 特性
var ability: String

# 携带物品
var held_item: String

func get_stat(stat_name: String) -> int:
    # 完整的能力值计算公式
    pass

func gain_exp(amount: int) -> bool:
    # 获得经验，返回是否升级
    pass

func can_evolve(method: String = "") -> String:
    # 检查是否可以进化，返回进化后的species_id或空
    pass
```

### 3.3 SaveLoadSystem (存档系统)

**职责**: 游戏数据的序列化与反序列化

**存档结构** (JSON格式):
```json
{
  "version": "2.0",
  "timestamp": "2026-02-18T21:58:51",
  "checksum": "sha256_hash",
  "data": {
    "player": {
      "name": "Player",
      "position": {"map_id": "map_town_01", "x": 10, "y": 12},
      "party": [...],
      "inventory": {...},
      "money": 3000,
      "playtime": 3600,
      "badges": ["badge_1", "badge_2"]
    },
    "world": {
      "flags": {"has_starter": true, ...},
      "defeated_trainers": ["trainer_001", ...],
      "visited_maps": ["map_town_01", ...],
      "completed_events": ["event_001", ...],
      "active_quests": [...],
      "completed_quests": [...]
    },
    "settings": {
      "text_speed": 1,
      "battle_animations": true,
      "sound_volume": 0.8
    }
  }
}
```

### 3.4 EventSystem (事件系统)

**职责**: 处理游戏中的剧情事件、NPC交互、地图触发

**事件类型**:
```gdscript
enum EventType {
    DIALOGUE,      # 对话
    GIVE_ITEM,     # 给予物品
    GIVE_POKEMON,  # 给予怪物
    BATTLE,        # 触发战斗
    SET_FLAG,      # 设置标志
    WARP,          # 传送
    MOVE_NPC,      # 移动NPC
    CHANGE_SPRITE, # 改变精灵
    PLAY_SOUND,    # 播放音效
    WAIT,          # 等待
    BRANCH,        # 条件分支
    QUEST_START,   # 开始任务
    QUEST_COMPLETE # 完成任务
}
```

---

## 4. 数据流设计

### 4.1 战斗流程数据流

```
┌─────────┐    start_battle()    ┌─────────────┐
│  Player │ ───────────────────> │ BattleEngine│
└─────────┘                      └─────────────┘
                                        │
                                        │ create BattleState
                                        ▼
                              ┌───────────────────┐
                              │   BattleState     │
                              │  - player_party   │
                              │  - enemy_party    │
                              └───────────────────┘
                                        │
                    ┌───────────────────┼───────────────────┐
                    ▼                   ▼                   ▼
            ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
            │ TurnManager  │   │ DamageCalc   │   │   BattleAI   │
            │              │   │              │   │              │
            │ 决定行动顺序  │   │ 计算伤害      │   │ 敌方决策      │
            └──────────────┘   └──────────────┘   └──────────────┘
                    │                   │                   │
                    └───────────────────┼───────────────────┘
                                        │
                                        ▼
                              ┌───────────────────┐
                              │  battle_ended     │
                              │  signal           │
                              └───────────────────┘
                                        │
                                        ▼
                              ┌───────────────────┐
                              │ SaveLoadSystem    │
                              │ (自动保存战斗结果) │
                              └───────────────────┘
```

### 4.2 世界探索数据流

```
┌─────────┐    移动输入     ┌─────────────┐
│  Input  │ ─────────────> │PlayerController
└─────────┘                └─────────────┘
                                  │
                                  │ stepped signal
                                  ▼
                           ┌──────────────┐
                           │EncounterSystem│
                           │ check_encounter│
                           └──────────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    ▼                           ▼
           ┌──────────────┐           ┌──────────────┐
           │  遭遇战斗     │           │   无遭遇     │
           │ start_battle │           │     -        │
           └──────────────┘           └──────────────┘
```

---

## 5. 接口契约

### 5.1 系统间接口

```gdscript
# Game (主控制器)
func change_state(new_state: GameState)
signal state_changed(new_state)

# BattleEngine
func start_wild_battle(encounter: EncounterData) -> void
func start_trainer_battle(trainer: TrainerData) -> void
func player_select_action(action: BattleAction) -> void
signal battle_started(battle_type)
signal battle_ended(result)

# PokemonSystem
func create_pokemon(species_id: String, level: int) -> PokemonInstance
func get_species_data(species_id: String) -> SpeciesData
func calculate_stats(pokemon: PokemonInstance) -> Dictionary

# SaveLoadSystem
func save_game(slot: int = 0) -> bool
func load_game(slot: int = 0) -> bool
func has_save(slot: int = 0) -> bool
func delete_save(slot: int = 0) -> bool

# EventSystem
func trigger_event(event_id: String) -> bool
func check_condition(condition: Dictionary) -> bool
func set_flag(flag_name: String, value: bool) -> void
func get_flag(flag_name: String) -> bool

# InventorySystem
func add_item(item_id: String, count: int = 1) -> bool
func remove_item(item_id: String, count: int = 1) -> bool
func has_item(item_id: String, count: int = 1) -> bool
func get_item_count(item_id: String) -> int
```

### 5.2 数据格式契约

**EncounterData**:
```gdscript
{
    "monster_id": String,
    "level": int,
    "iv_override": Dictionary,  # 可选
    "shiny": bool               # 可选
}
```

**BattleAction**:
```gdscript
{
    "type": String,  # "move", "item", "switch", "run"
    "target": int,   # 目标索引
    "data": Variant  # 根据类型不同：move_id/item_id/pokemon_index
}
```

---

## 6. 扩展性设计

### 6.1 模块化扩展

- **新属性类型**: 在 `ElementType` 枚举添加，在 `TYPE_CHART` 配置相克
- **新招式效果**: 实现 `MoveEffect` 接口，在 `EffectFactory` 注册
- **新事件类型**: 在 `EventType` 添加，在 `EventExecutor` 实现处理
- **新地图机制**: 继承 `MapFeature` 基类，在 `WorldSystem` 注册

### 6.2 配置化扩展

尽量通过 JSON 配置而非代码修改来实现内容扩展：

```
data/
  type_chart.json      # 属性相克表
  natures.json         # 性格配置
  abilities.json       # 特性配置
  growth_rates.json    # 经验曲线配置
```

---

## 7. 性能考虑

1. **对象池**: 战斗中的特效、UI元素使用对象池
2. **延迟加载**: 地图数据按需加载，非当前地图不驻内存
3. **资源缓存**: 图片、音频使用 LRU 缓存
4. **存档优化**: 大数组 (如地图探索状态) 使用位图压缩

---

## 8. 版本历史

| 版本 | 日期 | 说明 |
|------|------|------|
| 1.0 | 2026-02-17 | 初始架构 |
| 2.0 | 2026-02-18 | 重构设计，模块化分层 |

---

**注**: 本文档是顶层设计，具体实现细节见各模块的详细设计文档。
