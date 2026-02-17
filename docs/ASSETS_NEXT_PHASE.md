# Emerald 素材扩展需求（下一阶段）

本清单用于素材 agent 下一轮交付，目标是支撑地图切换、剧情推进、战斗扩展与 UI 完整化。

## P0（立即需要）

### 1) 地图扩展
- `data/maps/map_route_01.json`（通往城镇的道路）
- `data/maps/map_house_01.json`（主角家室内）
- 每张地图需要完整 `exits`（城镇 ↔ 道路 ↔ 室内）
- 每张地图提供 `spawn`（进入点）

### 2) 瓦片扩展（Overworld Tileset V2）
在 `assets/tilesets/overworld.png` 增加：
- 室内地板/墙/门/家具（桌椅、床、书架）
- 道路细节（路标、花坛、围栏拐角）
- 水边缘过渡瓦片

同步更新 `data/tilesets/overworld.json`：
- 新增瓦片的 `tags`（`walkable`/`blocked`/`door`/`interactable`）

### 3) NPC 角色扩展
- `assets/characters/npc_villager_01.png`
- `assets/characters/npc_villager_02.png`
- `assets/characters/npc_shopkeeper.png`

规格：4 方向 × 3 帧（16×24 单帧），透明 PNG。

### 4) 对话扩展（主线推进）
- `data/dialogue/route_01_intro.json`
- `data/dialogue/house_mom_followup.json`
- `data/dialogue/villager_hint.json`

每条 3-6 行即可。

### 5) 物品与 UI
- `assets/ui/icons_items.png` 追加 8-12 个新图标
- `data/items/items.json` 增加 6-10 个基础道具（回复、捕捉、剧情道具）

---

## P1（战斗扩展基础）

### 1) 怪物扩展
- 至少 5 只怪物（草/火/水/一般/虫）
- 每只提供：`front` / `back` / `icon`
- `data/monsters/monsters.json` 补充配置
- 每只 1-3 招式，至少 1 个状态变化技能

### 2) 战斗背景
- `assets/battle/bg_grass.png`
- `assets/battle/bg_route.png`

尺寸建议 240×160 或 480×320。

### 3) 招式特效占位
- 简单攻击闪光效果（单帧 PNG 即可）

---

## P2（剧情与体验增强）

### 1) 头像
- `assets/portraits/npc_mom.png`
- `assets/portraits/npc_villager_01.png`

### 2) 音频
- `assets/audio/bgm/town_theme.ogg`
- `assets/audio/sfx/ui_confirm.wav`
- `assets/audio/sfx/step_grass.wav`

---

## 规范补充建议
- 地图新增字段：`"spawn": [x, y]`
- 对话可选字段：`"portrait": "assets/portraits/xxx.png"`
- Tileset 新增 `tags`: `door`、`interactable`、`encounter`

