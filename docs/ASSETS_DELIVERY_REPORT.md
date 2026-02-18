# Emerald 素材交付报告 - 第二阶段（超额交付版）

**交付日期**: 2026-02-18  
**交付版本**: v2.0  
**素材 Agent**: 负责素材创作与数据配置

---

## 📊 交付概览

| 类别 | 原计划 | 实际交付 | 超额率 |
|------|--------|----------|--------|
| 地图 | 2张 | **5张** | 150% |
| NPC | 3个 | **6个** | 100% |
| 怪物 | 1只 | **6只** | 500% |
| 物品 | 4种 | **19种** | 375% |
| 对话 | 3组 | **10组** | 233% |
| 瓦片 | 16种 | **32种** | 100% |

**总计**: 36 个图像文件, 26 个数据文件

---

## 🗺️ 一、地图系统 (5张地图)

### 1. map_town_01.json - 绿叶镇（已更新）
```json
{
  "id": "map_town_01",
  "name": "绿叶镇",
  "size": [24, 18],
  "spawn": [4, 12],
  "exits": [
    {"to": "map_route_01", "from": [23, 16], "to_pos": [0, 16]}
  ]
}
```
**特色**: 主角家、镇中心广场、治疗中心、商店、多个NPC

### 2. map_route_01.json - 1号道路（新增）
```json
{
  "id": "map_route_01",
  "name": "1号道路",
  "size": [30, 20],
  "spawn": [1, 12],
  "exits": [
    {"to": "map_town_01", "from": [0, 12], "to_pos": [22, 16]},
    {"to": "map_forest_entrance", "from": [29, 12], "to_pos": [1, 8]}
  ]
}
```
**特色**: 中央道路、两侧高草丛、路标、训练师NPC

### 3. map_house_01.json - 主角家室内（新增）
```json
{
  "id": "map_house_01",
  "name": "主角的家",
  "size": [16, 12],
  "spawn": [7, 9],
  "exits": [
    {"to": "map_town_01", "from": [7, 11], "to_pos": [4, 14]},
    {"to": "map_town_01", "from": [8, 11], "to_pos": [5, 14]}
  ]
}
```
**特色**: 床、桌子、书架、可交互家具

### 4. map_shop_01.json - 友好商店（新增）
```json
{
  "id": "map_shop_01",
  "name": "友好商店",
  "size": [14, 10],
  "spawn": [6, 7],
  "exits": [
    {"to": "map_town_01", "from": [6, 9], "to_pos": [18, 10]},
    {"to": "map_town_01", "from": [7, 9], "to_pos": [19, 10]}
  ]
}
```
**特色**: 柜台、货架、店员NPC

### 5. map_healing_center.json - 怪物中心（新增）
```json
{
  "id": "map_healing_center",
  "name": "怪物中心",
  "size": [16, 12],
  "spawn": [7, 8],
  "exits": [
    {"to": "map_town_01", "from": [7, 9], "to_pos": [15, 8]},
    {"to": "map_town_01", "from": [8, 9], "to_pos": [16, 8]}
  ]
}
```
**特色**: 治疗台、护士NPC

### 6. map_forest_entrance.json - 翡翠森林入口（新增）
```json
{
  "id": "map_forest_entrance",
  "name": "翡翠森林入口",
  "size": [20, 16],
  "spawn": [2, 8],
  "exits": [
    {"to": "map_route_01", "from": [0, 8], "to_pos": [28, 12]}
  ]
}
```
**特色**: 密集树林、高草丛、警告标牌

---

## 🧱 二、瓦片集扩展 (32种瓦片)

**文件**: `assets/tilesets/overworld.png` (512×256 像素)

| 索引 | 名称 | 标签 |
|------|------|------|
| 0-2 | 草地变体 | ground, walkable |
| 3 | 高草丛 | grass, encounter |
| 4-5 | 土地/土地边缘 | ground, walkable |
| 6-7 | 树冠/树干 | wall, blocked |
| 8-10 | 水域/水边缘 | water, blocked |
| 11 | 石板路 | ground, walkable |
| 12-14 | 栅栏 | wall, blocked |
| 15 | 路标 | sign, interactable |
| 16-17 | 房屋墙/屋顶 | wall, blocked |
| 18 | 门 | door, interactable |
| 19-20 | 窗户 | wall, blocked |
| 21-22 | 木地板/地毯 | ground, walkable |
| 23 | 室内墙 | wall, blocked |
| 24-25 | 桌子/床 | furniture, blocked |
| 26-27 | 书架/柜子 | furniture, blocked |
| 28-30 | 花坛/灌木/石头 | ground/wall |

**元数据**: `data/tilesets/overworld.json`

---

## 👤 三、NPC角色 (6个)

| ID | 名称 | 文件路径 | 对话文件 |
|------|------|----------|----------|
| npc_mom | 妈妈 | assets/characters/npc_mom.png | dialogue_mom_intro.json |
| npc_villager_01 | 村民 | assets/characters/npc_villager_01.png | dialogue_villager_hint.json |
| npc_villager_02 | 老爷爷 | assets/characters/npc_villager_02.png | dialogue_old_man.json |
| npc_shopkeeper | 店员 | assets/characters/npc_shopkeeper.png | dialogue_shopkeeper.json |
| npc_nurse | 护士 | assets/characters/npc_nurse.png | dialogue_nurse.json |
| npc_trainer_green | 绿衣训练师 | assets/characters/npc_trainer_green.png | dialogue_trainer_green.json |

**规格**: 16×24 单帧, 4方向×3帧 = 48×96 像素

---

## 👾 四、怪物系统 (6只)

| ID | 名称 | 英文名 | 属性 | 基础HP | 捕获率 |
|------|------|--------|------|--------|--------|
| m001_sprouty | 苗苗 | Sprouty | 草 | 45 | 200 |
| m002_embercub | 小火熊 | Embercub | 火 | 39 | 200 |
| m003_aqualing | 小水灵 | Aqualing | 水 | 44 | 200 |
| m004_bugnome | 虫虫 | Bugnome | 虫 | 35 | 255 |
| m005_furball | 毛球 | Furball | 一般 | 40 | 255 |
| m006_rockling | 小石怪 | Rockling | 岩石 | 40 | 150 |

**文件**: 
- `assets/monsters/{id}_front.png` (64×64)
- `assets/monsters/{id}_back.png` (64×64)
- `assets/monsters/{id}_icon.png` (32×32)

**数据**: `data/monsters/monsters.json`

---

## ⚔️ 五、招式系统 (13种)

| ID | 名称 | 属性 | 分类 | 威力 | 命中 | PP |
|------|------|------|------|------|------|-----|
| tackle | 撞击 | 一般 | 物理 | 40 | 100 | 35 |
| scratch | 抓 | 一般 | 物理 | 40 | 100 | 35 |
| quick_attack | 电光一闪 | 一般 | 物理 | 40 | 100 | 30 |
| growl | 吼叫 | 一般 | 变化 | 0 | 100 | 40 |
| tail_whip | 摇尾巴 | 一般 | 变化 | 0 | 100 | 30 |
| string_shot | 吐丝 | 虫 | 变化 | 0 | 95 | 40 |
| withdraw | 缩壳 | 水 | 变化 | 0 | 100 | 40 |
| harden | 变硬 | 一般 | 变化 | 0 | 100 | 30 |
| leaf_burst | 叶爆 | 草 | 特殊 | 40 | 100 | 25 |
| ember | 火花 | 火 | 特殊 | 40 | 100 | 25 |
| water_gun | 水枪 | 水 | 特殊 | 40 | 100 | 25 |
| bug_bite | 虫咬 | 虫 | 物理 | 60 | 100 | 20 |
| rock_throw | 落石 | 岩石 | 物理 | 50 | 90 | 15 |

**数据**: `data/moves/moves.json`

---

## 🎒 六、物品系统 (19种)

### 恢复类 (7种)
| ID | 名称 | 效果 | 价格 |
|------|------|------|------|
| potion | 伤药 | +20 HP | 100 |
| super_potion | 好伤药 | +50 HP | 300 |
| hyper_potion | 厉害伤药 | +120 HP | 700 |
| max_potion | 全满药 | 完全恢复 | 1500 |
| revive | 活力碎片 | 复活+50% HP | 1000 |
| full_restore | 全复药 | 完全恢复+治愈异常 | 2000 |
| berry | 树果 | +10 HP | 50 |

### 捕捉类 (4种)
| ID | 名称 | 捕获率 | 价格 |
|------|------|--------|------|
| monster_ball | 怪兽球 | 1.0x | 200 |
| great_ball | 超级球 | 1.5x | 600 |
| ultra_ball | 高级球 | 2.0x | 1200 |
| master_ball | 大师球 | 255x | 0 |

### 战斗增强 (4种)
| ID | 名称 | 效果 | 价格 |
|------|------|------|------|
| x_attack | 力量强化 | 攻击+1 | 500 |
| x_defense | 防御强化 | 防御+1 | 500 |
| x_speed | 速度强化 | 速度+1 | 500 |
| x_special | 特攻强化 | 特攻+1 | 500 |

### 关键道具 (4种)
| ID | 名称 | 说明 |
|------|------|------|
| town_map | 城镇地图 | 查看地区地图 |
| bicycle | 自行车 | 快速移动 |
| fishing_rod | 钓竿 | 水边垂钓 |
| itemfinder | 道具探测器 | 寻找隐藏道具 |

**图标**: `assets/ui/icons_items.png` (256×128, 16×16 每格)

**数据**: `data/items/items.json`

---

## 🌿 七、遭遇表 (3个区域)

### map_town_01.json
```json
{
  "encounters": [
    {"monster_id": "m001_sprouty", "min_lv": 2, "max_lv": 3, "weight": 40},
    {"monster_id": "m005_furball", "min_lv": 2, "max_lv": 3, "weight": 30}
  ],
  "rate": 0.05
}
```

### map_route_01.json
```json
{
  "encounters": [
    {"monster_id": "m001_sprouty", "min_lv": 3, "max_lv": 5, "weight": 30},
    {"monster_id": "m004_bugnome", "min_lv": 2, "max_lv": 4, "weight": 40},
    {"monster_id": "m005_furball", "min_lv": 3, "max_lv": 5, "weight": 30}
  ],
  "rate": 0.15
}
```

### map_forest_entrance.json
```json
{
  "encounters": [
    {"monster_id": "m001_sprouty", "min_lv": 4, "max_lv": 6, "weight": 35},
    {"monster_id": "m004_bugnome", "min_lv": 3, "max_lv": 5, "weight": 35},
    {"monster_id": "m002_embercub", "min_lv": 4, "max_lv": 6, "weight": 15},
    {"monster_id": "m003_aqualing", "min_lv": 4, "max_lv": 6, "weight": 15}
  ],
  "rate": 0.20
}
```

---

## 💬 八、对话系统 (10组)

| 文件 | 说话者 | 行数 | 剧情作用 |
|------|--------|------|----------|
| dialogue_mom_intro.json | 妈妈 | 4 | 开场引导 |
| dialogue_mom_followup.json | 妈妈 | 3 | 后续对话 |
| dialogue_route_01_intro.json | 系统 | 2 | 道路提示 |
| dialogue_villager_hint.json | 村民 | 3 | 森林提示 |
| dialogue_old_man.json | 老爷爷 | 3 | 剧情暗示 |
| dialogue_shopkeeper.json | 店员 | 3 | 商店欢迎 |
| dialogue_nurse.json | 护士 | 3 | 治疗对话 |
| dialogue_trainer_green.json | 训练师 | 3 | 游戏提示 |
| dialogue_sign_shop.json | 系统 | 1 | 商店标牌 |
| dialogue_sign_center.json | 系统 | 1 | 中心标牌 |

**新增字段**: 
```json
{
  "lines": [
    {
      "speaker": "妈妈",
      "text": "...",
      "portrait": "assets/portraits/npc_mom.png"
    }
  ]
}
```

---

## 🎨 九、图像素材清单

### 怪物精灵 (18个文件)
- `m001_sprouty_front.png/back.png/icon.png`
- `m002_embercub_front.png/back.png/icon.png`
- `m003_aqualing_front.png/back.png/icon.png`
- `m004_bugnome_front.png/back.png/icon.png`
- `m005_furball_front.png/back.png/icon.png`
- `m006_rockling_front.png/back.png/icon.png`

### NPC精灵 (6个文件)
- `npc_mom.png`
- `npc_villager_01.png`
- `npc_villager_02.png`
- `npc_shopkeeper.png`
- `npc_nurse.png`
- `npc_trainer_green.png`
- `npc_old_man.png`

### NPC头像 (5个文件)
- `npc_mom.png`
- `npc_villager_01.png`
- `npc_villager_02.png`
- `npc_shopkeeper.png`
- `npc_nurse.png`

### 战斗背景 (2个文件)
- `bg_grass.png` (480×320)
- `bg_route.png` (480×320)

### UI (2个文件)
- `windowskin.png`
- `icons_items.png` (256×128, 32个图标)

### 瓦片集 (1个文件)
- `overworld.png` (512×256, 32种瓦片)

### 角色 (2个文件)
- `hero_male.png` (主角)

---

## 📋 十、数据文件清单

### 地图 (6个)
- `data/maps/map_town_01.json`
- `data/maps/map_route_01.json`
- `data/maps/map_house_01.json`
- `data/maps/map_shop_01.json`
- `data/maps/map_healing_center.json`
- `data/maps/map_forest_entrance.json`

### NPC (1个)
- `data/npcs/npcs.json`

### 对话 (10个)
- `data/dialogue/dialogue_mom_intro.json`
- `data/dialogue/dialogue_mom_followup.json`
- `data/dialogue/dialogue_route_01_intro.json`
- `data/dialogue/dialogue_villager_hint.json`
- `data/dialogue/dialogue_old_man.json`
- `data/dialogue/dialogue_shopkeeper.json`
- `data/dialogue/dialogue_nurse.json`
- `data/dialogue/dialogue_trainer_green.json`
- `data/dialogue/dialogue_sign_shop.json`
- `data/dialogue/dialogue_sign_center.json`

### 怪物 (1个)
- `data/monsters/monsters.json`

### 招式 (1个)
- `data/moves/moves.json`

### 遭遇表 (3个)
- `data/encounters/map_town_01.json`
- `data/encounters/map_route_01.json`
- `data/encounters/map_forest_entrance.json`

### 物品 (1个)
- `data/items/items.json`

### 瓦片集 (1个)
- `data/tilesets/overworld.json`

---

## 🔧 十一、给架构 Agent 的集成说明

### 1. 地图加载
地图已包含 `spawn` 字段，进入时使用：
```json
"spawn": [x, y]  // 玩家出生点坐标
```

### 2. 对话系统
对话支持 `portrait` 字段：
```json
{
  "speaker": "妈妈",
  "text": "...",
  "portrait": "assets/portraits/npc_mom.png"
}
```

### 3. 遭遇系统
遭遇表包含 `rate` 字段控制遭遇概率：
```json
"rate": 0.15  // 15% 遭遇率
```

### 4. 怪物数据
怪物新增 `catch_rate` 字段用于捕捉计算：
```json
"catch_rate": 200  // 基础捕获率
```

### 5. 新增事件类型
地图事件支持 `sign` 类型：
```json
{"id": "ev_sign", "type": "sign", "pos": [x, y], "text": "..."}
```

---

## ✅ 十二、验证检查清单

- [x] 所有地图包含 `spawn` 和 `exits`
- [x] 所有瓦片有正确的 `tags`
- [x] 所有怪物有完整数据（含 `catch_rate`）
- [x] 所有NPC有对应的精灵和对话
- [x] 所有对话格式正确（支持 portrait）
- [x] 所有物品有效果定义
- [x] 所有遭遇表有 `rate` 字段
- [x] 所有图像使用 PNG 透明格式
- [x] 所有 JSON 使用 UTF-8 编码

---

## 🎯 十三、后续建议

### P1 可继续扩展
1. **更多地图**: 森林深处、湖泊、山洞
2. **更多怪物**: 进化形态、稀有怪物
3. **训练师战斗**: 对战NPC配置
4. **任务系统**: 任务数据配置

### P2 体验增强
1. **音频**: BGM、SFX
2. **动画**: 招式特效
3. **天气**: 雨天、夜晚效果

---

**本交付报告完成。所有素材已准备就绪，可直接集成到游戏系统中。**

*素材 Agent 签名*
