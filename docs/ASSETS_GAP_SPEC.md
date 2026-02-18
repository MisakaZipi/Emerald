# Emerald 素材缺口规范（待补清单）

本文件列出当前系统实现仍缺的素材实体。每一项包含：名称、格式、尺寸、数量、用途说明、命名与路径要求。

## 1. 战斗相关素材（P0）

### 1.1 战斗 UI 皮肤
- **名称**: `battle_ui_skin.png`
- **路径**: `assets/ui/battle_ui_skin.png`
- **格式**: PNG（透明背景）
- **尺寸**: 256×256（可扩展，需遵循 16px 网格）
- **数量**: 1
- **说明**: 包含血条框、技能框、菜单框、选择框、提示框。用于替换当前纯文字战斗界面。

### 1.2 战斗状态图标
- **名称**: `status_icons.png`
- **路径**: `assets/ui/status_icons.png`
- **格式**: PNG
- **尺寸**: 16×16 单格，建议 12 列 × 1 行（192×16）
- **数量**: 12 个图标
- **图标列表**: `poison`, `paralysis`, `sleep`, `burn`, `freeze`, `confuse`, `flinch`, `fainted`, `toxic`, `bound`, `leech`, `protect`
- **说明**: 显示在战斗 UI 状态栏（扩展支持更多异常/状态）。

### 1.3 技能特效占位图
- **名称**: `fx_hit.png`, `fx_poison.png`, `fx_buff.png`
- **路径**: `assets/battle/fx_hit.png`, `assets/battle/fx_poison.png`, `assets/battle/fx_buff.png`
- **格式**: PNG（透明）
- **尺寸**: 64×64
- **数量**: 3
- **说明**: 简单单帧特效占位，用于命中/异常/增益动画。

### 1.4 战斗角色前后排 UI 小图
- **名称**: `battle_mon_frames.png`
- **路径**: `assets/ui/battle_mon_frames.png`
- **格式**: PNG（透明）
- **尺寸**: 128×64（4 个 64×32 框）
- **数量**: 1
- **说明**: 用于战斗中显示怪物头像/HP 的框。

---

## 2. 世界交互素材（P0）

### 2.1 可交互物件精灵
- **名称/数量**:
  - `obj_chest_closed.png` (1)
  - `obj_chest_gold_closed.png` (1)
  - `obj_chest_open.png` (1)
  - `obj_item_ball.png` (1)
  - `obj_item_ball_great.png` (1)
  - `obj_switch_off.png` (1)
  - `obj_switch_on.png` (1)
  - `obj_teleporter.png` (1)
  - `obj_hidden_door.png` (1)
- **路径**: `assets/objects/`
- **格式**: PNG（透明）
- **尺寸**: 16×16 或 16×24
- **说明**: 对应事件系统中的可拾取、开关、传送点。

### 2.2 地面拾取道具图标
- **名称**: `ground_item_icons.png`
- **路径**: `assets/objects/ground_item_icons.png`
- **格式**: PNG
- **尺寸**: 16×16 单格，建议 8 列 × 1 行（128×16）
- **数量**: 8
- **说明**: 物品球/地面拾取的视觉变化。

---

## 3. 事件与剧情素材（P1）

### 3.1 主要 NPC 头像
- **名称/数量**:
  - `portrait_professor.png` (1)
  - `portrait_rival.png` (1)
  - `portrait_shopkeeper.png` (已有可复用)
  - `portrait_nurse.png` (已有可复用)
- **路径**: `assets/portraits/`
- **格式**: PNG（透明背景）
- **尺寸**: 96×96（正方形）
- **说明**: 对话框左侧显示。

### 3.2 训练师立绘（可选）
- **名称/数量**:
  - `trainer_rival.png` (1)
  - `trainer_green.png` (1)
- **路径**: `assets/trainers/`
- **格式**: PNG（透明）
- **尺寸**: 96×128
- **说明**: 战斗开场展示。

---

## 4. 地图素材缺口（P1）

### 4.1 室内瓦片补齐
- **名称**: `overworld.png` 追加瓦片
- **路径**: `assets/tilesets/overworld.png`
- **数量**: 至少 16 个新增瓦片
- **说明**: 室内的墙角、门框、楼梯、治疗机、商店柜台需要完整组合。
- **标签**: 按需标注 `blocked`, `walkable`, `door`, `interactable`

### 4.2 过场装饰
- **名称**: `decor_set.png`
- **路径**: `assets/tilesets/decor_set.png`
- **格式**: PNG（透明）
- **尺寸**: 256×256（16×16 网格）
- **数量**: 1
- **说明**: 路灯、花坛、石柱、桥、木桶等装饰。

---

## 5. 音频（P1）

### 5.1 BGM
- **文件**:
  - `battle_theme.ogg`
  - `victory_theme.ogg`
  - `route_theme.ogg`
- **路径**: `assets/audio/bgm/`
- **格式**: OGG
- **长度**: 30-90 秒（可循环）

### 5.2 SFX
- **文件**:
  - `sfx_step_grass.wav`
  - `sfx_open_door.wav`
  - `sfx_menu_confirm.wav`
  - `sfx_menu_cancel.wav`
  - `sfx_capture.wav`
- **路径**: `assets/audio/sfx/`
- **格式**: WAV

---

## 6. 角色与怪物（P2）

### 6.1 女主角精灵
- **名称**: `hero_female.png`
- **路径**: `assets/characters/hero_female.png`
- **格式**: PNG
- **尺寸**: 48×96（16×24 单帧）
- **说明**: 与男主角相同规格。

### 6.2 怪物进化形态
- **数量**: 至少 4 只
- **格式**: front/back/icon 各 1
- **尺寸**: 64×64（front/back），32×32（icon）
- **说明**: 用于成长系统与进化。

---

## 7. 数据补充（P0）

### 7.1 训练师战配置
- **文件**: `data/trainers/trainers.json`
- **格式**: JSON
- **说明**: 包含训练师 id、队伍怪物、等级、战斗对白。

### 7.2 事件脚本
- **文件**: `data/events/*.json`
- **格式**: JSON
- **说明**: 剧情事件脚本（给道具/触发战斗/设置 flag）。

### 7.3 怪物物种补全字段（必需）
- **文件**: `data/monsters/monsters.json`
- **格式**: JSON
- **新增字段**:
  - `learnset`: 例如 `[{ "level": 1, "move": "tackle" }, { "level": 7, "move": "leaf_burst" }]`
  - `evolution_rules`: 例如 `[{ "type": "level", "level": 16, "to": "m002_blossom" }]`
- **说明**: 用于升级学招与进化系统。

### 7.4 招式效果脚本（必需）
- **文件**: `data/moves/moves.json`
- **格式**: JSON
- **新增字段**:
  - `effect_script`: 例如 `damage/basic`、`stat/lower_atk`、`status/poison`
  - `priority`: 招式优先级（默认 0）
  - `target`: `enemy` / `self` / `all_enemies`
- **说明**: 战斗系统使用 `effect_script` 绑定具体效果逻辑。

---

## 交付规范
- 所有图像 PNG 透明背景
- 所有 JSON UTF-8
- 命名必须 snake_case
- 资源路径必须与此清单一致
