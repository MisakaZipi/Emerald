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

### 2.1 已交付素材 ✅

| 类别 | 内容 | 路径 | 状态 |
|------|------|------|------|
| 瓦片集 | 主世界 overworld (16种瓦片) | assets/tilesets/overworld.png | ✅ |
| 瓦片集数据 | overworld 元数据 | data/tilesets/overworld.json | ✅ |
| 主角 | 男性主角精灵表 (4方向×3帧) | assets/characters/hero_male.png | ✅ |
| NPC | 妈妈 NPC 精灵 | assets/characters/npc_mom.png | ✅ |
| 怪物 | Sprouty 全套 (正/背/图标) | assets/monsters/m001_sprouty_*.png | ✅ |
| UI | 对话框皮肤 (9宫格+HP条) | assets/ui/windowskin.png | ✅ |
| UI | 物品图标集 (8种) | assets/ui/icons_items.png | ✅ |
| 地图 | 初始城镇 "绿叶镇" | data/maps/map_town_01.json | ✅ |
| NPC 数据 | NPC 定义 | data/npcs/npcs.json | ✅ |
| 对话 | 妈妈开场对话 | data/dialogue/town_intro.json | ✅ |
| 怪物数据 | 怪物定义 | data/monsters/monsters.json | ✅ |
| 招式数据 | 3种招式 | data/moves/moves.json | ✅ |
| 遭遇表 | 绿叶镇遭遇 | data/encounters/map_town_01.json | ✅ |
| 物品数据 | 4种物品 | data/items/items.json | ✅ |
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

### 2.2 待交付素材 📋

| 类别 | 内容 | 预计交付 |
|------|------|----------|
| 地图 | 1号道路 map_route_01 | TBD |
| NPC | 更多村民角色 | TBD |
| 怪物 | 第2-3只怪物 | TBD |
| BGM | 城镇主题音乐 | TBD |
| SFX | 基础音效 | TBD |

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
- [ ] 是否需要女性主角选项？
- [ ] 战斗系统是否需要怪物背面精灵动画？
- [ ] 地图切换时的过渡效果需求？

### 6.2 已知问题
- 当前音频系统尚未配置，需要架构 Agent 确认音频节点设置

---

*最后更新: 2026-02-18*
*素材 Agent: 负责素材创作与数据配置*
*架构 Agent: 负责系统实现与游戏逻辑*
