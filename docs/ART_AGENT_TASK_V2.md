# 素材Agent任务书 V2.0

**基于当前交付情况，需要修复和补充以下内容**

---

## 🔴 任务一: 修复怪物ID命名错误 (紧急 - 立即)

### 问题描述
素材交付中部分怪物文件命名使用了错误的ID编号，与 data/monsters/monsters.json 中的定义不符。

### 错误清单

| 错误文件名 | 正确文件名 | 说明 |
|------------|------------|------|
| `m002_embercub_front.png` | `m004_embercub_front.png` | 小火熊是m004不是m002 |
| `m002_embercub_back.png` | `m004_embercub_back.png` | 同上 |
| `m002_embercub_icon.png` | `m004_embercub_icon.png` | 同上 |
| `m003_aqualing_front.png` | `m007_aqualing_front.png` | 小水灵是m007不是m003 |
| `m003_aqualing_back.png` | `m007_aqualing_back.png` | 同上 |
| `m003_aqualing_icon.png` | `m007_aqualing_icon.png` | 同上 |

### 需要执行的操作

**方案A: 重命名文件 (推荐)**
```bash
# 在 assets/monsters/ 目录下
mv m002_embercub_front.png m004_embercub_front.png
mv m002_embercub_back.png m004_embercub_back.png
mv m002_embercub_icon.png m004_embercub_icon.png

mv m003_aqualing_front.png m007_aqualing_front.png
mv m003_aqualing_back.png m007_aqualing_back.png
mv m003_aqualing_icon.png m007_aqualing_icon.png

# 同时重命名 .import 文件
mv m002_embercub_front.png.import m004_embercub_front.png.import
# ... 其他.import文件
```

**方案B: 重新生成 (如果重命名有问题)**
如果重命名导致Godot导入缓存问题，可以重新生成这些文件。

### 验证方法
检查以下文件是否存在:
```
assets/monsters/
├── m001_sprouty_*.png          ✅ 正确
├── m002_bloomster_*.png        ✅ 正确
├── m003_titanbloom_*.png       ✅ 正确
├── m004_embercub_*.png         ⚠️ 需要修复
├── m005_inferbear_*.png        ✅ 正确
├── m006_volcanic_bear_*.png    ✅ 正确
├── m007_aqualing_*.png         ⚠️ 需要修复
├── ...
```

---

## 🟡 任务二: 补充战斗背景 (P0未完成)

### 问题描述
P0要求的5张战斗背景目前只有2张，缺少3张。

### 缺失清单

| 文件名 | 尺寸 | 场景描述 | 优先级 |
|--------|------|----------|--------|
| `bg_forest.png` | 480x320 | 森林/树林战斗背景 | P0 |
| `bg_cave.png` | 480x320 | 洞穴/山洞战斗背景 | P0 |
| `bg_water.png` | 480x320 | 水面/海边战斗背景 | P0 |

### 已有背景 (不要重复制作)
- ✅ `bg_route.png` - 道路背景
- ✅ `bg_grass.png` - 草地背景

### 设计规格

#### bg_forest.png (森林)
**风格**: 茂密的树林深处
**元素**:
- 远景: 模糊的树木轮廓，浅绿色雾气
- 中景: 几棵大树的树干，斑驳的阳光
- 近景: 灌木丛，蕨类植物，落叶地面
- 色调: 深绿(#228b22) + 棕(#8b4513) + 光斑(#90ee90)

**参考**: 绿宝石森林战斗背景

---

#### bg_cave.png (洞穴)
**风格**: 幽深的地下洞穴
**元素**:
- 远景: 黑暗深处，岩石轮廓
- 中景: 钟乳石/石笋，岩壁纹理
- 近景: 岩石地面，碎石
- 特效: 少许发光晶体或蘑菇提供微弱光源
- 色调: 深灰(#2f2f2f) + 灰(#696969) + 微光(#4169e1)

**参考**: 绿宝石洞穴战斗背景

---

#### bg_water.png (水面)
**风格**: 海边或湖边
**元素**:
- 远景: 水平线，天空，云朵
- 中景: 波浪，水面反光
- 近景: 沙滩或岩石岸边
- 色调: 天蓝(#87ceeb) + 海蓝(#1e90ff) + 沙黄(#f5deb3)

**参考**: 绿宝石水面战斗背景

---

### 技术规格

所有背景图必须满足:
- **分辨率**: 480x320 像素 (3:2比例)
- **格式**: PNG
- **风格**: 16-bit像素风
- **色调**: 饱和度中等偏高，符合绿宝石风格
- **透明度**: 不透明 (不需要透明背景)
- **文件大小**: 尽量 < 100KB

### 交付位置
```
assets/battle/
├── bg_grass.png          ✅ 已有
├── bg_route.png          ✅ 已有
├── bg_forest.png         🆕 新增
├── bg_cave.png           🆕 新增
└── bg_water.png          🆕 新增
```

---

## 🟢 任务三: 音频资源实现 (P1 - 可选)

### 当前状态
`data/audio_config.json` 已配置，但实际音频文件可能缺失。

### 检查清单
请确认以下文件是否存在:

#### BGM (背景音乐)
| 文件名 | 应该存在 |
|--------|----------|
| `assets/audio/bgm/town_theme.ogg` | ? |
| `assets/audio/bgm/route_theme.ogg` | ? |
| `assets/audio/bgm/battle_theme.ogg` | ? |
| `assets/audio/bgm/victory_theme.ogg` | ? |
| `assets/audio/bgm/gym_theme.ogg` | ? |

#### SFX (音效)
| 文件名 | 应该存在 |
|--------|----------|
| `assets/audio/sfx/step_grass.wav` | ? |
| `assets/audio/sfx/menu_confirm.wav` | ? |
| `assets/audio/sfx/menu_cancel.wav` | ? |
| `assets/audio/sfx/capture.wav` | ? |
| `assets/audio/sfx/ball_throw.wav` | ? |

**如果缺失，需要补充制作或提供占位文件。**

---

## 📊 任务汇总

| 任务 | 优先级 | 工作量 | 说明 |
|------|--------|--------|------|
| 修复怪物ID命名 | 🔴 P0 | 10分钟 | 重命名6个文件 |
| 制作bg_forest.png | 🔴 P0 | 2小时 | 森林战斗背景 |
| 制作bg_cave.png | 🔴 P0 | 2小时 | 洞穴战斗背景 |
| 制作bg_water.png | 🔴 P0 | 2小时 | 水面战斗背景 |
| 检查/补充音频 | 🟢 P1 | 待定 | 先检查现状 |

**总计**: 约6-8小时工作量 (不含音频)

---

## ✅ 验收标准

### 命名修复
- [ ] `m004_embercub_front.png` 存在且正确
- [ ] `m004_embercub_back.png` 存在且正确
- [ ] `m004_embercub_icon.png` 存在且正确
- [ ] `m007_aqualing_front.png` 存在且正确
- [ ] `m007_aqualing_back.png` 存在且正确
- [ ] `m007_aqualing_icon.png` 存在且正确
- [ ] 旧的错误命名文件已删除

### 战斗背景
- [ ] `bg_forest.png` 480x320，森林场景
- [ ] `bg_cave.png` 480x320，洞穴场景
- [ ] `bg_water.png` 480x320，水面场景
- [ ] 所有背景风格统一
- [ ] Godot能正确导入

### 验证脚本
可以使用以下脚本验证文件:
```bash
#!/bin/bash
cd assets/monsters

# 检查正确命名的文件
for id in m001 m002 m003 m004 m005 m006 m007 m008 m009 m010 m011 m012 m013 m014 m015 m016; do
    if [ ! -f "${id}_*_front.png" ]; then
        echo "Missing: ${id}_front.png"
    fi
done

# 检查错误命名的文件(应该不存在)
if [ -f "m002_embercub_front.png" ]; then
    echo "ERROR: Wrong naming exists: m002_embercub_front.png"
fi
if [ -f "m003_aqualing_front.png" ]; then
    echo "ERROR: Wrong naming exists: m003_aqualing_front.png"
fi
```

---

## 💡 重要提示

1. **命名修复是最高优先级** - 当前游戏可能因找不到资源而报错
2. **保持风格一致** - 新背景要和已有背景风格统一
3. **测试导入** - 在Godot中确认图片能正常显示
4. **删除旧文件** - 重命名后记得删除错误命名的文件，避免混淆

---

## 📁 附录: 正确的怪物ID列表

对照 data/monsters/monsters.json:

| ID | 英文名 | 中文名 | 属性 |
|----|--------|--------|------|
| m001 | sprouty | 苗苗 | 草 |
| m002 | bloomster | 花叶兽 | 草 |
| m003 | titanbloom | 巨花皇 | 草 |
| m004 | embercub | 小火熊 | 火 |
| m005 | inferbear | 烈焰熊 | 火 |
| m006 | volcanic_bear | 火山巨熊 | 火 |
| m007 | aqualing | 小水灵 | 水 |
| m008 | aquador | 水灵兽 | 水 |
| m009 | hydrotitan | 海洋泰坦 | 水 |
| m010 | bugnome | 虫虫 | 虫 |
| m011 | cocoon | 茧蛹 | 虫 |
| m012 | butterfly | 幻彩蝶 | 虫/飞行 |
| m013 | furball | 毛球 | 一般 |
| m014 | furbeast | 狂暴兽 | 一般 |
| m015 | rockling | 小石怪 | 岩石 |
| m016 | rockgolem | 岩石巨像 | 岩石/地面 |

**每个ID对应3个文件**: `{id}_{name}_front.png`, `{id}_{name}_back.png`, `{id}_{name}_icon.png`
