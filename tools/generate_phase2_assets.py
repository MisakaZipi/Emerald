#!/usr/bin/env python3
"""
Emerald 项目第二阶段素材生成脚本 - 超额交付版
包含：扩展瓦片集、多地图、多NPC、多怪物、完整物品系统
"""

from PIL import Image, ImageDraw
import json
import os
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DATA_DIR = os.path.join(BASE_DIR, "data")

# 扩展调色板
PALETTE = {
    "transparent": (0, 0, 0, 0),
    "black": (33, 33, 33, 255),
    "white": (255, 255, 255, 255),
    
    # 草地绿系
    "grass_light": (156, 204, 101, 255),
    "grass_mid": (124, 179, 66, 255),
    "grass_dark": (85, 139, 47, 255),
    "grass_deep": (51, 105, 30, 255),
    
    # 花朵/点缀
    "flower_pink": (244, 143, 177, 255),
    "flower_red": (239, 83, 80, 255),
    "flower_yellow": (255, 238, 88, 255),
    "flower_white": (255, 255, 255, 255),
    "flower_purple": (186, 104, 200, 255),
    
    # 土壤/道路
    "dirt_light": (188, 170, 164, 255),
    "dirt_mid": (161, 136, 127, 255),
    "dirt_dark": (121, 85, 72, 255),
    "stone_light": (224, 224, 224, 255),
    "stone_mid": (189, 189, 189, 255),
    "stone_dark": (117, 117, 117, 255),
    
    # 水系
    "water_light": (129, 212, 250, 255),
    "water_mid": (66, 165, 245, 255),
    "water_deep": (25, 118, 210, 255),
    "water_foam": (187, 222, 251, 255),
    
    # 树木/自然
    "trunk": (141, 110, 99, 255),
    "trunk_dark": (93, 64, 55, 255),
    "leaf_light": (174, 213, 129, 255),
    "leaf_mid": (139, 195, 74, 255),
    "leaf_dark": (104, 159, 56, 255),
    "bush": (67, 160, 71, 255),
    
    # 建筑/木制品
    "wood_light": (239, 235, 233, 255),
    "wood_mid": (215, 204, 200, 255),
    "wood_dark": (141, 110, 99, 255),
    "roof_red": (211, 47, 47, 255),
    "roof_brown": (121, 85, 72, 255),
    "brick": (188, 170, 164, 255),
    "wall_beige": (255, 245, 238, 255),
    
    # 室内
    "floor_wood": (188, 170, 164, 255),
    "floor_carpet": (144, 202, 249, 255),
    "wall_paper": (255, 248, 225, 255),
    "furniture": (121, 85, 72, 255),
    "bed_blue": (66, 165, 245, 255),
    "bed_white": (255, 255, 255, 255),
    
    # 角色颜色
    "skin": (255, 224, 178, 255),
    "skin_dark": (224, 172, 105, 255),
    "hair_black": (33, 33, 33, 255),
    "hair_brown": (121, 85, 72, 255),
    "hair_blonde": (255, 241, 118, 255),
    "hair_gray": (189, 189, 189, 255),
    "shirt_red": (229, 57, 53, 255),
    "shirt_blue": (30, 136, 229, 255),
    "shirt_green": (67, 160, 71, 255),
    "shirt_yellow": (253, 216, 53, 255),
    "shirt_purple": (171, 71, 188, 255),
    "pants": (66, 66, 66, 255),
    "shoes": (33, 33, 33, 255),
    "apron": (255, 255, 255, 255),
    
    # 怪物颜色 - Sprouty (草)
    "sprout_body": (139, 195, 74, 255),
    "sprout_dark": (104, 159, 56, 255),
    "sprout_light": (220, 237, 200, 255),
    
    # 怪物颜色 - Embercub (火)
    "fire_body": (255, 138, 101, 255),
    "fire_dark": (244, 81, 30, 255),
    "fire_light": (255, 204, 188, 255),
    "flame": (255, 193, 7, 255),
    
    # 怪物颜色 - Aqualing (水)
    "water_body": (100, 181, 246, 255),
    "water_dark": (25, 118, 210, 255),
    "water_bubble": (187, 222, 251, 255),
    
    # 怪物颜色 - Bugnome (虫)
    "bug_body": (174, 213, 129, 255),
    "bug_shell": (139, 195, 74, 255),
    "bug_dark": (104, 159, 56, 255),
    
    # 怪物颜色 - Furball (一般)
    "fur_body": (255, 245, 238, 255),
    "fur_shadow": (215, 204, 200, 255),
    "fur_ear": (255, 183, 77, 255),
    
    # 怪物颜色 - Rockling (岩石)
    "rock_body": (161, 136, 127, 255),
    "rock_dark": (121, 85, 72, 255),
    "rock_light": (215, 204, 200, 255),
    
    # UI
    "ui_bg": (48, 48, 48, 255),
    "ui_border": (255, 255, 255, 255),
    "ui_border_dark": (150, 150, 150, 255),
    "hp_green": (76, 175, 80, 255),
    "hp_yellow": (255, 193, 7, 255),
    "hp_red": (244, 67, 54, 255),
    "exp_blue": (33, 150, 243, 255),
    
    # 战斗背景
    "sky_top": (66, 165, 245, 255),
    "sky_bottom": (144, 202, 249, 255),
    "grass_bg": (139, 195, 74, 255),
    "grass_dark_bg": (104, 159, 56, 255),
}

def create_extended_tileset():
    """创建扩展瓦片集 - 32x16 布局 (512x256 像素)"""
    tile_size = 16
    tiles_x, tiles_y = 32, 16
    img = Image.new("RGBA", (tile_size * tiles_x, tile_size * tiles_y), PALETTE["transparent"])
    
    def draw_tile(index, pixels):
        tx = index % tiles_x
        ty = index // tiles_x
        base_x = tx * tile_size
        base_y = ty * tile_size
        for y, row in enumerate(pixels):
            for x, color_key in enumerate(row):
                if color_key and color_key in PALETTE:
                    img.putpixel((base_x + x, base_y + y), PALETTE[color_key])
    
    # 第0行 (0-15): 基础地形
    # 0-2: 草地变体
    for i in range(3):
        grass = [["grass_mid"]*16 for _ in range(16)]
        # 添加随机点缀
        for _ in range(5):
            rx, ry = random.randint(0, 15), random.randint(0, 15)
            grass[ry][rx] = "grass_light" if random.random() > 0.5 else "grass_dark"
        draw_tile(i, grass)
    
    # 3: 高草丛
    tall = [["grass_deep"]*16 for _ in range(16)]
    for y in range(4, 12):
        for x in range(2, 14):
            tall[y][x] = "grass_dark"
    draw_tile(3, tall)
    
    # 4-5: 土地路径
    dirt = [["dirt_mid"]*16 for _ in range(16)]
    draw_tile(4, dirt)
    
    dirt_edge = [["dirt_mid"]*16 for _ in range(16)]
    for y in range(8):
        for x in range(16):
            dirt_edge[y][x] = "grass_mid"
    draw_tile(5, dirt_edge)
    
    # 6-7: 树木
    tree_top = [["transparent"]*16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 8
            if (dx*dx)/(7*7) + (dy*dy)/(7*7) < 1:
                tree_top[y][x] = "leaf_mid" if (dx*dx)/(4*4) + (dy*dy)/(4*4) > 0.5 else "leaf_light"
    draw_tile(6, tree_top)
    
    trunk = [["transparent"]*16 for _ in range(16)]
    for y in range(16):
        for x in range(5, 11):
            trunk[y][x] = "trunk" if x < 9 else "trunk_dark"
    draw_tile(7, trunk)
    
    # 8: 水域
    water = [["water_mid"]*16 for _ in range(16)]
    water[4][4] = water[5][5] = "water_light"
    water[12][10] = "water_foam"
    draw_tile(8, water)
    
    # 9-10: 水边缘
    water_edge = [["water_mid"]*16 for _ in range(16)]
    for y in range(4):
        for x in range(16):
            water_edge[y][x] = "grass_mid"
    for x in range(16):
        water_edge[4][x] = "water_foam"
    draw_tile(9, water_edge)
    
    water_edge2 = [["grass_mid"]*16 for _ in range(16)]
    for y in range(12, 16):
        for x in range(16):
            water_edge2[y][x] = "water_mid"
    for x in range(16):
        water_edge2[11][x] = "water_foam"
    draw_tile(10, water_edge2)
    
    # 11: 石板路
    stone = [["stone_mid"]*16 for _ in range(16)]
    for i in range(0, 16, 4):
        for j in range(16):
            stone[j][i] = stone[i][j] = "stone_dark"
    draw_tile(11, stone)
    
    # 12-13: 栅栏
    fence_h = [["transparent"]*16 for _ in range(16)]
    for x in range(16):
        fence_h[6][x] = "wood_mid"
        fence_h[7][x] = "wood_dark"
    fence_h[6][0] = fence_h[6][15] = "wood_dark"
    draw_tile(12, fence_h)
    
    fence_v = [["transparent"]*16 for _ in range(16)]
    for y in range(16):
        fence_v[y][7] = "wood_mid"
        fence_v[y][8] = "wood_dark"
    draw_tile(13, fence_v)
    
    # 14-15: 栅栏拐角
    fence_corner = [["transparent"]*16 for _ in range(16)]
    for x in range(16):
        fence_corner[6][x] = "wood_mid"
        fence_corner[7][x] = "wood_dark"
    for y in range(16):
        fence_corner[y][7] = "wood_mid"
        fence_corner[y][8] = "wood_dark"
    draw_tile(14, fence_corner)
    
    # 路标
    sign = [["transparent"]*16 for _ in range(16)]
    for y in range(4, 12):
        for x in range(4, 12):
            sign[y][x] = "wood_mid"
    for y in range(12, 16):
        sign[y][7] = sign[y][8] = "wood_dark"
    draw_tile(15, sign)
    
    # 第1行 (16-31): 建筑与室内
    # 16-17: 房屋墙/屋顶
    wall = [["wall_beige"]*16 for _ in range(16)]
    for x in range(16):
        wall[0][x] = wall[15][x] = "wood_dark"
    for y in range(16):
        wall[y][0] = wall[y][15] = "wood_dark"
    draw_tile(16, wall)
    
    roof = [["roof_red"]*16 for _ in range(16)]
    for y in range(4, 12):
        for x in range(16):
            if abs(x - 7.5) > (y - 2) * 0.8:
                roof[y][x] = "transparent"
    draw_tile(17, roof)
    
    # 18: 门
    door = [["wood_dark"]*16 for _ in range(16)]
    for y in range(2, 14):
        for x in range(4, 12):
            door[y][x] = "wood_mid"
    door[6][10] = "dirt_light"
    draw_tile(18, door)
    
    # 19-20: 窗户
    window = [["wall_beige"]*16 for _ in range(16)]
    for y in range(4, 12):
        for x in range(4, 12):
            window[y][x] = "sky_bottom"
    for x in range(3, 13):
        window[3][x] = window[12][x] = "wood_dark"
    for y in range(3, 13):
        window[y][3] = window[y][12] = "wood_dark"
    draw_tile(19, window)
    
    # 21-24: 室内地板/墙
    floor_wood = [["floor_wood"]*16 for _ in range(16)]
    for i in range(0, 16, 8):
        for j in range(16):
            floor_wood[j][i] = "wood_mid"
    draw_tile(21, floor_wood)
    
    floor_carpet = [["floor_carpet"]*16 for _ in range(16)]
    draw_tile(22, floor_carpet)
    
    wall_paper = [["wall_paper"]*16 for _ in range(16)]
    for x in range(16):
        wall_paper[0][x] = wall_paper[15][x] = "wood_mid"
    draw_tile(23, wall_paper)
    
    # 25-26: 家具
    table = [["transparent"]*16 for _ in range(16)]
    for y in range(8, 14):
        for x in range(2, 14):
            table[y][x] = "furniture"
    for y in range(6, 8):
        for x in range(4, 12):
            table[y][x] = "furniture"
    draw_tile(25, table)
    
    bed = [["transparent"]*16 for _ in range(16)]
    for y in range(6, 14):
        for x in range(2, 14):
            bed[y][x] = "bed_white"
    for y in range(8, 12):
        for x in range(2, 6):
            bed[y][x] = "bed_blue"
    draw_tile(26, bed)
    
    # 27-28: 书架/柜子
    shelf = [["furniture"]*16 for _ in range(16)]
    for y in range(2, 14, 4):
        for x in range(1, 15):
            shelf[y][x] = "wood_light"
    draw_tile(27, shelf)
    
    # 29-31: 花坛/装饰
    flower_bed = [["dirt_mid"]*16 for _ in range(16)]
    flower_bed[4][4] = flower_bed[4][12] = "flower_red"
    flower_bed[8][8] = "flower_yellow"
    flower_bed[12][4] = flower_bed[12][12] = "flower_purple"
    draw_tile(29, flower_bed)
    
    # 灌木
    bush = [["transparent"]*16 for _ in range(16)]
    for y in range(4, 14):
        for x in range(2, 14):
            dx, dy = x - 7, y - 9
            if dx*dx + dy*dy < 25:
                bush[y][x] = "bush"
    draw_tile(30, bush)
    
    # 石头
    rock = [["transparent"]*16 for _ in range(16)]
    for y in range(6, 12):
        for x in range(4, 12):
            rock[y][x] = "rock_body"
    for y in range(7, 11):
        for x in range(5, 11):
            rock[y][x] = "rock_light"
    draw_tile(31, rock)
    
    # 第2-3行: 更多变体和装饰
    # 继续填充...
    
    output_path = os.path.join(ASSETS_DIR, "tilesets", "overworld.png")
    img.save(output_path)
    print(f"Created: {output_path} ({tiles_x}x{tiles_y} tiles)")
    return img, tiles_x, tiles_y

def create_tileset_data_extended():
    """创建扩展瓦片集元数据"""
    tiles = []
    
    # 基础地形 (0-15)
    base_tags = [
        (["ground", "walkable"], 3),  # 0-2 草地
        (["grass", "encounter"], 1),  # 3 高草丛
        (["ground", "walkable"], 2),  # 4-5 土地
        (["wall", "blocked"], 2),     # 6-7 树木
        (["water", "blocked"], 3),    # 8-10 水域
        (["ground", "walkable"], 1),  # 11 石板
        (["wall", "blocked"], 3),     # 12-14 栅栏
        (["sign", "interactable"], 1), # 15 路标
    ]
    
    idx = 0
    for tags, count in base_tags:
        for _ in range(count):
            tiles.append({"index": idx, "tags": tags})
            idx += 1
    
    # 建筑 (16-31)
    building_tags = [
        (["wall", "blocked"], 2),      # 16-17 墙/屋顶
        (["door", "interactable"], 1), # 18 门
        (["wall", "blocked"], 1),      # 19 窗户
        (["wall", "blocked"], 1),      # 20
        (["ground", "walkable"], 2),   # 21-22 室内地板
        (["wall", "blocked"], 1),      # 23 室内墙
        (["furniture", "blocked"], 2), # 24-25 桌子/床
        (["furniture", "blocked"], 2), # 26-27 书架/柜
        (["ground", "walkable"], 3),   # 28-30 花坛/灌木
        (["wall", "blocked"], 1),      # 31 石头
    ]
    
    for tags, count in building_tags:
        for _ in range(count):
            tiles.append({"index": idx, "tags": tags})
            idx += 1
    
    # 填充到完整32x16
    while idx < 512:
        tiles.append({"index": idx, "tags": ["ground", "walkable"]})
        idx += 1
    
    data = {
        "id": "overworld",
        "tile_size": 16,
        "image": "assets/tilesets/overworld.png",
        "tiles": tiles
    }
    
    output_path = os.path.join(DATA_DIR, "tilesets", "overworld.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_all_maps():
    """创建所有地图"""
    
    # 地图1: 1号道路
    create_route_01()
    
    # 地图2: 主角家室内
    create_house_01()
    
    # 地图3: 商店
    create_shop()
    
    # 地图4: 森林入口
    create_forest_entrance()
    
    # 地图5:  healing_center
    create_healing_center()

def create_route_01():
    """1号道路 - 连接城镇与森林"""
    width, height = 30, 20
    ground = [0] * (width * height)
    decor = [-1] * (width * height)
    
    for y in range(height):
        for x in range(width):
            idx = y * width + x
            
            # 边界树木
            if x == 0 or x == width - 1 or y == 0 or y == height - 1:
                decor[idx] = 6 if (x + y) % 2 == 0 else 7
                continue
            
            # 中央道路
            if 10 <= y <= 14:
                ground[idx] = 4  # 土地路
                # 道路细节
                if x % 7 == 3 and y == 12:
                    decor[idx] = 15  # 路标
            # 两侧草丛
            elif y < 10 or y > 14:
                if random.random() < 0.3:
                    decor[idx] = 3  # 高草丛
                elif random.random() < 0.1:
                    decor[idx] = 30  # 灌木
            
            # 花坛装饰
            if (x, y) in [(5, 8), (24, 16)]:
                decor[idx] = 29
    
    data = {
        "id": "map_route_01",
        "name": "1号道路",
        "size": [width, height],
        "tileset": "overworld",
        "spawn": [1, 12],
        "layers": [
            {"name": "ground", "type": "tile", "data": ground},
            {"name": "decor", "type": "tile", "data": decor}
        ],
        "events": [
            {"id": "ev_route_sign", "type": "sign", "pos": [3, 12], "text": "1号道路 - 前往翡翠森林。小心野生的怪物！"},
            {"id": "ev_trainer_hint", "type": "npc", "pos": [15, 11], "npc_id": "npc_trainer_green"},
        ],
        "exits": [
            {"to": "map_town_01", "from": [0, 12], "to_pos": [22, 16]},
            {"to": "map_forest_entrance", "from": [29, 12], "to_pos": [1, 8]}
        ]
    }
    
    with open(os.path.join(DATA_DIR, "maps", "map_route_01.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Created: map_route_01.json")

def create_house_01():
    """主角家室内"""
    width, height = 16, 12
    ground = [22] * (width * height)  # 地毯地板
    decor = [-1] * (width * height)
    
    for y in range(height):
        for x in range(width):
            idx = y * width + x
            
            # 墙壁
            if y < 3:
                decor[idx] = 23
            # 家具
            elif y == 5 and 2 <= x <= 5:
                decor[idx] = 26  # 床
            elif y == 8 and 8 <= x <= 13:
                decor[idx] = 25  # 桌子
            elif y == 4 and x == 12:
                decor[idx] = 27  # 书架
            # 门
            elif y == 11 and 7 <= x <= 8:
                decor[idx] = 18
    
    data = {
        "id": "map_house_01",
        "name": "主角的家",
        "size": [width, height],
        "tileset": "overworld",
        "spawn": [7, 9],
        "layers": [
            {"name": "ground", "type": "tile", "data": ground},
            {"name": "decor", "type": "tile", "data": decor}
        ],
        "events": [
            {"id": "ev_bed", "type": "sign", "pos": [3, 5], "text": "一张舒适的床。休息一下吧。"},
            {"id": "ev_bookshelf", "type": "sign", "pos": [12, 4], "text": "书架上放着《怪物训练师入门》和《世界地图册》。"},
        ],
        "exits": [
            {"to": "map_town_01", "from": [7, 11], "to_pos": [4, 14]},
            {"to": "map_town_01", "from": [8, 11], "to_pos": [5, 14]}
        ]
    }
    
    with open(os.path.join(DATA_DIR, "maps", "map_house_01.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Created: map_house_01.json")

def create_shop():
    """道具商店"""
    width, height = 14, 10
    ground = [21] * (width * height)  # 木地板
    decor = [-1] * (width * height)
    
    for y in range(height):
        for x in range(width):
            idx = y * width + x
            
            if y < 2:
                decor[idx] = 23  # 墙
            elif y == 4 and 2 <= x <= 5:
                decor[idx] = 25  # 柜台
            elif y == 3 and x == 10:
                decor[idx] = 27  # 货架
            elif y == 9 and 6 <= x <= 7:
                decor[idx] = 18  # 门
    
    data = {
        "id": "map_shop_01",
        "name": "友好商店",
        "size": [width, height],
        "tileset": "overworld",
        "spawn": [6, 7],
        "layers": [
            {"name": "ground", "type": "tile", "data": ground},
            {"name": "decor", "type": "tile", "data": decor}
        ],
        "events": [
            {"id": "ev_shopkeeper", "type": "npc", "pos": [3, 4], "npc_id": "npc_shopkeeper"},
            {"id": "ev_shop_welcome", "type": "sign", "pos": [6, 6], "text": "欢迎光临！需要些什么？"},
        ],
        "exits": [
            {"to": "map_town_01", "from": [6, 9], "to_pos": [18, 10]},
            {"to": "map_town_01", "from": [7, 9], "to_pos": [19, 10]}
        ]
    }
    
    with open(os.path.join(DATA_DIR, "maps", "map_shop_01.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Created: map_shop_01.json")

def create_forest_entrance():
    """森林入口"""
    width, height = 20, 16
    ground = [0] * (width * height)
    decor = [-1] * (width * height)
    
    for y in range(height):
        for x in range(width):
            idx = y * width + x
            
            # 密集树林
            if x < 3 or x > width - 4 or y < 2 or y > height - 3:
                decor[idx] = 6 if random.random() > 0.3 else 7
            # 中央小径
            elif 6 <= y <= 9:
                ground[idx] = 4  # 土地
            # 两侧高草丛
            else:
                if random.random() < 0.4:
                    decor[idx] = 3  # 高草丛
    
    data = {
        "id": "map_forest_entrance",
        "name": "翡翠森林入口",
        "size": [width, height],
        "tileset": "overworld",
        "spawn": [2, 8],
        "layers": [
            {"name": "ground", "type": "tile", "data": ground},
            {"name": "decor", "type": "tile", "data": decor}
        ],
        "events": [
            {"id": "ev_forest_warning", "type": "sign", "pos": [4, 6], "text": "前方翡翠森林。据说深处栖息着稀有的怪物..."},
        ],
        "exits": [
            {"to": "map_route_01", "from": [0, 8], "to_pos": [28, 12]}
        ]
    }
    
    with open(os.path.join(DATA_DIR, "maps", "map_forest_entrance.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Created: map_forest_entrance.json")

def create_healing_center():
    """治疗中心"""
    width, height = 16, 12
    ground = [21] * (width * height)
    decor = [-1] * (width * height)
    
    for y in range(height):
        for x in range(width):
            idx = y * width + x
            
            if y < 3:
                decor[idx] = 23
            elif y == 5 and 6 <= x <= 9:
                decor[idx] = 25  # 治疗台
            elif y == 9 and 7 <= x <= 8:
                decor[idx] = 18  # 门
    
    data = {
        "id": "map_healing_center",
        "name": "怪物中心",
        "size": [width, height],
        "tileset": "overworld",
        "spawn": [7, 8],
        "layers": [
            {"name": "ground", "type": "tile", "data": ground},
            {"name": "decor", "type": "tile", "data": decor}
        ],
        "events": [
            {"id": "ev_nurse", "type": "npc", "pos": [8, 4], "npc_id": "npc_nurse"},
        ],
        "exits": [
            {"to": "map_town_01", "from": [7, 9], "to_pos": [15, 8]},
            {"to": "map_town_01", "from": [8, 9], "to_pos": [16, 8]}
        ]
    }
    
    with open(os.path.join(DATA_DIR, "maps", "map_healing_center.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Created: map_healing_center.json")

def create_npc_sprite(filename, colors):
    """通用NPC生成器"""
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
    
    def make_frame(facing, frame_idx, cols_dict):
        pixels = [[None]*16 for _ in range(24)]
        
        # 鞋子
        for x in range(4, 7):
            pixels[20][x] = "shoes"
        for x in range(9, 12):
            pixels[20][x] = "shoes"
        
        # 裤子/裙子
        pant_color = cols_dict.get("pants", "pants")
        for y in range(14, 20):
            for x in range(3, 13):
                pixels[y][x] = pant_color
        
        # 上身
        shirt_color = cols_dict.get("shirt", "shirt_blue")
        for y in range(6, 14):
            for x in range(4, 12):
                pixels[y][x] = shirt_color
        
        # 脸部
        for y in range(2, 8):
            for x in range(5, 11):
                pixels[y][x] = cols_dict.get("skin", "skin")
        
        # 头发
        hair_color = cols_dict.get("hair", "hair_brown")
        for x in range(3, 13):
            pixels[0][x] = hair_color
            pixels[1][x] = hair_color
        for y in range(2, 6):
            pixels[y][3] = pixels[y][12] = hair_color
        
        # 眼睛
        pixels[5][6] = pixels[5][9] = "black"
        
        return pixels
    
    for row in range(4):
        for col in range(3):
            frame = make_frame(row, col, colors)
            draw_frame(col, row, frame)
    
    output_path = os.path.join(ASSETS_DIR, "characters", filename)
    img.save(output_path)
    print(f"Created: {filename}")

def create_all_npcs():
    """创建所有NPC"""
    npc_configs = [
        ("npc_villager_01.png", {"shirt": "shirt_green", "pants": "dirt_mid", "hair": "hair_blonde"}),
        ("npc_villager_02.png", {"shirt": "shirt_yellow", "pants": "pants", "hair": "hair_gray"}),
        ("npc_shopkeeper.png", {"shirt": "shirt_red", "pants": "apron", "hair": "hair_brown"}),
        ("npc_nurse.png", {"shirt": "shirt_red", "pants": "white", "hair": "hair_black"}),
        ("npc_trainer_green.png", {"shirt": "shirt_green", "pants": "pants", "hair": "hair_black"}),
        ("npc_old_man.png", {"shirt": "stone_mid", "pants": "dirt_dark", "hair": "hair_gray"}),
    ]
    
    for filename, colors in npc_configs:
        create_npc_sprite(filename, colors)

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
        draw.polygon([(20, 16), (12, 24), (18, 20), (24, 18)], fill=PALETTE["leaf_mid"])
        draw.polygon([(44, 16), (52, 24), (46, 20), (40, 18)], fill=PALETTE["leaf_mid"])
    if "fire" in features:
        draw.polygon([(32, 6), (26, 18), (32, 14), (38, 18)], fill=PALETTE["flame"])
    if "water" in features:
        draw.ellipse([28, 8, 36, 16], fill=PALETTE["water_bubble"])
    if "shell" in features:
        draw.ellipse([16, 32, 24, 40], fill=PALETTE["rock_body"])
        draw.ellipse([40, 32, 48, 40], fill=PALETTE["rock_body"])
    if "fur" in features:
        for i in range(3):
            draw.ellipse([10 + i*15, 36, 18 + i*15, 44], fill=PALETTE["fur_body"])
    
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

def create_all_monsters():
    """创建所有怪物"""
    monsters = [
        ("m001_sprouty", "苗苗", "sprout_body", "sprout_light", ["leaf"]),
        ("m002_embercub", "小火熊", "fire_body", "fire_light", ["fire"]),
        ("m003_aqualing", "小水灵", "water_body", "water_bubble", ["water"]),
        ("m004_bugnome", "虫虫", "bug_body", "bug_shell", ["shell"]),
        ("m005_furball", "毛球", "fur_body", "fur_shadow", ["fur"]),
        ("m006_rockling", "小石怪", "rock_body", "rock_light", ["shell"]),
    ]
    
    for m in monsters:
        create_monster_sprite(*m)

def create_extended_item_icons():
    """创建扩展物品图标 (16x16 每格)"""
    # 16x8 布局 = 128 个物品槽位
    img = Image.new("RGBA", (256, 128), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    items = [
        # 恢复类 (0-7)
        ("potion", "red_rect"),      # 0: 伤药
        ("super_potion", "orange_rect"),  # 1: 好伤药
        ("hyper_potion", "pink_rect"),    # 2: 厉害伤药
        ("max_potion", "purple_rect"),    # 3: 全满药
        ("revive", "blue_plus"),     # 4: 复活药
        ("full_restore", "rainbow"), # 5: 全复药
        ("berry", "pink_circle"),    # 6: 树果
        ("energy_root", "brown_rect"),    # 7: 元气根
        
        # 捕捉类 (8-11)
        ("monster_ball", "ball"),    # 8: 怪兽球
        ("great_ball", "blue_ball"), # 9: 超级球
        ("ultra_ball", "yellow_ball"),   # 10: 高级球
        ("master_ball", "purple_ball"),  # 11: 大师球
        
        # 战斗增强 (12-15)
        ("x_attack", "red_x"),       # 12: 力量强化
        ("x_defense", "blue_shield"), # 13: 防御强化
        ("x_speed", "yellow_bolt"),  # 14: 速度强化
        ("x_special", "green_star"), # 15: 特攻强化
        
        # 关键道具 (16-23)
        ("town_map", "map"),         # 16: 城镇地图
        ("bicycle", "bike"),         # 17: 自行车
        ("fishing_rod", "rod"),      # 18: 钓竿
        ("itemfinder", "radar"),     # 19: 道具探测器
        ("key", "key"),              # 20: 钥匙
        ("coin_case", "coin"),       # 21: 代币盒
        ("poke_flute", "flute"),     # 22: 宝可梦之笛
        ("old_amber", "amber"),      # 23: 秘密琥珀
        
        # 进化石 (24-29)
        ("fire_stone", "red_gem"),   # 24: 火之石
        ("water_stone", "blue_gem"), # 25: 水之石
        ("thunder_stone", "yellow_gem"), # 26: 雷之石
        ("leaf_stone", "green_gem"), # 27: 叶之石
        ("moon_stone", "gray_gem"),  # 28: 月之石
        ("sun_stone", "orange_gem"), # 29: 日之石
        
        # TM/HM (30-31)
        ("tm_normal", "yellow_disc"), # 30: 招式学习器
        ("hm_water", "blue_disc"),   # 31: 秘传机
    ]
    
    for idx, (name, style) in enumerate(items):
        cx = (idx % 16) * 16 + 8
        cy = (idx // 16) * 16 + 8
        
        if "rect" in style:
            color = style.split("_")[0]
            color_map = {
                "red": "shirt_red", "orange": "hp_yellow", "pink": "flower_pink",
                "purple": "shirt_purple", "blue": "water_mid", "brown": "trunk"
            }
            draw.rectangle([cx-4, cy-6, cx+4, cy+6], fill=PALETTE.get(color_map.get(color), "white"))
        elif "ball" in style:
            draw.ellipse([cx-6, cy-6, cx+6, cy+6], fill=PALETTE["white"], outline=PALETTE["black"])
            if "blue" in style:
                draw.arc([cx-6, cy-6, cx+6, cy+6], 0, 180, fill=PALETTE["water_mid"], width=4)
            elif "yellow" in style:
                draw.arc([cx-6, cy-6, cx+6, cy+6], 0, 180, fill=PALETTE["hp_yellow"], width=4)
            elif "purple" in style:
                draw.arc([cx-6, cy-6, cx+6, cy+6], 0, 180, fill=PALETTE["shirt_purple"], width=4)
            else:
                draw.arc([cx-6, cy-6, cx+6, cy+6], 0, 180, fill=PALETTE["shirt_red"], width=4)
        elif "circle" in style:
            draw.ellipse([cx-5, cy-5, cx+5, cy+5], fill=PALETTE["flower_pink"])
        elif "gem" in style:
            color = style.split("_")[0]
            color_map = {"red": "shirt_red", "blue": "water_mid", "yellow": "hp_yellow",
                        "green": "leaf_mid", "gray": "stone_mid", "orange": "fire_body"}
            points = [(cx, cy-6), (cx+5, cy), (cx, cy+6), (cx-5, cy)]
            draw.polygon(points, fill=PALETTE.get(color_map.get(color), "white"))
        elif "disc" in style:
            color = style.split("_")[0]
            color_map = {"yellow": "hp_yellow", "blue": "water_mid"}
            draw.ellipse([cx-6, cy-6, cx+6, cy+6], fill=PALETTE.get(color_map.get(color), "white"))
            draw.ellipse([cx-2, cy-2, cx+2, cy+2], fill=PALETTE["black"])
        elif style == "key":
            draw.rectangle([cx-2, cy-4, cx+2, cy+4], fill=PALETTE["hp_yellow"])
            draw.rectangle([cx+2, cy-2, cx+5, cy], fill=PALETTE["hp_yellow"])
        elif style == "coin":
            draw.ellipse([cx-5, cy-5, cx+5, cy+5], fill=PALETTE["hp_yellow"])
            draw.text([cx-2, cy-3], "$", fill=PALETTE["black"])
        elif style == "map":
            draw.rectangle([cx-5, cy-5, cx+5, cy+5], fill=PALETTE["dirt_light"])
            draw.line([cx-3, cy-3, cx+3, cy+3], fill=PALETTE["leaf_dark"])
    
    img.save(os.path.join(ASSETS_DIR, "ui", "icons_items.png"))
    print("Created: icons_items.png (extended)")

def create_item_data_extended():
    """创建扩展物品数据"""
    items = [
        # 恢复类
        {"id": "potion", "name": "伤药", "name_en": "Potion", "type": "consumable", "desc": "恢复一只怪物 20 HP。", "price": 100, "effects": [{"type": "heal_hp", "value": 20}]},
        {"id": "super_potion", "name": "好伤药", "name_en": "Super Potion", "type": "consumable", "desc": "恢复一只怪物 50 HP。", "price": 300, "effects": [{"type": "heal_hp", "value": 50}]},
        {"id": "hyper_potion", "name": "厉害伤药", "name_en": "Hyper Potion", "type": "consumable", "desc": "恢复一只怪物 120 HP。", "price": 700, "effects": [{"type": "heal_hp", "value": 120}]},
        {"id": "max_potion", "name": "全满药", "name_en": "Max Potion", "type": "consumable", "desc": "将一只怪物的 HP 完全恢复。", "price": 1500, "effects": [{"type": "heal_hp", "value": 999}]},
        {"id": "revive", "name": "活力碎片", "name_en": "Revive", "type": "consumable", "desc": "让一只濒死的怪物恢复一半 HP。", "price": 1000, "effects": [{"type": "revive", "value": 0.5}]},
        {"id": "full_restore", "name": "全复药", "name_en": "Full Restore", "type": "consumable", "desc": "完全恢复一只怪物的 HP 并治愈异常状态。", "price": 2000, "effects": [{"type": "heal_full"}]},
        {"id": "berry", "name": "树果", "name_en": "Berry", "type": "consumable", "desc": "携带后，在危急时自动恢复 10 HP。", "price": 50, "effects": [{"type": "heal_hp", "value": 10}]},
        
        # 捕捉类
        {"id": "monster_ball", "name": "怪兽球", "name_en": "Monster Ball", "type": "ball", "desc": "用于捕捉野生怪物的基本道具。", "price": 200, "effects": [{"type": "catch", "rate": 1.0}]},
        {"id": "great_ball", "name": "超级球", "name_en": "Great Ball", "type": "ball", "desc": "比怪兽球更容易捕捉怪物。", "price": 600, "effects": [{"type": "catch", "rate": 1.5}]},
        {"id": "ultra_ball", "name": "高级球", "name_en": "Ultra Ball", "type": "ball", "desc": "非常容易捕捉怪物的高级球。", "price": 1200, "effects": [{"type": "catch", "rate": 2.0}]},
        {"id": "master_ball", "name": "大师球", "name_en": "Master Ball", "type": "ball", "desc": "必定能捕捉到野生怪物。", "price": 0, "effects": [{"type": "catch", "rate": 255.0}]},
        
        # 战斗增强
        {"id": "x_attack", "name": "力量强化", "name_en": "X Attack", "type": "battle", "desc": "战斗中提高攻击力。", "price": 500, "effects": [{"type": "stat_up", "stat": "atk", "value": 1}]},
        {"id": "x_defense", "name": "防御强化", "name_en": "X Defense", "type": "battle", "desc": "战斗中提高防御力。", "price": 500, "effects": [{"type": "stat_up", "stat": "def", "value": 1}]},
        {"id": "x_speed", "name": "速度强化", "name_en": "X Speed", "type": "battle", "desc": "战斗中提高速度。", "price": 500, "effects": [{"type": "stat_up", "stat": "spd", "value": 1}]},
        {"id": "x_special", "name": "特攻强化", "name_en": "X Special", "type": "battle", "desc": "战斗中提高特攻。", "price": 500, "effects": [{"type": "stat_up", "stat": "spa", "value": 1}]},
        
        # 关键道具
        {"id": "town_map", "name": "城镇地图", "name_en": "Town Map", "type": "key", "desc": "可以查看整个地区的地图。", "price": 0},
        {"id": "bicycle", "name": "自行车", "name_en": "Bicycle", "type": "key", "desc": "可以比跑步更快的移动。", "price": 0},
        {"id": "fishing_rod", "name": "钓竿", "name_en": "Fishing Rod", "type": "key", "desc": "可以在水边垂钓。", "price": 0},
    ]
    
    with open(os.path.join(DATA_DIR, "items", "items.json"), "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)
    print("Created: items.json (extended)")

def create_all_dialogues():
    """创建所有对话数据"""
    dialogues = {
        "dialogue_mom_intro": {
            "id": "dialogue_mom_intro",
            "lines": [
                {"speaker": "妈妈", "text": "早安，我的孩子！今天是个适合冒险的好日子。", "portrait": "assets/portraits/npc_mom.png"},
                {"speaker": "妈妈", "text": "我们的小镇虽小，但充满了温馨。"},
                {"speaker": "妈妈", "text": "听说镇子东边的草丛里偶尔会出现野生的怪物..."},
                {"speaker": "妈妈", "text": "如果你准备好了，就从右边的出口出发吧！路上小心哦~"}
            ]
        },
        "dialogue_mom_followup": {
            "id": "dialogue_mom_followup",
            "lines": [
                {"speaker": "妈妈", "text": "你看起来精神不错！", "portrait": "assets/portraits/npc_mom.png"},
                {"speaker": "妈妈", "text": "如果累了就回家休息，你的床永远为你准备着。"},
                {"speaker": "妈妈", "text": "还有，记得多和其他训练师交流！"}
            ]
        },
        "dialogue_route_01_intro": {
            "id": "dialogue_route_01_intro",
            "lines": [
                {"speaker": "系统", "text": "你来到了1号道路。"},
                {"speaker": "系统", "text": "草丛中可能潜伏着野生怪物，要小心！"}
            ]
        },
        "dialogue_villager_hint": {
            "id": "dialogue_villager_hint",
            "lines": [
                {"speaker": "村民", "text": "你好啊，年轻的训练师！", "portrait": "assets/portraits/npc_villager_01.png"},
                {"speaker": "村民", "text": "听说翡翠森林深处有稀有的怪物出没..."},
                {"speaker": "村民", "text": "不过那里也很危险，建议你多准备一些伤药。"}
            ]
        },
        "dialogue_old_man": {
            "id": "dialogue_old_man",
            "lines": [
                {"speaker": "老爷爷", "text": "咳咳...年轻人，你知道吗？", "portrait": "assets/portraits/npc_old_man.png"},
                {"speaker": "老爷爷", "text": "怪物和训练师之间的羁绊是最珍贵的宝物。"},
                {"speaker": "老爷爷", "text": "只要用心对待它们，它们就会回应你的感情。"}
            ]
        },
        "dialogue_shopkeeper": {
            "id": "dialogue_shopkeeper",
            "lines": [
                {"speaker": "店员", "text": "欢迎光临友好商店！", "portrait": "assets/portraits/npc_shopkeeper.png"},
                {"speaker": "店员", "text": "这里有各种道具，从伤药到怪兽球应有尽有。"},
                {"speaker": "店员", "text": "出门冒险一定要准备充足哦！"}
            ]
        },
        "dialogue_nurse": {
            "id": "dialogue_nurse",
            "lines": [
                {"speaker": "护士", "text": "欢迎来到怪物中心！", "portrait": "assets/portraits/npc_nurse.png"},
                {"speaker": "护士", "text": "让我看看你的怪物们..."},
                {"speaker": "护士", "text": "好了！你的怪物们已经恢复活力了！"}
            ]
        },
        "dialogue_trainer_green": {
            "id": "dialogue_trainer_green",
            "lines": [
                {"speaker": "绿衣训练师", "text": "嘿！你也是新人训练师吗？"},
                {"speaker": "绿衣训练师", "text": "我已经抓到三只不同的怪物了！"},
                {"speaker": "绿衣训练师", "text": "你也要加油，多和野生怪物战斗来提升实力！"}
            ]
        },
        "dialogue_sign_shop": {
            "id": "dialogue_sign_shop",
            "lines": [
                {"speaker": "系统", "text": "友好商店 - 各种道具应有尽有"}
            ]
        },
        "dialogue_sign_center": {
            "id": "dialogue_sign_center",
            "lines": [
                {"speaker": "系统", "text": "怪物中心 - 免费治疗你的怪物伙伴"}
            ]
        }
    }
    
    for name, data in dialogues.items():
        with open(os.path.join(DATA_DIR, "dialogue", f"{name}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {len(dialogues)} dialogue files")

def create_npc_data_extended():
    """创建扩展NPC数据"""
    npcs = [
        {"id": "npc_mom", "name": "妈妈", "sprite": "assets/characters/npc_mom.png", "facing": "down", "dialogue": "dialogue_mom_intro"},
        {"id": "npc_villager_01", "name": "村民", "sprite": "assets/characters/npc_villager_01.png", "facing": "down", "dialogue": "dialogue_villager_hint"},
        {"id": "npc_villager_02", "name": "老爷爷", "sprite": "assets/characters/npc_villager_02.png", "facing": "down", "dialogue": "dialogue_old_man"},
        {"id": "npc_shopkeeper", "name": "店员", "sprite": "assets/characters/npc_shopkeeper.png", "facing": "down", "dialogue": "dialogue_shopkeeper"},
        {"id": "npc_nurse", "name": "护士", "sprite": "assets/characters/npc_nurse.png", "facing": "down", "dialogue": "dialogue_nurse"},
        {"id": "npc_trainer_green", "name": "绿衣训练师", "sprite": "assets/characters/npc_trainer_green.png", "facing": "left", "dialogue": "dialogue_trainer_green"},
    ]
    
    with open(os.path.join(DATA_DIR, "npcs", "npcs.json"), "w", encoding="utf-8") as f:
        json.dump(npcs, f, indent=2, ensure_ascii=False)
    print("Created: npcs.json (extended)")

def create_monster_data_extended():
    """创建扩展怪物数据"""
    monsters = [
        {
            "id": "m001_sprouty",
            "name": "苗苗",
            "name_en": "Sprouty",
            "types": ["grass"],
            "base_stats": {"hp": 45, "atk": 49, "def": 49, "spd": 45, "spa": 65, "spd2": 65},
            "catch_rate": 200,
            "growth": "medium",
            "moves": ["tackle", "leaf_burst", "growl"],
            "evolves_to": None,
            "description": "一只可爱的草系怪物。头顶的叶子会随着心情轻轻摇摆。"
        },
        {
            "id": "m002_embercub",
            "name": "小火熊",
            "name_en": "Embercub",
            "types": ["fire"],
            "base_stats": {"hp": 39, "atk": 52, "def": 43, "spd": 65, "spa": 60, "spd2": 50},
            "catch_rate": 200,
            "growth": "medium",
            "moves": ["scratch", "ember", "tail_whip"],
            "evolves_to": None,
            "description": "火系初学者怪物。尾巴上的火焰代表着它的生命力。"
        },
        {
            "id": "m003_aqualing",
            "name": "小水灵",
            "name_en": "Aqualing",
            "types": ["water"],
            "base_stats": {"hp": 44, "atk": 48, "def": 65, "spd": 43, "spa": 50, "spd2": 64},
            "catch_rate": 200,
            "growth": "medium",
            "moves": ["tackle", "water_gun", "withdraw"],
            "evolves_to": None,
            "description": "水系初学者怪物。喜欢生活在清澈的水边。"
        },
        {
            "id": "m004_bugnome",
            "name": "虫虫",
            "name_en": "Bugnome",
            "types": ["bug"],
            "base_stats": {"hp": 35, "atk": 46, "def": 40, "spd": 55, "spa": 25, "spd2": 25},
            "catch_rate": 255,
            "growth": "fast",
            "moves": ["tackle", "string_shot", "bug_bite"],
            "evolves_to": None,
            "description": "常见的虫系怪物。虽然弱小但进化后会很强大。"
        },
        {
            "id": "m005_furball",
            "name": "毛球",
            "name_en": "Furball",
            "types": ["normal"],
            "base_stats": {"hp": 40, "atk": 45, "def": 40, "spd": 50, "spa": 35, "spd2": 40},
            "catch_rate": 255,
            "growth": "fast",
            "moves": ["tackle", "growl", "quick_attack"],
            "evolves_to": None,
            "description": "毛茸茸的一般系怪物。性格温顺，很受训练师欢迎。"
        },
        {
            "id": "m006_rockling",
            "name": "小石怪",
            "name_en": "Rockling",
            "types": ["rock"],
            "base_stats": {"hp": 40, "atk": 80, "def": 100, "spd": 20, "spa": 30, "spd2": 30},
            "catch_rate": 150,
            "growth": "slow",
            "moves": ["tackle", "rock_throw", "harden"],
            "evolves_to": None,
            "description": "岩石系怪物。身体由坚硬的矿石构成。"
        },
    ]
    
    with open(os.path.join(DATA_DIR, "monsters", "monsters.json"), "w", encoding="utf-8") as f:
        json.dump(monsters, f, indent=2, ensure_ascii=False)
    print("Created: monsters.json (extended)")

def create_move_data_extended():
    """创建扩展招式数据"""
    moves = [
        {"id": "tackle", "name": "撞击", "name_en": "Tackle", "type": "normal", "category": "physical", "power": 40, "accuracy": 100, "pp": 35, "description": "用身体撞击对手。"},
        {"id": "scratch", "name": "抓", "name_en": "Scratch", "type": "normal", "category": "physical", "power": 40, "accuracy": 100, "pp": 35, "description": "用坚硬的爪子抓对手。"},
        {"id": "quick_attack", "name": "电光一闪", "name_en": "Quick Attack", "type": "normal", "category": "physical", "power": 40, "accuracy": 100, "pp": 30, "description": "以迅雷不及掩耳之势撞击对手，必定先制攻击。", "priority": 1},
        {"id": "growl", "name": "吼叫", "name_en": "Growl", "type": "normal", "category": "status", "power": 0, "accuracy": 100, "pp": 40, "description": "发出可怕的吼叫，降低对手攻击。", "effects": [{"type": "stat_change", "target": "enemy", "stat": "atk", "change": -1}]},
        {"id": "tail_whip", "name": "摇尾巴", "name_en": "Tail Whip", "type": "normal", "category": "status", "power": 0, "accuracy": 100, "pp": 30, "description": "可爱地摇尾巴，降低对手防御。", "effects": [{"type": "stat_change", "target": "enemy", "stat": "def", "change": -1}]},
        {"id": "string_shot", "name": "吐丝", "name_en": "String Shot", "type": "bug", "category": "status", "power": 0, "accuracy": 95, "pp": 40, "description": "用丝缠绕对手，降低速度。", "effects": [{"type": "stat_change", "target": "enemy", "stat": "spd", "change": -1}]},
        {"id": "withdraw", "name": "缩壳", "name_en": "Withdraw", "type": "water", "category": "status", "power": 0, "accuracy": 100, "pp": 40, "description": "缩进壳里，提高自己的防御。", "effects": [{"type": "stat_change", "target": "self", "stat": "def", "change": 1}]},
        {"id": "harden", "name": "变硬", "name_en": "Harden", "type": "normal", "category": "status", "power": 0, "accuracy": 100, "pp": 30, "description": "让身体变硬，提高防御。", "effects": [{"type": "stat_change", "target": "self", "stat": "def", "change": 1}]},
        {"id": "leaf_burst", "name": "叶爆", "name_en": "Leaf Burst", "type": "grass", "category": "special", "power": 40, "accuracy": 100, "pp": 25, "description": "射出锋利的叶片攻击对手。"},
        {"id": "ember", "name": "火花", "name_en": "Ember", "type": "fire", "category": "special", "power": 40, "accuracy": 100, "pp": 25, "description": "向对手发射小火焰，可能烧伤。"},
        {"id": "water_gun", "name": "水枪", "name_en": "Water Gun", "type": "water", "category": "special", "power": 40, "accuracy": 100, "pp": 25, "description": "用力喷水攻击对手。"},
        {"id": "bug_bite", "name": "虫咬", "name_en": "Bug Bite", "type": "bug", "category": "physical", "power": 60, "accuracy": 100, "pp": 20, "description": "用利齿咬住对手，可以吃掉树果。"},
        {"id": "rock_throw", "name": "落石", "name_en": "Rock Throw", "type": "rock", "category": "physical", "power": 50, "accuracy": 90, "pp": 15, "description": "扔小石头攻击对手。"},
    ]
    
    with open(os.path.join(DATA_DIR, "moves", "moves.json"), "w", encoding="utf-8") as f:
        json.dump(moves, f, indent=2, ensure_ascii=False)
    print("Created: moves.json (extended)")

def create_encounter_data_extended():
    """创建扩展遭遇表"""
    encounters = {
        "map_town_01": {
            "map_id": "map_town_01",
            "encounters": [
                {"monster_id": "m001_sprouty", "min_lv": 2, "max_lv": 3, "weight": 40},
                {"monster_id": "m005_furball", "min_lv": 2, "max_lv": 3, "weight": 30},
            ],
            "rate": 0.05
        },
        "map_route_01": {
            "map_id": "map_route_01",
            "encounters": [
                {"monster_id": "m001_sprouty", "min_lv": 3, "max_lv": 5, "weight": 30},
                {"monster_id": "m004_bugnome", "min_lv": 2, "max_lv": 4, "weight": 40},
                {"monster_id": "m005_furball", "min_lv": 3, "max_lv": 5, "weight": 30},
            ],
            "rate": 0.15
        },
        "map_forest_entrance": {
            "map_id": "map_forest_entrance",
            "encounters": [
                {"monster_id": "m001_sprouty", "min_lv": 4, "max_lv": 6, "weight": 35},
                {"monster_id": "m004_bugnome", "min_lv": 3, "max_lv": 5, "weight": 35},
                {"monster_id": "m002_embercub", "min_lv": 4, "max_lv": 6, "weight": 15},
                {"monster_id": "m003_aqualing", "min_lv": 4, "max_lv": 6, "weight": 15},
            ],
            "rate": 0.20
        }
    }
    
    for name, data in encounters.items():
        with open(os.path.join(DATA_DIR, "encounters", f"{name}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {len(encounters)} encounter files")

def create_battle_backgrounds():
    """创建战斗背景"""
    # 草地背景
    bg_grass = Image.new("RGBA", (480, 320), PALETTE["sky_top"])
    draw = ImageDraw.Draw(bg_grass)
    
    # 渐变天空
    for y in range(160):
        ratio = y / 160
        r = int(66 + (144-66) * ratio)
        g = int(165 + (202-165) * ratio)
        b = int(245 + (249-245) * ratio)
        draw.line([(0, y), (480, y)], fill=(r, g, b, 255))
    
    # 草地
    for y in range(160, 320):
        draw.line([(0, y), (480, y)], fill=PALETTE["grass_bg"])
    
    # 草地纹理
    for _ in range(50):
        x = random.randint(0, 480)
        y = random.randint(160, 320)
        draw.ellipse([x, y, x+8, y+4], fill=PALETTE["grass_dark_bg"])
    
    bg_grass.save(os.path.join(ASSETS_DIR, "battle", "bg_grass.png"))
    
    # 道路背景
    bg_route = Image.new("RGBA", (480, 320), PALETTE["sky_bottom"])
    draw = ImageDraw.Draw(bg_route)
    
    # 天空
    for y in range(150):
        draw.line([(0, y), (480, y)], fill=PALETTE["sky_bottom"])
    
    # 道路
    for y in range(150, 320):
        draw.line([(0, y), (480, y)], fill=PALETTE["dirt_mid"])
    
    # 路边草丛
    for _ in range(30):
        x = random.randint(0, 480)
        y = random.randint(150, 180)
        draw.ellipse([x, y, x+12, y+8], fill=PALETTE["grass_mid"])
    
    bg_route.save(os.path.join(ASSETS_DIR, "battle", "bg_route.png"))
    print("Created: battle backgrounds")

def create_npc_portraits():
    """创建NPC头像"""
    portraits = [
        ("npc_mom", "shirt_blue", "hair_brown"),
        ("npc_villager_01", "shirt_green", "hair_blonde"),
        ("npc_villager_02", "stone_mid", "hair_gray"),
        ("npc_shopkeeper", "shirt_red", "hair_brown"),
        ("npc_nurse", "shirt_red", "hair_black"),
    ]
    
    for name, shirt, hair in portraits:
        img = Image.new("RGBA", (64, 64), PALETTE["transparent"])
        draw = ImageDraw.Draw(img)
        
        # 脸部
        draw.ellipse([16, 16, 48, 48], fill=PALETTE["skin"])
        
        # 头发
        draw.ellipse([12, 8, 52, 32], fill=PALETTE[hair])
        
        # 眼睛
        draw.ellipse([22, 26, 28, 32], fill=PALETTE["black"])
        draw.ellipse([36, 26, 42, 32], fill=PALETTE["black"])
        draw.ellipse([24, 28, 26, 30], fill=PALETTE["white"])
        draw.ellipse([38, 28, 40, 30], fill=PALETTE["white"])
        
        # 衣服
        draw.rectangle([16, 48, 48, 64], fill=PALETTE[shirt])
        
        os.makedirs(os.path.join(ASSETS_DIR, "portraits"), exist_ok=True)
        img.save(os.path.join(ASSETS_DIR, "portraits", f"{name}.png"))
    
    print(f"Created: {len(portraits)} portraits")

def main():
    print("=" * 60)
    print("Emerald 第二阶段素材生成 - 超额交付版")
    print("=" * 60)
    
    # 创建目录
    for d in ["tilesets", "characters", "monsters", "ui", "battle", "portraits"]:
        os.makedirs(os.path.join(ASSETS_DIR, d), exist_ok=True)
    for d in ["tilesets", "maps", "npcs", "dialogue", "monsters", "moves", "encounters", "items"]:
        os.makedirs(os.path.join(DATA_DIR, d), exist_ok=True)
    
    print("\n[1/10] 扩展瓦片集...")
    create_extended_tileset()
    create_tileset_data_extended()
    
    print("\n[2/10] 创建地图...")
    create_all_maps()
    
    print("\n[3/10] 创建NPC精灵...")
    create_all_npcs()
    
    print("\n[4/10] 创建怪物精灵...")
    create_all_monsters()
    
    print("\n[5/10] 创建战斗背景...")
    create_battle_backgrounds()
    
    print("\n[6/10] 创建NPC头像...")
    create_npc_portraits()
    
    print("\n[7/10] 创建物品图标...")
    create_extended_item_icons()
    
    print("\n[8/10] 创建数据配置...")
    create_item_data_extended()
    create_npc_data_extended()
    create_monster_data_extended()
    create_move_data_extended()
    create_encounter_data_extended()
    create_all_dialogues()
    
    print("\n" + "=" * 60)
    print("第二阶段素材生成完成！")
    print("=" * 60)
    
    # 统计
    import glob
    img_count = len(glob.glob(os.path.join(ASSETS_DIR, "**/*.png"), recursive=True))
    json_count = len(glob.glob(os.path.join(DATA_DIR, "**/*.json"), recursive=True))
    print(f"\n总计: {img_count} 个图像文件, {json_count} 个数据文件")

if __name__ == "__main__":
    main()
