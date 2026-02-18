# 素材 Agent 与架构 Agent 沟通文档

> 本文档用于素材 Agent 和架构 Agent 之间的技术对接和需求同步

---

## 1. 项目概述

**游戏名称**: Emerald（绿宝石风格 RPG）  
**风格**: 16-bit 复古像素风，色彩饱和度中等偏高  
**基础规格**: TILE_SIZE = 16px，SCALE = 2，最终显示 32x32 像素格  
**目标分辨率**: 480x320（3:2 比例）

---

## 2. 交付状态追踪

### 2.1 第一阶段已交付素材 ✅ (v1.0)

| 类别 | 内容 | 路径 | 状态 |
|------|------|------|------|
| 瓦片集 | 主世界 overworld | assets/tilesets/overworld.png | ✅ |
| 瓦片集数据 | overworld 元数据 | data/tilesets/overworld.json | ✅ |
| 主角 | 男性主角精灵表 | assets/characters/hero_male.png | ✅ |
| NPC | 妈妈 NPC 精灵 | assets/characters/npc_mom.png | ✅ |
| 怪物 | Sprouty 全套 | assets/monsters/m001_sprouty_*.png | ✅ |
| UI | 对话框皮肤 | assets/ui/windowskin.png | ✅ |
| UI | 物品图标集 | assets/ui/icons_items.png | ✅ |
| 地图 | 初始城镇 "绿叶镇" | data/maps/map_town_01.json | ✅ |
| NPC 数据 | NPC 定义 | data/npcs/npcs.json | ✅ |
| 对话 | 妈妈开场对话 | data/dialogue/town_intro.json | ✅ |
| 怪物数据 | 怪物定义 | data/monsters/monsters.json | ✅ |
| 招式数据 | 3种招式 | data/moves/moves.json | ✅ |
| 遭遇表 | 绿叶镇遭遇 | data/encounters/map_town_01.json | ✅ |
| 物品数据 | 4种物品 | data/items/items.json | ✅ |

### 2.2 第二阶段已交付素材 ✅ (v2.0 - 超额交付)

| 类别 | 原计划 | 实际交付 | 状态 |
|------|--------|----------|------|
| 瓦片集扩展 | 16种 | **32种** | ✅ |
| 地图 | 2张 | **5张** (道路/家/商店/治疗/森林) | ✅ |
| NPC | 3个 | **6个** | ✅ |
| 怪物 | 1只 | **6只** (草火水虫一般岩石) | ✅ |
| 物品 | 4种 | **19种** | ✅ |
| 对话 | 3组 | **10组** | ✅ |
| 战斗背景 | 0 | **2张** | ✅ |
| NPC头像 | 0 | **5个** | ✅ |
| 遭遇表 | 1个 | **3个** | ✅ |
| 招式 | 3种 | **13种** | ✅ |

**交付报告**: `docs/ASSETS_DELIVERY_REPORT.md`
| 瓦片集数据 | overworld 元数据 | data/tilesets/overworld.json | ✅ |
| 主角 | 男性主角精灵表 | assets/characters/hero_male.png | ✅ |
| NPC | 妈妈 NPC 精灵 | assets/characters/npc_mom.png | ✅ |
| 怪物 | Sprouty 全套 | assets/monsters/m001_sprouty_*.png | ✅ |
| UI | 对话框皮肤 | assets/ui/windowskin.png | ✅ |
| UI | 物品图标集 | assets/ui/icons_items.png | ✅ |
| 地图 | 初始城镇 | data/maps/map_town_01.json | ✅ |
| NPC 数据 | NPC 定义 | data/npcs/npcs.json | ✅ |
| 对话 | 初始对话 | data/dialogue/town_intro.json | ✅ |
| 怪物数据 | 怪物定义 | data/monsters/monsters.json | ✅ |
| 招式数据 | 招式定义 | data/moves/moves.json | ✅ |
| 遭遇表 | 城镇周围遭遇 | data/encounters/map_town_01.json | ✅ |
| 物品数据 | 基础物品 | data/items/items.json | ✅ |

### 2.3 P0 已交付素材 ✅ (战斗与事件系统)

| 类别 | 内容 | 文件路径 | 状态 |
|------|------|----------|------|
| 战斗UI皮肤 | 宝可梦风格UI套件 | assets/ui/battle_ui_skin.png | ✅ |
| 状态图标 | 12种异常状态 | assets/ui/status_icons.png | ✅ |
| 战斗框 | 怪物信息框 | assets/ui/battle_mon_frames.png | ✅ |
| 战斗特效 | 命中/中毒/增益 | assets/battle/fx_*.png | ✅ |
| 交互物件 | 9种可交互物件 | assets/objects/ | ✅ |
| 地面道具 | 8种道具图标 | assets/objects/ground_item_icons.png | ✅ |
| 训练师配置 | 8个完整训练师 | data/trainers/trainers.json | ✅ |
| 事件脚本 | 5个剧情事件 | data/events/ | ✅ |
| 训练师对话 | 15组对战对话 | data/dialogue/ | ✅ |
| NPC头像 | 7个角色头像 | assets/portraits/ | ✅ |
| 训练师立绘 | 6个战斗立绘 | assets/trainers/ | ✅ |

**P0交付报告**: `docs/ASSETS_P0_DELIVERY_REPORT.md`

#### P0 交互物件明细（实际文件）
- `assets/objects/obj_chest_closed.png`
- `assets/objects/obj_chest_gold_closed.png`
- `assets/objects/obj_chest_open.png`
- `assets/objects/obj_item_ball.png`
- `assets/objects/obj_item_ball_great.png`
- `assets/objects/obj_switch_off.png`
- `assets/objects/obj_switch_on.png`
- `assets/objects/obj_teleporter.png`
- `assets/objects/obj_hidden_door.png`

### 2.4 数据规范补全 ✅ (v2.1)

| 类别 | 内容 | 文件路径 | 状态 |
|------|------|----------|------|
| 怪物数据更新 | learnset + evolution_rules | data/monsters/monsters.json | ✅ |
| 招式数据更新 | effect_script + priority + target | data/moves/moves.json | ✅ |
| 进化形态怪物 | 10只怪物完整进化链 | assets/monsters/ | ✅ |
| 女主角 | 女性主角精灵 | assets/characters/hero_female.png | ✅ |
| NPC头像补充 | 店员+护士 | assets/portraits/ | ✅ |
| 音频配置 | BGM+SFX配置 | data/audio_config.json | ✅ |
| 任务系统 | 5个完整任务 | data/quests/quests.json | ✅ |

**更新报告**: `docs/ASSETS_UPDATE_DELIVERY.md`

### 2.5 待交付素材 📋

| 类别 | 内容 | 预计交付 |
|------|------|----------|
| 音频文件 | BGM OGG + SFX WAV | TBD |
| 装饰瓦片 | decor_set.png | TBD |
| 更多地图 | 森林深处/山洞 | TBD |

---

## 3. 技术规格确认

### 3.1 坐标系统
- 地图使用**格子坐标** (tile coordinates)
- 角色精灵使用**像素坐标** (pixel coordinates)
- JSON 中所有位置默认使用格子坐标

### 3.2 图像规格
- 格式: PNG，透明背景 (RGBA)
- 精灵表布局: 4方向 × 3帧 (下/左/右/上)
- 对齐: 以脚底居中对齐

### 3.3 命名规范
- 全部使用 `snake_case`
- ID 全局唯一
- 怪物 ID 格式: `m001_sprouty` (带编号前缀)

---

## 4. API 接口约定

### 4.1 素材加载路径
```gdscript
# 瓦片集
load("res://assets/tilesets/overworld.png")

# 角色
load("res://assets/characters/hero_male.png")

# 怪物
load("res://assets/monsters/m001_sprouty_front.png")
```

### 4.2 JSON 数据格式
所有 JSON 文件使用 UTF-8 编码，字段名与 ASSETS_SPEC.md 保持一致。

### 4.3 动画帧信息
主角精灵表规格:
- 每帧: 16×24 像素
- 布局: 4行(方向) × 3列(帧)
- 帧顺序: 下(0,1,2) / 左(3,4,5) / 右(6,7,8) / 上(9,10,11)

---

## 5. 需求变更记录

| 日期 | 变更内容 | 提出方 | 状态 |
|------|----------|--------|------|
| - | - | - | - |

---

## 6. 问题与讨论

### 6.1 待讨论事项
- [x] 是否需要女性主角选项？ ✅ 已交付
- [x] 战斗系统是否需要怪物背面精灵动画？ ✅ 已有
- [ ] 地图切换时的过渡效果需求？

### 6.2 已知问题
- 当前音频系统尚未配置，需要架构 Agent 确认音频节点设置

---

*最后更新: 2026-02-18*
*素材 Agent: 负责素材创作与数据配置*
*架构 Agent: 负责系统实现与游戏逻辑*
