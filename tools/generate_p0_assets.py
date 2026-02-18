#!/usr/bin/env python3
"""
Emerald 项目 P0 优先级素材生成 - 宝可梦风格
符合经典宝可梦游戏场景和UI设计
"""

from PIL import Image, ImageDraw
import json
import os
import math

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DATA_DIR = os.path.join(BASE_DIR, "data")

# 宝可梦经典配色
PALETTE = {
    "transparent": (0, 0, 0, 0),
    "black": (33, 33, 33, 255),
    "white": (255, 255, 255, 255),
    
    # 宝可梦经典蓝
    "poke_blue": (25, 118, 210, 255),      # 主蓝色
    "poke_blue_light": (66, 165, 245, 255), # 亮蓝
    "poke_blue_dark": (13, 71, 161, 255),   # 深蓝
    
    # UI配色
    "ui_bg": (240, 248, 255, 255),         # 背景白
    "ui_border": (25, 118, 210, 255),      # 边框蓝
    "ui_hp_green": (76, 175, 80, 255),     # HP绿色
    "ui_hp_yellow": (255, 193, 7, 255),    # HP黄色
    "ui_hp_red": (244, 67, 54, 255),       # HP红色
    "ui_exp": (33, 150, 243, 255),         # 经验蓝
    
    # 状态颜色
    "status_poison": (171, 71, 188, 255),   # 紫色-毒
    "status_paralyze": (255, 193, 7, 255),  # 黄色-麻痹
    "status_sleep": (117, 117, 117, 255),   # 灰色-睡眠
    "status_burn": (244, 67, 54, 255),      # 红色-烧伤
    "status_freeze": (66, 165, 245, 255),   # 蓝色-冰冻
    "status_confuse": (255, 152, 0, 255),   # 橙色-混乱
    "status_flinch": (121, 85, 72, 255),    # 棕色-畏缩
    "status_fainted": (66, 66, 66, 255),    # 深灰-濒死
    "status_curse": (106, 27, 154, 255),    # 深紫-诅咒
    "status_infatuate": (244, 143, 177, 255), # 粉色-着迷
    "status_leech": (139, 195, 74, 255),    # 绿色-吸血
    "status_trap": (141, 110, 99, 255),     # 棕色-束缚
    "skin_dark": (224, 172, 105, 255),      # 深色肤色
    
    # 特效颜色
    "fx_hit": (255, 255, 255, 255),         # 白色闪光
    "fx_poison": (171, 71, 188, 255),       # 紫色泡泡
    "fx_buff": (255, 193, 7, 255),          # 金色星星
    
    # 物件颜色
    "chest_wood": (161, 136, 127, 255),     # 木箱
    "chest_gold": (255, 193, 7, 255),       # 金宝箱
    "ball_red": (229, 57, 53, 255),         # 精灵球红
    "ball_white": (255, 255, 255, 255),     # 精灵球白
    "switch_off": (117, 117, 117, 255),     # 开关关闭
    "switch_on": (76, 175, 80, 255),        # 开关开启
    "teleporter": (66, 165, 245, 255),      # 传送器蓝
    
    # 角色颜色补充
    "skin": (255, 224, 178, 255),
    "hair_black": (33, 33, 33, 255),
    "hair_brown": (121, 85, 72, 255),
    "hair_blonde": (255, 241, 118, 255),
    "hair_gray": (189, 189, 189, 255),
    "shirt_pink": (244, 143, 177, 255),
    "shirt_gray": (158, 158, 158, 255),
    "shirt_blue": (30, 136, 229, 255),
    "shirt_green": (67, 160, 71, 255),
    "shirt_yellow": (253, 216, 53, 255),
}

def create_battle_ui_skin():
    """创建宝可梦风格战斗UI皮肤 - 256x256"""
    img = Image.new("RGBA", (256, 256), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    # 1. 敌方怪物信息框 (左上角) - 64x32
    # 经典宝可梦风格：圆角梯形
    draw_trapezoid(draw, 8, 8, 120, 40, PALETTE["poke_blue"], PALETTE["white"])
    # HP条背景
    draw.rectangle([20, 28, 100, 34], fill=PALETTE["black"])
    # HP条 (绿色)
    draw.rectangle([22, 30, 90, 32], fill=PALETTE["ui_hp_green"])
    
    # 2. 我方怪物信息框 (右下角) - 包含EXP条
    draw_trapezoid(draw, 136, 200, 248, 240, PALETTE["poke_blue"], PALETTE["white"])
    # HP条背景
    draw.rectangle([148, 218, 236, 224], fill=PALETTE["black"])
    # HP条 (黄色-中等血量)
    draw.rectangle([150, 220, 210, 222], fill=PALETTE["ui_hp_yellow"])
    # EXP条背景
    draw.rectangle([148, 228, 236, 232], fill=PALETTE["black"])
    # EXP条 (蓝色)
    draw.rectangle([150, 229, 200, 231], fill=PALETTE["ui_exp"])
    
    # 3. 菜单选择框 (底部中央)
    # 战斗/背包/怪物/逃跑 选择框
    menu_bg = [
        (8, 168, 120, 192),    # 战斗
        (8, 196, 120, 220),    # 背包
        (136, 168, 248, 192),  # 怪物
        (136, 196, 248, 220),  # 逃跑
    ]
    for i, (x1, y1, x2, y2) in enumerate(menu_bg):
        # 选中状态用不同颜色
        if i == 0:  # 战斗选中
            draw.rectangle([x1, y1, x2, y2], fill=PALETTE["poke_blue"], outline=PALETTE["white"], width=2)
        else:
            draw.rectangle([x1, y1, x2, y2], fill=PALETTE["ui_bg"], outline=PALETTE["poke_blue"], width=2)
    
    # 4. 技能选择框 (右侧技能列表)
    skill_boxes = [
        (8, 100, 120, 124),
        (8, 128, 120, 152),
        (136, 100, 248, 124),
        (136, 128, 248, 152),
    ]
    for i, (x1, y1, x2, y2) in enumerate(skill_boxes):
        colors = [PALETTE["poke_blue"], PALETTE["status_burn"], 
                  PALETTE["status_freeze"], PALETTE["status_paralyze"]]
        draw.rectangle([x1, y1, x2, y2], fill=PALETTE["ui_bg"], 
                      outline=colors[i], width=2)
        # 属性类型小方块
        draw.rectangle([x2-20, y1+4, x2-4, y1+16], fill=colors[i])
    
    # 5. 提示框/消息框
    draw.rounded_rectangle([8, 48, 248, 88], radius=4, 
                          fill=PALETTE["ui_bg"], outline=PALETTE["poke_blue"], width=3)
    
    # 6. 箭头指示器 (选择光标)
    # 手指箭头
    draw.polygon([(12, 172), (20, 176), (12, 180)], fill=PALETTE["poke_blue_dark"])
    
    # 7. 状态框小图标位置
    # 等级指示器
    draw.text((24, 12), "Lv.25", fill=PALETTE["poke_blue_dark"])
    
    output_path = os.path.join(ASSETS_DIR, "ui", "battle_ui_skin.png")
    img.save(output_path)
    print(f"Created: battle_ui_skin.png")

def draw_trapezoid(draw, x1, y1, x2, y2, border_color, fill_color):
    """绘制梯形信息框 (宝可梦经典风格)"""
    # 梯形：上窄下宽
    offset = 8
    points = [
        (x1 + offset, y1),  # 左上
        (x2, y1),           # 右上
        (x2, y2),           # 右下
        (x1, y2),           # 左下
    ]
    draw.polygon(points, fill=fill_color, outline=border_color)

def create_status_icons():
    """创建12种状态异常图标 - 16x16每格"""
    img = Image.new("RGBA", (192, 16), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    statuses = [
        ("poison", "status_poison", "PSN"),
        ("paralyze", "status_paralyze", "PAR"),
        ("sleep", "status_sleep", "SLP"),
        ("burn", "status_burn", "BRN"),
        ("freeze", "status_freeze", "FRZ"),
        ("confuse", "status_confuse", "CNF"),
        ("flinch", "status_flinch", "FLC"),
        ("fainted", "status_fainted", "FNT"),
        ("curse", "status_curse", "CUR"),
        ("infatuate", "status_infatuate", "INF"),
        ("leech", "status_leech", "LCH"),
        ("trap", "status_trap", "TRP"),
    ]
    
    for idx, (name, color_key, abbr) in enumerate(statuses):
        x = idx * 16
        color = PALETTE[color_key]
        
        # 背景框
        draw.rounded_rectangle([x+1, 1, x+14, 14], radius=2, fill=color, outline=PALETTE["white"], width=1)
        
        # 缩写文字 (简化为线条表示)
        # PSN = 毒
        if name == "poison":
            draw.ellipse([x+5, 4, x+10, 9], outline=PALETTE["white"], width=1)
            draw.line([(x+7, 6), (x+8, 8)], fill=PALETTE["white"], width=1)
        # PAR = 麻痹 (闪电)
        elif name == "paralyze":
            draw.line([(x+6, 3), (x+5, 7), (x+9, 7), (x+7, 12)], fill=PALETTE["black"], width=1)
        # SLP = 睡眠 (Zzz)
        elif name == "sleep":
            draw.line([(x+5, 5), (x+7, 5), (x+7, 7), (x+9, 7)], fill=PALETTE["white"], width=1)
        # BRN = 烧伤 (火焰)
        elif name == "burn":
            draw.polygon([(x+7, 3), (x+5, 8), (x+7, 11), (x+9, 8)], fill=PALETTE["white"])
        # FRZ = 冰冻 (雪花)
        elif name == "freeze":
            draw.line([(x+7, 3), (x+7, 11)], fill=PALETTE["white"], width=1)
            draw.line([(x+4, 7), (x+10, 7)], fill=PALETTE["white"], width=1)
        # CNF = 混乱 (漩涡)
        elif name == "confuse":
            draw.arc([x+4, 4, x+10, 10], 0, 270, fill=PALETTE["white"], width=1)
        # 其他用简单图形
        else:
            draw.ellipse([x+5, 5, x+10, 10], outline=PALETTE["white"], width=1)
    
    output_path = os.path.join(ASSETS_DIR, "ui", "status_icons.png")
    img.save(output_path)
    print(f"Created: status_icons.png (12 icons)")

def create_battle_mon_frames():
    """创建战斗中怪物头像/HP显示框 - 128x64"""
    img = Image.new("RGBA", (128, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    # 4个框：敌方/我方，标准/简化
    frames = [
        (0, 0, 60, 28, "enemy"),      # 敌方标准
        (68, 0, 128, 28, "enemy_mini"), # 敌方简化
        (0, 36, 60, 64, "player"),    # 我方标准
        (68, 36, 128, 64, "player_mini"), # 我方简化
    ]
    
    for x1, y1, x2, y2, ftype in frames:
        # 梯形框
        offset = 4 if "mini" in ftype else 6
        points = [
            (x1 + offset, y1),
            (x2, y1),
            (x2, y2),
            (x1, y2),
        ]
        draw.polygon(points, fill=PALETTE["white"], outline=PALETTE["poke_blue"])
        
        # HP条
        if "mini" not in ftype:
            hp_y = y2 - 8
            draw.rectangle([x1+4, hp_y, x2-4, hp_y+4], fill=PALETTE["black"])
            draw.rectangle([x1+5, hp_y+1, x2-12, hp_y+3], fill=PALETTE["ui_hp_green"])
    
    output_path = os.path.join(ASSETS_DIR, "ui", "battle_mon_frames.png")
    img.save(output_path)
    print(f"Created: battle_mon_frames.png")

def create_fx_hit():
    """创建命中特效 - 星形爆炸效果"""
    img = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    # 星形爆炸
    center = (32, 32)
    # 8角星
    for i in range(8):
        angle = i * 45 * math.pi / 180
        x1 = center[0] + int(8 * math.cos(angle))
        y1 = center[1] + int(8 * math.sin(angle))
        x2 = center[0] + int(28 * math.cos(angle))
        y2 = center[1] + int(28 * math.sin(angle))
        draw.line([(x1, y1), (x2, y2)], fill=PALETTE["white"], width=3)
    
    # 中心亮点
    draw.ellipse([24, 24, 40, 40], fill=PALETTE["white"])
    
    output_path = os.path.join(ASSETS_DIR, "battle", "fx_hit.png")
    img.save(output_path)
    print(f"Created: fx_hit.png")

def create_fx_poison():
    """创建中毒特效 - 紫色泡泡"""
    img = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    # 多个紫色泡泡
    bubbles = [
        (20, 40, 8), (35, 35, 10), (45, 45, 6),
        (25, 25, 7), (40, 20, 9), (15, 30, 5)
    ]
    for x, y, r in bubbles:
        draw.ellipse([x-r, y-r, x+r, y+r], fill=PALETTE["status_poison"])
        # 高光
        draw.ellipse([x-r//2, y-r//2, x, y], fill=(255, 255, 255, 128))
    
    output_path = os.path.join(ASSETS_DIR, "battle", "fx_poison.png")
    img.save(output_path)
    print(f"Created: fx_poison.png")

def create_fx_buff():
    """创建增益特效 - 金色上升星星"""
    img = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    # 上升的金色星星
    stars = [
        (20, 50, 6), (35, 40, 8), (45, 30, 5),
        (25, 30, 5), (40, 20, 7), (30, 10, 6)
    ]
    for x, y, size in stars:
        # 绘制五角星
        draw_star(draw, x, y, size, PALETTE["fx_buff"])
    
    output_path = os.path.join(ASSETS_DIR, "battle", "fx_buff.png")
    img.save(output_path)
    print(f"Created: fx_buff.png")

def draw_star(draw, cx, cy, size, color):
    """绘制五角星"""
    points = []
    for i in range(10):
        angle = (i * 36 - 90) * math.pi / 180
        r = size if i % 2 == 0 else size // 2
        x = cx + int(r * math.cos(angle))
        y = cy + int(r * math.sin(angle))
        points.append((x, y))
    draw.polygon(points, fill=color)

def create_interactive_objects():
    """创建交互物件"""
    os.makedirs(os.path.join(ASSETS_DIR, "objects"), exist_ok=True)
    
    # 1. 木宝箱 (关闭)
    chest_closed = Image.new("RGBA", (24, 24), PALETTE["transparent"])
    draw = ImageDraw.Draw(chest_closed)
    # 箱体
    draw.rectangle([2, 8, 22, 20], fill=PALETTE["chest_wood"], outline=PALETTE["black"], width=1)
    # 盖子 (拱形)
    draw.arc([2, 2, 22, 14], 0, 180, fill=PALETTE["chest_wood"], width=8)
    # 锁
    draw.rectangle([10, 12, 14, 16], fill=PALETTE["chest_gold"])
    chest_closed.save(os.path.join(ASSETS_DIR, "objects", "obj_chest_closed.png"))
    
    # 2. 木宝箱 (打开)
    chest_open = Image.new("RGBA", (24, 24), PALETTE["transparent"])
    draw = ImageDraw.Draw(chest_open)
    # 箱体
    draw.rectangle([2, 12, 22, 22], fill=PALETTE["chest_wood"], outline=PALETTE["black"], width=1)
    # 打开的盖子
    draw.polygon([(2, 12), (22, 12), (18, 4), (6, 4)], fill=PALETTE["chest_wood"])
    # 内部发光
    draw.ellipse([6, 14, 18, 20], fill=PALETTE["chest_gold"])
    chest_open.save(os.path.join(ASSETS_DIR, "objects", "obj_chest_open.png"))
    
    # 3. 金宝箱 (关闭)
    chest_gold = Image.new("RGBA", (24, 24), PALETTE["transparent"])
    draw = ImageDraw.Draw(chest_gold)
    draw.rectangle([2, 8, 22, 20], fill=PALETTE["chest_gold"], outline=PALETTE["black"], width=1)
    draw.arc([2, 2, 22, 14], 0, 180, fill=PALETTE["chest_gold"], width=8)
    draw.rectangle([10, 12, 14, 16], fill=PALETTE["white"])
    chest_gold.save(os.path.join(ASSETS_DIR, "objects", "obj_chest_gold_closed.png"))
    
    # 4. 道具球 (精灵球风格)
    item_ball = Image.new("RGBA", (16, 16), PALETTE["transparent"])
    draw = ImageDraw.Draw(item_ball)
    # 上半红
    draw.arc([1, 1, 14, 14], 0, 180, fill=PALETTE["ball_red"], width=6)
    # 下半白
    draw.arc([1, 1, 14, 14], 180, 360, fill=PALETTE["ball_white"], width=6)
    # 中间按钮
    draw.ellipse([5, 6, 10, 10], fill=PALETTE["white"], outline=PALETTE["black"])
    draw.ellipse([6, 7, 9, 9], fill=PALETTE["black"])
    item_ball.save(os.path.join(ASSETS_DIR, "objects", "obj_item_ball.png"))
    
    # 5. 超级球 (蓝色)
    super_ball = Image.new("RGBA", (16, 16), PALETTE["transparent"])
    draw = ImageDraw.Draw(super_ball)
    draw.arc([1, 1, 14, 14], 0, 180, fill=PALETTE["poke_blue"], width=6)
    draw.arc([1, 1, 14, 14], 180, 360, fill=PALETTE["ball_white"], width=6)
    draw.ellipse([5, 6, 10, 10], fill=PALETTE["white"], outline=PALETTE["black"])
    super_ball.save(os.path.join(ASSETS_DIR, "objects", "obj_item_ball_great.png"))
    
    # 6. 开关 (关闭)
    switch_off = Image.new("RGBA", (16, 16), PALETTE["transparent"])
    draw = ImageDraw.Draw(switch_off)
    draw.rectangle([2, 4, 14, 12], fill=PALETTE["switch_off"], outline=PALETTE["black"])
    draw.rectangle([3, 5, 7, 11], fill=PALETTE["black"])  # 开关在左
    switch_off.save(os.path.join(ASSETS_DIR, "objects", "obj_switch_off.png"))
    
    # 7. 开关 (开启)
    switch_on = Image.new("RGBA", (16, 16), PALETTE["transparent"])
    draw = ImageDraw.Draw(switch_on)
    draw.rectangle([2, 4, 14, 12], fill=PALETTE["switch_on"], outline=PALETTE["black"])
    draw.rectangle([9, 5, 13, 11], fill=PALETTE["white"])  # 开关在右
    switch_on.save(os.path.join(ASSETS_DIR, "objects", "obj_switch_on.png"))
    
    # 8. 传送点
    teleporter = Image.new("RGBA", (24, 24), PALETTE["transparent"])
    draw = ImageDraw.Draw(teleporter)
    # 底座
    draw.ellipse([2, 16, 22, 22], fill=PALETTE["teleporter"])
    # 光束
    for i in range(3):
        y = 14 - i * 4
        alpha = 200 - i * 50
        color = (66, 165, 245, alpha)
        draw.ellipse([6-i*2, y, 18+i*2, y+4], fill=color)
    teleporter.save(os.path.join(ASSETS_DIR, "objects", "obj_teleporter.png"))
    
    # 9. 隐藏门/暗门
    hidden_door = Image.new("RGBA", (24, 24), PALETTE["transparent"])
    draw = ImageDraw.Draw(hidden_door)
    draw.rectangle([2, 2, 22, 22], fill=PALETTE["chest_wood"])
    # 裂缝
    draw.line([(5, 5), (19, 19)], fill=PALETTE["black"], width=1)
    draw.line([(19, 5), (5, 19)], fill=PALETTE["black"], width=1)
    hidden_door.save(os.path.join(ASSETS_DIR, "objects", "obj_hidden_door.png"))
    
    print("Created: 9 interactive objects")

def create_ground_item_icons():
    """创建地面拾取道具图标"""
    img = Image.new("RGBA", (128, 16), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    items = [
        ("potion", "red"),
        ("super", "orange"),
        ("ball", "pokeball"),
        ("great", "blueball"),
        ("ultra", "yellowball"),
        ( "master", "masterball"),
        ("key", "gold"),
        ("tm", "disc"),
    ]
    
    for idx, (name, style) in enumerate(items):
        x = idx * 16
        if style == "red":
            draw.ellipse([x+4, 4, x+12, 12], fill=PALETTE["ball_red"])
        elif style == "orange":
            draw.ellipse([x+4, 4, x+12, 12], fill=PALETTE["ui_hp_yellow"])
        elif style == "pokeball":
            draw.arc([x+2, 2, x+13, 13], 0, 180, fill=PALETTE["ball_red"], width=5)
            draw.arc([x+2, 2, x+13, 13], 180, 360, fill=PALETTE["white"], width=5)
        elif style == "blueball":
            draw.arc([x+2, 2, x+13, 13], 0, 180, fill=PALETTE["poke_blue"], width=5)
        elif style == "gold":
            draw.rectangle([x+5, 4, x+11, 12], fill=PALETTE["chest_gold"])
        elif style == "disc":
            draw.ellipse([x+3, 3, x+12, 12], fill=PALETTE["status_paralyze"])
        else:
            draw.ellipse([x+4, 4, x+12, 12], fill=PALETTE["status_curse"])
    
    output_path = os.path.join(ASSETS_DIR, "objects", "ground_item_icons.png")
    img.save(output_path)
    print(f"Created: ground_item_icons.png")

def create_trainers_data():
    """创建训练师战配置 - 8个完整训练师"""
    os.makedirs(os.path.join(DATA_DIR, "trainers"), exist_ok=True)
    
    trainers = [
        {
            "id": "trainer_rival_1",
            "name": "小绿",
            "class": "Rival",
            "sprite": "assets/trainers/trainer_rival.png",
            "team": [
                {"monster_id": "m002_embercub", "level": 5, "moves": ["scratch", "ember"]}
            ],
            "reward_money": 300,
            "intro_dialogue": "dialogue_rival_intro",
            "win_dialogue": "dialogue_rival_win",
            "lose_dialogue": "dialogue_rival_lose",
            "ai_type": "smart"
        },
        {
            "id": "trainer_youngster_joey",
            "name": "阿强",
            "class": "Youngster",
            "sprite": "assets/trainers/trainer_youngster.png",
            "team": [
                {"monster_id": "m005_furball", "level": 3},
                {"monster_id": "m004_bugnome", "level": 3}
            ],
            "reward_money": 100,
            "intro_dialogue": "dialogue_trainer_youngster",
            "win_dialogue": "dialogue_trainer_youngster_win",
            "lose_dialogue": "dialogue_trainer_youngster_lose",
            "ai_type": "basic"
        },
        {
            "id": "trainer_lass_sally",
            "name": "小美",
            "class": "Lass",
            "sprite": "assets/trainers/trainer_lass.png",
            "team": [
                {"monster_id": "m001_sprouty", "level": 4},
                {"monster_id": "m001_sprouty", "level": 4}
            ],
            "reward_money": 120,
            "intro_dialogue": "dialogue_trainer_lass",
            "win_dialogue": "dialogue_trainer_lass_win",
            "lose_dialogue": "dialogue_trainer_lass_lose",
            "ai_type": "basic"
        },
        {
            "id": "trainer_bug_catcher_ben",
            "name": "小虫",
            "class": "Bug Catcher",
            "sprite": "assets/trainers/trainer_bug_catcher.png",
            "team": [
                {"monster_id": "m004_bugnome", "level": 5},
                {"monster_id": "m004_bugnome", "level": 5},
                {"monster_id": "m004_bugnome", "level": 6}
            ],
            "reward_money": 150,
            "intro_dialogue": "dialogue_trainer_bug",
            "win_dialogue": "dialogue_trainer_bug_win",
            "lose_dialogue": "dialogue_trainer_bug_lose",
            "ai_type": "basic"
        },
        {
            "id": "trainer_hiker_rock",
            "name": "大山",
            "class": "Hiker",
            "sprite": "assets/trainers/trainer_hiker.png",
            "team": [
                {"monster_id": "m006_rockling", "level": 7},
                {"monster_id": "m006_rockling", "level": 8}
            ],
            "reward_money": 300,
            "intro_dialogue": "dialogue_trainer_hiker",
            "win_dialogue": "dialogue_trainer_hiker_win",
            "lose_dialogue": "dialogue_trainer_hiker_lose",
            "ai_type": "defensive"
        },
        {
            "id": "trainer_school_kid",
            "name": "小明",
            "class": "School Kid",
            "sprite": "assets/trainers/trainer_school.png",
            "team": [
                {"monster_id": "m003_aqualing", "level": 6}
            ],
            "reward_money": 180,
            "intro_dialogue": "dialogue_trainer_school",
            "win_dialogue": "dialogue_trainer_school_win",
            "lose_dialogue": "dialogue_trainer_school_lose",
            "ai_type": "smart"
        },
        {
            "id": "trainer_camper_ethan",
            "name": "阿野",
            "class": "Camper",
            "sprite": "assets/trainers/trainer_camper.png",
            "team": [
                {"monster_id": "m005_furball", "level": 8},
                {"monster_id": "m002_embercub", "level": 9}
            ],
            "reward_money": 280,
            "intro_dialogue": "dialogue_trainer_camper",
            "win_dialogue": "dialogue_trainer_camper_win",
            "lose_dialogue": "dialogue_trainer_camper_lose",
            "ai_type": "balanced"
        },
        {
            "id": "trainer_leader_brock",
            "name": "小刚",
            "class": "Gym Leader",
            "sprite": "assets/trainers/trainer_leader.png",
            "team": [
                {"monster_id": "m006_rockling", "level": 12, "moves": ["tackle", "rock_throw", "harden"]},
                {"monster_id": "m006_rockling", "level": 14, "moves": ["tackle", "rock_throw", "withdraw"]}
            ],
            "reward_money": 1400,
            "badge": "badge_rock",
            "intro_dialogue": "dialogue_leader_intro",
            "win_dialogue": "dialogue_leader_win",
            "lose_dialogue": "dialogue_leader_lose",
            "ai_type": "gym_leader",
            "heal_after": True
        }
    ]
    
    with open(os.path.join(DATA_DIR, "trainers", "trainers.json"), "w", encoding="utf-8") as f:
        json.dump(trainers, f, indent=2, ensure_ascii=False)
    print(f"Created: trainers.json (8 trainers)")

def create_events_data():
    """创建剧情事件脚本 - 5个完整事件"""
    os.makedirs(os.path.join(DATA_DIR, "events"), exist_ok=True)
    
    events = [
        {
            "id": "event_first_monster",
            "name": "获得第一只怪物",
            "trigger": {
                "type": "talk",
                "target": "npc_professor"
            },
            "steps": [
                {"action": "dialogue", "dialogue_id": "dialogue_professor_give"},
                {"action": "give_monster", "monster_id": "m001_sprouty", "level": 5},
                {"action": "set_flag", "flag": "has_starter", "value": True},
                {"action": "dialogue", "dialogue_id": "dialogue_professor_after"}
            ],
            "conditions": {
                "flag_has_starter": False
            }
        },
        {
            "id": "event_rival_first_battle",
            "name": "宿敌首次对战",
            "trigger": {
                "type": "enter_map",
                "map": "map_route_01",
                "pos": [5, 12]
            },
            "steps": [
                {"action": "move_npc", "npc": "npc_rival", "path": [[4, 12], [3, 12]]},
                {"action": "dialogue", "dialogue_id": "dialogue_rival_challenge"},
                {"action": "battle", "trainer_id": "trainer_rival_1"},
                {"action": "dialogue", "dialogue_id": "dialogue_rival_after_battle"},
                {"action": "set_flag", "flag": "rival_1_defeated", "value": True},
                {"action": "move_npc", "npc": "npc_rival", "path": [[0, 12]]}
            ],
            "conditions": {
                "flag_has_starter": True,
                "flag_rival_1_defeated": False
            }
        },
        {
            "id": "event_hidden_item_town",
            "name": "城镇隐藏道具",
            "trigger": {
                "type": "interact",
                "object": "obj_hidden_item_1"
            },
            "steps": [
                {"action": "play_sfx", "sfx": "item_found"},
                {"action": "give_item", "item_id": "potion", "count": 1},
                {"action": "dialogue", "dialogue_id": "dialogue_found_item"},
                {"action": "set_flag", "flag": "hidden_item_1_taken", "value": True}
            ],
            "conditions": {
                "flag_hidden_item_1_taken": False
            }
        },
        {
            "id": "event_chest_first",
            "name": "首次打开宝箱",
            "trigger": {
                "type": "interact",
                "object": "obj_chest_1"
            },
            "steps": [
                {"action": "change_sprite", "object": "obj_chest_1", "to": "obj_chest_open"},
                {"action": "play_sfx", "sfx": "chest_open"},
                {"action": "give_item", "item_id": "super_potion", "count": 2},
                {"action": "dialogue", "dialogue_id": "dialogue_chest_open"},
                {"action": "set_flag", "flag": "chest_1_opened", "value": True}
            ],
            "conditions": {
                "flag_chest_1_opened": False
            }
        },
        {
            "id": "event_gym_challenge",
            "name": "道馆挑战",
            "trigger": {
                "type": "talk",
                "target": "npc_gym_guard"
            },
            "steps": [
                {"action": "check_badge", "badge": "badge_rock"},
                {"action": "branch", 
                 "if_has_badge": [
                     {"action": "dialogue", "dialogue_id": "dialogue_gym_already_won"}
                 ],
                 "else": [
                     {"action": "dialogue", "dialogue_id": "dialogue_gym_challenge"},
                     {"action": "warp", "to_map": "map_gym_interior", "to_pos": [8, 14]}
                 ]
                }
            ]
        }
    ]
    
    for event in events:
        filename = f"{event['id']}.json"
        with open(os.path.join(DATA_DIR, "events", filename), "w", encoding="utf-8") as f:
            json.dump(event, f, indent=2, ensure_ascii=False)
    
    print(f"Created: {len(events)} event scripts")

def create_trainer_dialogues():
    """创建训练师对话数据"""
    dialogues = {
        "dialogue_rival_intro": {
            "lines": [
                {"speaker": "小绿", "text": "嘿！你也被博士选中了啊？", "portrait": "assets/portraits/portrait_rival.png"},
                {"speaker": "小绿", "text": "别拖后腿啊，我们来测试一下实力吧！"}
            ]
        },
        "dialogue_rival_win": {
            "lines": [
                {"speaker": "小绿", "text": "哼，不过如此嘛。"},
                {"speaker": "小绿", "text": "下次我一定会更强的！"}
            ]
        },
        "dialogue_rival_lose": {
            "lines": [
                {"speaker": "小绿", "text": "不可能！我竟然输了？"},
                {"speaker": "小绿", "text": "等着瞧，我会追上你的！"}
            ]
        },
        "dialogue_trainer_youngster": {
            "lines": [
                {"speaker": "阿强", "text": "我是最强的新人训练师！"}
            ]
        },
        "dialogue_trainer_youngster_win": {
            "lines": [{"speaker": "阿强", "text": "啊，输了..."}]
        },
        "dialogue_trainer_lass": {
            "lines": [
                {"speaker": "小美", "text": "我的怪物们很可爱吧？"}
            ]
        },
        "dialogue_trainer_bug": {
            "lines": [
                {"speaker": "小虫", "text": "虫系怪物是最棒的！"}
            ]
        },
        "dialogue_trainer_hiker": {
            "lines": [
                {"speaker": "大山", "text": "我的岩石系怪物坚不可摧！"}
            ]
        },
        "dialogue_trainer_school": {
            "lines": [
                {"speaker": "小明", "text": "根据我的计算，我有70%的胜率！"}
            ]
        },
        "dialogue_trainer_camper": {
            "lines": [
                {"speaker": "阿野", "text": "大自然是我的训练场！"}
            ]
        },
        "dialogue_leader_intro": {
            "lines": [
                {"speaker": "小刚", "text": "我是岩石系道馆首领小刚！"},
                {"speaker": "小刚", "text": "你的攻击对我的岩石系怪物无效！"}
            ]
        },
        "dialogue_leader_win": {
            "lines": [
                {"speaker": "小刚", "text": "精彩！这是岩石徽章，是你的了！"}
            ]
        },
        "dialogue_professor_give": {
            "lines": [
                {"speaker": "博士", "text": "欢迎欢迎！我是怪物研究员大木博士。"},
                {"speaker": "博士", "text": "这是你的第一只怪物伙伴——苗苗！"},
                {"speaker": "博士", "text": "好好照顾它，开始你的冒险吧！"}
            ]
        },
        "dialogue_found_item": {
            "lines": [
                {"speaker": "系统", "text": "在角落里发现了一瓶伤药！"}
            ]
        },
        "dialogue_chest_open": {
            "lines": [
                {"speaker": "系统", "text": "宝箱里有2个好伤药！"}
            ]
        }
    }
    
    for name, data in dialogues.items():
        with open(os.path.join(DATA_DIR, "dialogue", f"{name}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"Created: {len(dialogues)} trainer dialogues")

def create_additional_portraits():
    """创建额外的NPC头像"""
    portraits = [
        ("portrait_professor", "stone_mid", "hair_gray", "skin_dark"),
        ("portrait_rival", "shirt_green", "hair_black", "skin"),
        ("portrait_youngster", "shirt_yellow", "hair_blonde", "skin"),
        ("portrait_lass", "shirt_pink", "hair_brown", "skin"),
        ("portrait_bug_catcher", "shirt_green", "hair_brown", "skin"),
        ("portrait_hiker", "shirt_blue", "hair_brown", "skin_dark"),
        ("portrait_leader", "shirt_gray", "hair_black", "skin_dark"),
    ]
    
    os.makedirs(os.path.join(ASSETS_DIR, "portraits"), exist_ok=True)
    
    for name, shirt, hair, skin in portraits:
        img = Image.new("RGBA", (96, 96), PALETTE["transparent"])
        draw = ImageDraw.Draw(img)
        
        # 背景框
        draw.rounded_rectangle([4, 4, 92, 92], radius=8, fill=PALETTE["poke_blue_light"], outline=PALETTE["poke_blue"], width=3)
        
        # 脸部
        draw.ellipse([24, 28, 72, 76], fill=PALETTE[skin])
        
        # 头发
        draw.ellipse([16, 12, 80, 44], fill=PALETTE[hair])
        
        # 眼睛
        draw.ellipse([34, 44, 42, 52], fill=PALETTE["black"])
        draw.ellipse([54, 44, 62, 52], fill=PALETTE["black"])
        draw.ellipse([36, 46, 40, 50], fill=PALETTE["white"])
        draw.ellipse([56, 46, 60, 50], fill=PALETTE["white"])
        
        # 衣服
        draw.rectangle([24, 76, 72, 92], fill=PALETTE.get(shirt, PALETTE["shirt_blue"]))
        
        img.save(os.path.join(ASSETS_DIR, "portraits", f"{name}.png"))
    
    print(f"Created: {len(portraits)} additional portraits")

def create_trainer_sprites():
    """创建训练师精灵 (简化版，用于战斗开场)"""
    # 创建简化版的训练师精灵
    trainers = [
        ("trainer_rival", "shirt_green", "hair_black"),
        ("trainer_youngster", "shirt_yellow", "hair_blonde"),
        ("trainer_lass", "shirt_pink", "hair_brown"),
        ("trainer_bug_catcher", "shirt_green", "hair_brown"),
        ("trainer_hiker", "shirt_blue", "hair_brown"),
        ("trainer_leader", "shirt_gray", "hair_black"),
    ]
    
    os.makedirs(os.path.join(ASSETS_DIR, "trainers"), exist_ok=True)
    
    for name, shirt, hair in trainers:
        img = Image.new("RGBA", (96, 128), PALETTE["transparent"])
        draw = ImageDraw.Draw(img)
        
        # 身体
        draw.rectangle([28, 64, 68, 120], fill=PALETTE.get(shirt, PALETTE["shirt_blue"]))
        
        # 头
        draw.ellipse([32, 24, 64, 56], fill=PALETTE["skin"])
        
        # 头发
        draw.ellipse([28, 12, 68, 36], fill=PALETTE[hair])
        
        # 眼睛
        draw.ellipse([38, 36, 44, 42], fill=PALETTE["black"])
        draw.ellipse([52, 36, 58, 42], fill=PALETTE["black"])
        
        img.save(os.path.join(ASSETS_DIR, "trainers", f"{name}.png"))
    
    print(f"Created: {len(trainers)} trainer sprites")

def main():
    print("=" * 60)
    print("Emerald P0 素材生成 - 宝可梦风格")
    print("=" * 60)
    
    # 创建目录
    for d in ["ui", "battle", "objects", "portraits", "trainers"]:
        os.makedirs(os.path.join(ASSETS_DIR, d), exist_ok=True)
    for d in ["trainers", "events", "dialogue"]:
        os.makedirs(os.path.join(DATA_DIR, d), exist_ok=True)
    
    print("\n[战斗UI]")
    create_battle_ui_skin()
    create_status_icons()
    create_battle_mon_frames()
    
    print("\n[战斗特效]")
    create_fx_hit()
    create_fx_poison()
    create_fx_buff()
    
    print("\n[交互物件]")
    create_interactive_objects()
    create_ground_item_icons()
    
    print("\n[数据配置]")
    create_trainers_data()
    create_events_data()
    create_trainer_dialogues()
    
    print("\n[额外头像和精灵]")
    create_additional_portraits()
    create_trainer_sprites()
    
    print("\n" + "=" * 60)
    print("P0 素材生成完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()
