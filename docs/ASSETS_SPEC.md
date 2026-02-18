# Emerald 项目素材规范（v1）

本规范用于给其他 agent 产出素材与数据，确保可直接导入到 Godot 4.x 工程中使用。

## 1. 目标与约束
- 目标：复刻“绿宝石风格”的怪物收集 RPG，但素材必须原创、可商用或可分发。
- 约束：禁止使用宝可梦原作角色、名称、图像、音乐或剧情文本。
- 风格：16-bit 复古像素风，色彩饱和度中等偏高，轮廓清晰。

## 2. 全局规格
- 基础格子：`TILE_SIZE = 16` (16x16)
- 世界显示缩放：`SCALE = 2`（游戏最终显示为 32x32 像素的世界格）
- 推荐画面：以 3:2 比例为主（参考 240x160），实际运行可放大到 480x320 或 960x640。
- 坐标系统：地图用格子坐标；精灵用像素坐标；所有 JSON 中位置默认使用格子坐标。
- 命名规则：全部用 `snake_case`，ID 全局唯一。

## 3. 目录结构（约定）
```
assets/
  tilesets/
    overworld.png
    overworld.json
  characters/
    hero_male.png
    hero_female.png
    npc_villager_01.png
  monsters/
    m001_sprouty_front.png
    m001_sprouty_back.png
    m001_sprouty_icon.png
  ui/
    windowskin.png
    icons_items.png
    font.ttf
  audio/
    bgm/
      town_theme.ogg
    sfx/
      ui_confirm.wav
      battle_hit.wav
  portraits/
    npc_mom.png

data/
  maps/
    map_town_01.json
  tilesets/
    overworld.json
  npcs/
    npcs.json
  dialogue/
    town_intro.json
  monsters/
    monsters.json
  moves/
    moves.json
  items/
    items.json
  trainers/
    trainers.json
  encounters/
    map_town_01.json
  quests/
    quests.json
```

## 4. 地图与瓦片
### 4.1 Tileset 图片规范
- 文件：`assets/tilesets/<id>.png`
- 格式：PNG，透明背景
- 每格尺寸：16x16
- 建议一张 tileset 包含 8xN 或 16xN 的瓦片矩阵

### 4.2 Tileset 元数据（JSON）
路径：`data/tilesets/<id>.json`
```json
{
  "id": "overworld",
  "tile_size": 16,
  "image": "assets/tilesets/overworld.png",
  "tiles": [
    {"index": 0, "tags": ["ground", "walkable"]},
    {"index": 1, "tags": ["grass", "encounter"]},
    {"index": 2, "tags": ["wall", "blocked"]}
  ]
}
```
说明：`index` 为 tileset 中的瓦片索引（从 0 起），`tags` 用于碰撞/事件判断。

### 4.3 地图数据（JSON）
路径：`data/maps/<map_id>.json`
```json
{
  "id": "map_town_01",
  "size": [32, 24],
  "tileset": "overworld",
  "spawn": [4, 12],
  "layers": [
    {
      "name": "ground",
      "type": "tile",
      "data": [0,0,0,0,1,1,1,1, ...]
    },
    {
      "name": "decor",
      "type": "tile",
      "data": [ -1,-1,-1, ...]
    }
  ],
  "events": [
    {"id": "ev_npc_mom", "type": "npc", "pos": [8,10], "npc_id": "npc_mom"},
    {"id": "ev_battle_01", "type": "trigger", "pos": [12,14], "trigger": "battle", "once": true},
    {"id": "ev_sign_welcome", "type": "sign", "pos": [12,5], "text": "欢迎标语"}
  ],
  "exits": [
    {"to": "map_route_01", "from": [31,12], "to_pos": [0,12]}
  ]
}
```
说明：
- `data` 是一维数组，长度 = `width * height`，按行从左到右、从上到下。
- `-1` 表示空。
- `events` 用格子坐标。
- `spawn` 为进入地图的默认出生点。

## 5. 角色与 NPC
### 5.1 角色/NPC 精灵表
- 文件：`assets/characters/<id>.png`
- 格式：PNG，透明背景
- 建议布局：4 方向 x 3 帧（下/左/右/上），每帧 16x24 或 16x32
- 对齐方式：以脚底居中对齐

### 5.2 NPC 数据
路径：`data/npcs/npcs.json`
```json
[
  {
    "id": "npc_mom",
    "name": "Mom",
    "sprite": "assets/characters/npc_mom.png",
    "facing": "down",
    "dialogue": "dialogue_mom_intro"
  }
]
```

## 6. 对话与剧情
### 6.1 对话脚本
路径：`data/dialogue/<id>.json`
```json
{
  "id": "dialogue_mom_intro",
  "lines": [
    {"speaker": "Mom", "text": "早安！今天也要加油。"},
    {"speaker": "Mom", "text": "路上小心。"}
  ]
}
```
扩展字段（可选）：
- `portrait`: 头像路径
- `emote`: 情绪/表情标签
- `cmd`: 指令型事件（如给予物品、触发任务）

### 6.2 任务/剧情
路径：`data/quests/quests.json`
```json
[
  {
    "id": "quest_first_steps",
    "name": "第一次出发",
    "steps": [
      {"id": "talk_to_mom", "type": "talk", "target": "npc_mom"},
      {"id": "leave_town", "type": "enter_map", "target": "map_route_01"}
    ]
  }
]
```

## 7. 怪物与战斗
### 7.1 怪物图像
- `assets/monsters/<id>_front.png`：正面
- `assets/monsters/<id>_back.png`：背面
- `assets/monsters/<id>_icon.png`：图鉴/队伍小图标
- 推荐尺寸：正面/背面 64x64，icon 32x32

### 7.2 怪物数据
路径：`data/monsters/monsters.json`
```json
[
  {
    "id": "m001_sprouty",
    "name": "Sprouty",
    "types": ["grass"],
    "base_stats": {"hp": 45, "atk": 49, "def": 49, "spd": 45, "spa": 65, "spd2": 65},
    "growth": "medium",
    "moves": ["tackle", "leaf_burst"],
    "learnset": [
      {"level": 1, "move": "tackle"},
      {"level": 7, "move": "leaf_burst"}
    ],
    "evolution_rules": [
      {"type": "level", "level": 16, "to": "m002_blossom"}
    ],
    "evolves_to": "m002_blossom"
  }
]
```
说明：`spd2` 表示特防（为避免与速度 `spd` 重名）。

### 7.3 招式数据
路径：`data/moves/moves.json`
```json
[
  {
    "id": "tackle",
    "name": "Tackle",
    "type": "normal",
    "category": "physical",
    "power": 40,
    "accuracy": 100,
    "pp": 35,
    "priority": 0,
    "target": "enemy",
    "effect_script": "damage/basic"
  }
]
```
说明：
- `effect_script` 用于战斗效果脚本（如 `damage/basic`, `stat/lower_atk`, `status/poison`）。
- `priority` 为招式优先级（默认 0）。
- `target` 可为 `enemy` / `self` / `all_enemies`。

### 7.4 遭遇表
路径：`data/encounters/<map_id>.json`
```json
{
  "map_id": "map_route_01",
  "encounters": [
    {"monster_id": "m001_sprouty", "min_lv": 2, "max_lv": 4, "weight": 60},
    {"monster_id": "m003_embercub", "min_lv": 3, "max_lv": 5, "weight": 40}
  ],
  "note": "可选说明文本（例如安全区或低遭遇率说明）"
}
```

## 8. 物品与背包
路径：`data/items/items.json`
```json
[
  {
    "id": "potion",
    "name": "Potion",
    "type": "consumable",
    "desc": "恢复少量 HP。",
    "effects": [{"type": "heal_hp", "value": 20}]
  }
]
```
图标集：`assets/ui/icons_items.png`（网格尺寸 16x16）

## 9. UI 与字体
- `assets/ui/windowskin.png`：对话框/菜单皮肤
- `assets/ui/icons_items.png`：物品图标集
- 字体：`assets/ui/font.ttf`（优先像素风）

## 10. 战斗背景与特效
- `assets/battle/bg_grass.png`：草地战斗背景
- `assets/battle/bg_route.png`：道路战斗背景
- `assets/battle/fx_hit.png`：攻击特效占位（单帧 PNG）

## 11. 音频
- BGM：`assets/audio/bgm/*.ogg`
- SFX：`assets/audio/sfx/*.wav`
- 采样率建议：44.1kHz
- 循环 BGM 建议提供循环点信息（可在 JSON 标注）：
```json
{
  "id": "town_theme",
  "file": "assets/audio/bgm/town_theme.ogg",
  "loop_start": 0.0,
  "loop_end": 48.0
}
```

## 11. 合作交付要求（给素材 agent）
- 产出必须遵循目录结构与命名规则。
- 图像必须 PNG，带透明背景。
- JSON 必须 UTF-8 编码，数组/字段名与本规范保持一致。
- 任何新增类型/字段必须在交付说明中注明。

## 12. 示例最小交付包
- `assets/tilesets/overworld.png`
- `data/tilesets/overworld.json`
- `data/maps/map_town_01.json`
- `assets/characters/hero_male.png`
- `assets/characters/npc_mom.png`
- `data/npcs/npcs.json`
- `data/dialogue/town_intro.json`
- `assets/monsters/m001_sprouty_front.png`
- `assets/monsters/m001_sprouty_back.png`
- `assets/monsters/m001_sprouty_icon.png`
- `data/monsters/monsters.json`
- `data/moves/moves.json`
- `assets/ui/windowskin.png`
- `assets/audio/bgm/town_theme.ogg`

## 13. 变更记录
- 2026-02-17：新增 `spawn` 字段、对话 `portrait` 扩展说明、战斗背景/特效资源规范。
- 2026-02-18：战斗状态图标扩展至 12 个；可交互物件扩展并记录变体命名。
- 2026-02-18：招式改用 `effect_script`；怪物增加 `learnset` 与 `evolution_rules` 规范。

## 14. 素材缺口（待补清单）
详见：`docs/ASSETS_GAP_SPEC.md`
