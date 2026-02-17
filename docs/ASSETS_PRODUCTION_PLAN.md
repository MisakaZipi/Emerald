# Emerald 素材生产计划

## 1. 生产方式

### 1.1 图像素材
使用 **Python + Pillow** 程序化生成像素画：
- 优势：风格统一、可快速迭代、颜色可控
- 方法：绘制基础几何形状 + 像素级调色 + 添加阴影高光
- 输出：PNG 格式，透明背景

### 1.2 数据文件
使用 **Python 字典 + json 模块** 生成：
- 确保字段名符合 ASSETS_SPEC.md 规范
- 包含完整的游戏数据配置

### 1.3 音频（第一阶段占位）
第一阶段暂不生成音频文件，用注释标注音频需求

---

## 2. 第一阶段交付清单（最小可运行包）

### 2.1 瓦片集 (Tileset)

**文件**: `assets/tilesets/overworld.png` (256×128 像素)

| 瓦片索引 | 内容 | 用途 | 标签 |
|----------|------|------|------|
| 0 | 草地 A | 基础地面 | ground, walkable |
| 1 | 草地 B (变种) | 地面变化 | ground, walkable |
| 2 | 草地 C (花朵) | 装饰地面 | ground, walkable |
| 3 | 高草丛 | 遭遇触发 | grass, encounter |
| 4 | 土地路径 | 道路 | ground, walkable |
| 5 | 土地路径(边缘) | 道路过渡 | ground, walkable |
| 6 | 树木顶部 | 障碍物 | wall, blocked |
| 7 | 树木底部 | 障碍物 | wall, blocked |
| 8 | 水域 | 障碍/冲浪 | water, blocked |
| 9 | 木栅栏水平 | 边界 | wall, blocked |
| 10 | 木栅栏垂直 | 边界 | wall, blocked |
| 11 | 房子墙面 | 建筑 | wall, blocked |
| 12 | 房子屋顶 | 建筑 | wall, blocked |
| 13 | 门 | 入口 | door |
| 14 | 石板路 | 城镇道路 | ground, walkable |
| 15 | 招牌 | 可交互 | sign, interactable |

### 2.2 主角精灵

**文件**: `assets/characters/hero_male.png` (48×96 像素)

规格:
- 布局: 4方向 × 3帧 = 12帧
- 单帧: 16×24 像素
- 动画: 中间帧为站立，左右帧为踏步

设计:
- 红色帽子（经典训练师造型）
- 蓝色外套
- 肤色/深色头发
- 背包细节

### 2.3 NPC 精灵

**文件**: `assets/characters/npc_mom.png` (48×96 像素)

设计:
- 家庭主妇风格
- 围裙/连衣裙
- 温暖的发色

### 2.4 怪物精灵

**文件**: 
- `assets/monsters/m001_sprouty_front.png` (64×64)
- `assets/monsters/m001_sprouty_back.png` (64×64)
- `assets/monsters/m001_sprouty_icon.png` (32×32)

**Sprouty (苗苗) 设计**:
- 草属性初学者怪物
- 外形：圆滚滚的绿色植物球，头顶小叶子
- 表情：可爱、友善
- 颜色：绿色渐变 + 土色底部

### 2.5 UI 素材

**文件**: `assets/ui/windowskin.png` (128×128)

内容:
- 9宫格对话框边框
- 箭头指示器
- 菜单选择框
- 血条/经验条样式

**文件**: `assets/ui/icons_items.png` (128×32)

内容 (16×16 每格):
- 药水 (红色)
- 超级药水 (橙色)
- 怪兽球 (红白)
- 树果 (粉色)
- 等等

### 2.6 地图数据

**文件**: `data/maps/map_town_01.json`

地图设计 "绿叶镇" (Leafy Town):
- 尺寸: 24×18 格子
- 主角家：左下角
- 妈妈 NPC：家中/门口
- 镇中心：小型广场
- 出口：右侧通往 1号道路
- 树木环绕的宁静小镇

### 2.7 数据配置

**NPC 数据** `data/npcs/npcs.json`:
- npc_mom: 妈妈，主角家中

**对话数据** `data/dialogue/town_intro.json`:
- 开场对话
- 妈妈送别对话

**怪物数据** `data/monsters/monsters.json`:
- m001_sprouty: 草属性初学者怪物

**招式数据** `data/moves/moves.json`:
- tackle: 基础物理攻击
- leaf_burst: 草系特殊攻击
- growl: 降低攻击

**遭遇表** `data/encounters/map_town_01.json`:
- 城镇内无遭遇（安全区）
- 或仅在特定草丛有极低概率遭遇

**物品数据** `data/items/items.json`:
- potion: 恢复药水
- monster_ball: 捕捉球

---

## 3. 生产顺序

```
Phase 1: 基础环境
  └─ 瓦片集 (overworld.png)
  └─ 瓦片集元数据 (overworld.json)

Phase 2: 角色
  └─ 主角精灵 (hero_male.png)
  └─ NPC 精灵 (npc_mom.png)

Phase 3: 怪物
  └─ Sprouty 全套精灵

Phase 4: UI
  └─ Windowskin
  └─ 物品图标

Phase 5: 地图
  └─ map_town_01.json

Phase 6: 数据配置
  └─ npcs.json
  └─ town_intro.json
  └─ monsters.json
  └─ moves.json
  └─ encounters.json
  └─ items.json

Phase 7: 测试验证
  └─ 所有素材完整性检查
```

---

## 4. 技术实现细节

### 4.1 Python 环境
```bash
pip install Pillow numpy
```

### 4.2 调色板 (Palette)
主色调:
- 草地绿: `#7CB342` / `#558B2F`
- 天空蓝: `#64B5F6`
- 土壤棕: `#8D6E63`
- 肤色: `#FFCC80`
- 衣服红: `#E53935`
- 衣服蓝: `#1E88E5`

### 4.3 像素画技巧
- 使用 1-2px 描边增加清晰度
- 限制每精灵颜色数 (4-8色)
- 使用 dithering 增加纹理感
- 保持光源方向一致（左上）

---

## 5. 扩展计划（第二阶段）

- 更多怪物 (火、水属性)
- 更多地图 (1号道路、森林)
- 更多 NPC
- 音频素材
- 战斗背景

---

*计划制定: 素材 Agent*
*目标: 完成最小可运行包的素材交付*
