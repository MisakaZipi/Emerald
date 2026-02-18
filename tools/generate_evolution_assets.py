#!/usr/bin/env python3
"""
生成进化形态怪物、女主角精灵和缺失的NPC头像
"""

from PIL import Image, ImageDraw
import os
import math

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DATA_DIR = os.path.join(BASE_DIR, "data")

# 调色板
PALETTE = {
    "transparent": (0, 0, 0, 0),
    "black": (33, 33, 33, 255),
    "white": (255, 255, 255, 255),
    
    # 草系
    "grass_body": (139, 195, 74, 255),
    "grass_dark": (104, 159, 56, 255),
    "grass_light": (197, 225, 165, 255),
    "leaf_dark": (67, 160, 71, 255),
    
    # 火系
    "fire_body": (255, 138, 101, 255),
    "fire_dark": (244, 81, 30, 255),
    "fire_light": (255, 204, 188, 255),
    "flame": (255, 193, 7, 255),
    
    # 水系
    "water_body": (100, 181, 246, 255),
    "water_dark": (25, 118, 210, 255),
    "water_light": (187, 222, 251, 255),
    
    # 虫系
    "bug_body": (174, 213, 129, 255),
    "bug_dark": (104, 159, 56, 255),
    
    # 一般系
    "fur_body": (255, 245, 238, 255),
    "fur_dark": (215, 204, 200, 255),
    "fur_brown": (161, 136, 127, 255),
    
    # 岩石系
    "rock_body": (161, 136, 127, 255),
    "rock_dark": (121, 85, 72, 255),
    "rock_light": (215, 204, 200, 255),
    
    # 飞行系
    "wing": (224, 224, 224, 255),
    "wing_dark": (158, 158, 158, 255),
    
    # 角色颜色
    "skin": (255, 224, 178, 255),
    "skin_dark": (224, 172, 105, 255),
    "hair_black": (33, 33, 33, 255),
    "hair_brown": (121, 85, 72, 255),
    "hair_blonde": (255, 241, 118, 255),
    "hair_pink": (244, 143, 177, 255),
    "shirt_red": (229, 57, 53, 255),
    "shirt_blue": (30, 136, 229, 255),
    "shirt_green": (67, 160, 71, 255),
    "shirt_pink": (244, 143, 177, 255),
    "shirt_purple": (171, 71, 188, 255),
    "pants": (66, 66, 66, 255),
    "shoes": (33, 33, 33, 255),
}

def create_monster_sprite(monster_id, name, body_color, detail_color, features):
    """通用怪物生成器"""
    # 正面 64x64
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 身体
    draw.ellipse([12, 20, 52, 56], fill=PALETTE[body_color])
    draw.ellipse([16, 24, 48, 48], fill=PALETTE[detail_color])
    
    # 眼睛
    draw.ellipse([22, 28, 30, 36], fill=PALETTE["black"])
    draw.ellipse([34, 28, 42, 36], fill=PALETTE["black"])
    draw.ellipse([24, 30, 28, 34], fill=PALETTE["white"])
    draw.ellipse([36, 30, 40, 34], fill=PALETTE["white"])
    
    # 特征
    if "leaf" in features:
        draw.polygon([(32, 8), (24, 20), (32, 16), (40, 20)], fill=PALETTE["leaf_dark"])
    if "fire" in features:
        draw.polygon([(32, 6), (26, 18), (32, 14), (38, 18)], fill=PALETTE["flame"])
    if "water" in features:
        draw.ellipse([28, 8, 36, 16], fill=PALETTE["water_light"])
    if "wing" in features:
        draw.polygon([(8, 24), (20, 30), (8, 36)], fill=PALETTE["wing"])
        draw.polygon([(56, 24), (44, 30), (56, 36)], fill=PALETTE["wing"])
    if "cocoon" in features:
        draw.ellipse([16, 16, 48, 48], fill=PALETTE["bug_body"])
    if "big" in features:
        draw.ellipse([8, 16, 56, 56], fill=PALETTE[body_color])
    
    front.save(os.path.join(ASSETS_DIR, "monsters", f"{monster_id}_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw.ellipse([12, 20, 52, 56], fill=PALETTE[body_color])
    draw.ellipse([16, 24, 48, 48], fill=PALETTE[detail_color])
    
    if "leaf" in features:
        draw.polygon([(32, 10), (24, 18), (32, 14), (40, 18)], fill=PALETTE["leaf_dark"])
    if "fire" in features:
        draw.polygon([(32, 8), (28, 16), (32, 12), (36, 16)], fill=PALETTE["flame"])
    if "wing" in features:
        draw.polygon([(8, 20), (20, 26), (8, 32)], fill=PALETTE["wing_dark"])
        draw.polygon([(56, 20), (44, 26), (56, 32)], fill=PALETTE["wing_dark"])
    
    back.save(os.path.join(ASSETS_DIR, "monsters", f"{monster_id}_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw.ellipse([4, 8, 28, 28], fill=PALETTE[body_color])
    draw.ellipse([8, 12, 24, 24], fill=PALETTE[detail_color])
    draw.ellipse([10, 14, 14, 18], fill=PALETTE["black"])
    draw.ellipse([18, 14, 22, 18], fill=PALETTE["black"])
    
    if "leaf" in features:
        draw.polygon([(16, 4), (12, 10), (16, 8), (20, 10)], fill=PALETTE["leaf_dark"])
    if "fire" in features:
        draw.polygon([(16, 4), (12, 10), (16, 6), (20, 10)], fill=PALETTE["flame"])
    
    icon.save(os.path.join(ASSETS_DIR, "monsters", f"{monster_id}_icon.png"))
    print(f"Created: {monster_id} sprites")

def create_all_evolution_monsters():
    """创建所有进化形态怪物"""
    monsters = [
        # 草系进化链
        ("m002_bloomster", "花叶兽", "grass_body", "grass_light", ["leaf", "big"]),
        ("m003_titanbloom", "巨花皇", "grass_dark", "grass_body", ["leaf", "big"]),
        # 火系进化链
        ("m005_inferbear", "烈焰熊", "fire_body", "fire_light", ["fire", "big"]),
        ("m006_volcanic_bear", "火山巨熊", "fire_dark", "fire_body", ["fire", "big"]),
        # 水系进化链
        ("m008_aquador", "水灵兽", "water_body", "water_light", ["water", "big"]),
        ("m009_hydrotitan", "海洋泰坦", "water_dark", "water_body", ["water", "big"]),
        # 虫系进化链
        ("m011_cocoon", "茧蛹", "bug_body", "bug_dark", ["cocoon"]),
        ("m012_butterfly", "幻彩蝶", "bug_body", "grass_light", ["wing"]),
        # 一般系进化链
        ("m014_furbeast", "狂暴兽", "fur_brown", "fur_dark", ["big"]),
        # 岩石系进化链
        ("m016_rockgolem", "岩石巨像", "rock_body", "rock_light", ["big"]),
    ]
    
    for m in monsters:
        create_monster_sprite(*m)

def create_hero_female():
    """创建女主角精灵"""
    frame_w, frame_h = 16, 24
    cols, rows = 3, 4
    img = Image.new("RGBA", (frame_w * cols, frame_h * rows), PALETTE["transparent"])
    
    def draw_pixel(x, y, color):
        if 0 <= x < img.width and 0 <= y < img.height:
            img.putpixel((x, y), PALETTE.get(color, PALETTE["transparent"]))
    
    def draw_frame(fx, fy, pixels):
        base_x = fx * frame_w
        base_y = fy * frame_h
        for y, row in enumerate(pixels):
            for x, color in enumerate(row):
                if color:
                    draw_pixel(base_x + x, base_y + y, color)
    
    def make_frame(facing, frame_idx):
        """frame_idx: 0=站立, 1=左步, 2=右步"""
        pixels = [[None]*16 for _ in range(24)]
        
        # 鞋子
        for x in range(4, 7):
            pixels[20][x] = "shoes"
        for x in range(9, 12):
            pixels[20][x] = "shoes"
        
        # 裤子/裙子
        for y in range(14, 20):
            for x in range(3, 13):
                pixels[y][x] = "pants"
        
        # 身体/衣服 - 粉色上衣
        for y in range(6, 14):
            for x in range(3, 13):
                pixels[y][x] = "shirt_pink"
        
        # 脸部
        for y in range(2, 8):
            for x in range(5, 11):
                pixels[y][x] = "skin"
        
        # 头发 - 棕色长发
        for x in range(3, 13):
            pixels[0][x] = "hair_brown"
            pixels[1][x] = "hair_brown"
        for y in range(2, 8):
            pixels[y][3] = pixels[y][12] = "hair_brown"
        pixels[7][4] = pixels[7][11] = "hair_brown"
        
        # 眼睛
        pixels[5][6] = pixels[5][9] = "black"
        
        # 行走动画
        if frame_idx == 1:
            pixels[18][3] = pixels[19][3] = pixels[20][3] = "pants"
        elif frame_idx == 2:
            pixels[18][11] = pixels[19][11] = pixels[20][11] = "pants"
        
        return pixels
    
    directions = ["down", "left", "right", "up"]
    for row, facing in enumerate(directions):
        for col in range(3):
            frame = make_frame(facing, col)
            draw_frame(col, row, frame)
    
    output_path = os.path.join(ASSETS_DIR, "characters", "hero_female.png")
    img.save(output_path)
    print(f"Created: hero_female.png")

def create_missing_portraits():
    """创建缺失的NPC头像"""
    portraits = [
        ("portrait_shopkeeper", "shirt_red", "hair_brown", "skin"),
        ("portrait_nurse", "shirt_red", "hair_black", "skin"),
    ]
    
    os.makedirs(os.path.join(ASSETS_DIR, "portraits"), exist_ok=True)
    
    for name, shirt, hair, skin in portraits:
        img = Image.new("RGBA", (96, 96), PALETTE["transparent"])
        draw = ImageDraw.Draw(img)
        
        # 背景框
        draw.rounded_rectangle([4, 4, 92, 92], radius=8, fill=PALETTE["shirt_blue"], outline=PALETTE["shirt_blue"], width=3)
        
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
    
    print(f"Created: {len(portraits)} missing portraits")

def create_audio_config():
    """创建音频配置文件"""
    os.makedirs(os.path.join(ASSETS_DIR, "audio", "bgm"), exist_ok=True)
    os.makedirs(os.path.join(ASSETS_DIR, "audio", "sfx"), exist_ok=True)
    
    bgm = [
        {
            "id": "town_theme",
            "file": "assets/audio/bgm/town_theme.ogg",
            "loop_start": 0.0,
            "loop_end": 48.0,
            "description": "城镇背景音乐"
        },
        {
            "id": "route_theme",
            "file": "assets/audio/bgm/route_theme.ogg",
            "loop_start": 0.0,
            "loop_end": 64.0,
            "description": "道路背景音乐"
        },
        {
            "id": "battle_theme",
            "file": "assets/audio/bgm/battle_theme.ogg",
            "loop_start": 0.0,
            "loop_end": 56.0,
            "description": "战斗背景音乐"
        },
        {
            "id": "victory_theme",
            "file": "assets/audio/bgm/victory_theme.ogg",
            "loop_start": 0.0,
            "loop_end": 16.0,
            "description": "胜利背景音乐（不循环）"
        },
        {
            "id": "gym_theme",
            "file": "assets/audio/bgm/gym_theme.ogg",
            "loop_start": 0.0,
            "loop_end": 72.0,
            "description": "道馆战背景音乐"
        }
    ]
    
    sfx = [
        {"id": "step_grass", "file": "assets/audio/sfx/step_grass.wav", "description": "草地脚步声"},
        {"id": "step_dirt", "file": "assets/audio/sfx/step_dirt.wav", "description": "土地脚步声"},
        {"id": "open_door", "file": "assets/audio/sfx/open_door.wav", "description": "开门声"},
        {"id": "menu_confirm", "file": "assets/audio/sfx/menu_confirm.wav", "description": "菜单确认"},
        {"id": "menu_cancel", "file": "assets/audio/sfx/menu_cancel.wav", "description": "菜单取消"},
        {"id": "menu_select", "file": "assets/audio/sfx/menu_select.wav", "description": "菜单选择"},
        {"id": "capture", "file": "assets/audio/sfx/capture.wav", "description": "捕捉成功"},
        {"id": "capture_fail", "file": "assets/audio/sfx/capture_fail.wav", "description": "捕捉失败"},
        {"id": "ball_throw", "file": "assets/audio/sfx/ball_throw.wav", "description": "扔球"},
        {"id": "ball_shake", "file": "assets/audio/sfx/ball_shake.wav", "description": "球摇晃"},
        {"id": "level_up", "file": "assets/audio/sfx/level_up.wav", "description": "升级"},
        {"id": "exp_gain", "file": "assets/audio/sfx/exp_gain.wav", "description": "获得经验"},
        {"id": "item_get", "file": "assets/audio/sfx/item_get.wav", "description": "获得道具"},
        {"id": "chest_open", "file": "assets/audio/sfx/chest_open.wav", "description": "打开宝箱"},
        {"id": "save_game", "file": "assets/audio/sfx/save_game.wav", "description": "保存游戏"},
    ]
    
    import json
    with open(os.path.join(DATA_DIR, "audio_config.json"), "w", encoding="utf-8") as f:
        json.dump({"bgm": bgm, "sfx": sfx}, f, indent=2, ensure_ascii=False)
    
    print("Created: audio_config.json")

def create_quests_data():
    """创建任务/剧情数据"""
    import json
    os.makedirs(os.path.join(DATA_DIR, "quests"), exist_ok=True)
    
    quests = [
        {
            "id": "quest_first_steps",
            "name": "第一次出发",
            "description": "从妈妈那里获得祝福，开始你的冒险之旅",
            "steps": [
                {"id": "talk_to_mom", "type": "talk", "target": "npc_mom", "description": "与妈妈对话"},
                {"id": "leave_town", "type": "enter_map", "target": "map_route_01", "description": "离开城镇"}
            ],
            "rewards": [
                {"type": "item", "item_id": "potion", "count": 5}
            ]
        },
        {
            "id": "quest_starter_choice",
            "name": "选择伙伴",
            "description": "从大木博士那里获得你的第一只怪物",
            "steps": [
                {"id": "visit_lab", "type": "enter_map", "target": "map_lab", "description": "前往博士的研究所"},
                {"id": "talk_to_professor", "type": "talk", "target": "npc_professor", "description": "与博士对话"},
                {"id": "choose_starter", "type": "choose_monster", "description": "选择你的初始怪物"}
            ],
            "rewards": [
                {"type": "monster", "monster_id": "m001_sprouty", "level": 5}
            ]
        },
        {
            "id": "quest_rival_challenge",
            "name": "宿敌的挑战",
            "description": "在1号道路击败你的宿敌小绿",
            "steps": [
                {"id": "meet_rival", "type": "trigger_event", "target": "event_rival_first_battle", "description": "与宿敌相遇"},
                {"id": "defeat_rival", "type": "win_battle", "target": "trainer_rival_1", "description": "击败宿敌"}
            ],
            "rewards": [
                {"type": "exp", "amount": 100}
            ]
        },
        {
            "id": "quest_first_badge",
            "name": "第一个徽章",
            "description": "挑战岩石系道馆，获得第一个徽章",
            "steps": [
                {"id": "reach_gym", "type": "enter_map", "target": "map_gym", "description": "到达道馆"},
                {"id": "defeat_trainers", "type": "win_battles", "count": 3, "description": "击败道馆内的训练师"},
                {"id": "defeat_leader", "type": "win_battle", "target": "trainer_leader_brock", "description": "击败道馆首领"}
            ],
            "rewards": [
                {"type": "badge", "badge_id": "badge_rock"},
                {"type": "money", "amount": 2000}
            ]
        },
        {
            "id": "quest_catch_monster",
            "name": "捕捉训练",
            "description": "使用怪兽球捕捉一只野生怪物",
            "steps": [
                {"id": "get_balls", "type": "obtain_item", "item_id": "monster_ball", "count": 5, "description": "获得怪兽球"},
                {"id": "catch_monster", "type": "catch_monster", "description": "捕捉野生怪物"}
            ],
            "rewards": [
                {"type": "item", "item_id": "monster_ball", "count": 10}
            ]
        }
    ]
    
    with open(os.path.join(DATA_DIR, "quests", "quests.json"), "w", encoding="utf-8") as f:
        json.dump(quests, f, indent=2, ensure_ascii=False)
    
    print("Created: quests.json")

def main():
    print("=" * 60)
    print("生成进化形态和缺失素材")
    print("=" * 60)
    
    create_all_evolution_monsters()
    create_hero_female()
    create_missing_portraits()
    create_audio_config()
    create_quests_data()
    
    print("\n" + "=" * 60)
    print("完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()
