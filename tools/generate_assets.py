#!/usr/bin/env python3
"""
Emerald 项目素材生成脚本
使用 Pillow 程序化生成像素风格游戏素材
"""

from PIL import Image, ImageDraw
import json
import os

# 基础路径
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DATA_DIR = os.path.join(BASE_DIR, "data")

# 调色板 - 复古像素风
PALETTE = {
    # 基础色
    "transparent": (0, 0, 0, 0),
    "black": (33, 33, 33, 255),
    "white": (255, 255, 255, 255),
    
    # 草地绿系
    "grass_light": (139, 195, 74, 255),   # #7CB342
    "grass_mid": (124, 179, 66, 255),      # #7CB342
    "grass_dark": (85, 139, 47, 255),      # #558B2F
    "grass_deep": (51, 105, 30, 255),      # #33691E
    
    # 花朵/点缀
    "flower_pink": (244, 143, 177, 255),
    "flower_white": (255, 255, 255, 255),
    
    # 土壤/道路
    "dirt_light": (161, 136, 127, 255),
    "dirt_mid": (141, 110, 99, 255),       # #8D6E63
    "dirt_dark": (121, 85, 72, 255),
    
    # 水系
    "water_light": (100, 181, 246, 255),
    "water_mid": (66, 165, 245, 255),
    "water_dark": (25, 118, 210, 255),
    
    # 树木
    "trunk": (121, 85, 72, 255),
    "trunk_dark": (93, 64, 55, 255),
    "leaf_light": (139, 195, 74, 255),
    "leaf_mid": (104, 159, 56, 255),
    "leaf_dark": (67, 160, 71, 255),
    
    # 建筑/木制品
    "wood_light": (215, 204, 200, 255),
    "wood_mid": (188, 170, 164, 255),
    "wood_dark": (141, 110, 99, 255),
    "roof": (183, 28, 28, 255),
    "roof_dark": (136, 14, 79, 255),
    
    # 角色颜色
    "skin": (255, 204, 128, 255),          # #FFCC80
    "skin_shadow": (255, 183, 77, 255),
    "hair": (62, 39, 35, 255),
    "shirt_red": (229, 57, 53, 255),       # #E53935
    "shirt_red_dark": (183, 28, 28, 255),
    "shirt_blue": (30, 136, 229, 255),     # #1E88E5
    "shirt_blue_dark": (21, 101, 192, 255),
    "pants": (66, 66, 66, 255),
    "shoes": (33, 33, 33, 255),
    
    # 怪物颜色 - Sprouty (草系)
    "sprout_body": (139, 195, 74, 255),
    "sprout_body_dark": (104, 159, 56, 255),
    "sprout_body_light": (197, 225, 165, 255),
    "sprout_leaf": (67, 160, 71, 255),
    "sprout_cheek": (255, 138, 128, 255),
    
    # UI
    "ui_bg": (48, 48, 48, 255),
    "ui_border": (255, 255, 255, 255),
    "ui_border_dark": (150, 150, 150, 255),
    "hp_green": (76, 175, 80, 255),
    "hp_yellow": (255, 193, 7, 255),
    "hp_red": (244, 67, 54, 255),
    "exp_blue": (33, 150, 243, 255),
}

def create_tileset():
    """创建主世界瓦片集 16x8 布局 (256x128 像素)"""
    tile_size = 16
    tiles_x, tiles_y = 16, 8
    img = Image.new("RGBA", (tile_size * tiles_x, tile_size * tiles_y), PALETTE["transparent"])
    
    def draw_tile(index, pixels):
        """在指定索引位置绘制瓦片"""
        tx = index % tiles_x
        ty = index // tiles_x
        base_x = tx * tile_size
        base_y = ty * tile_size
        
        for y, row in enumerate(pixels):
            for x, color_key in enumerate(row):
                if color_key and color_key in PALETTE:
                    img.putpixel((base_x + x, base_y + y), PALETTE[color_key])
    
    # Tile 0: 草地 A
    grass_a = [
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_light","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
    ]
    draw_tile(0, grass_a)
    
    # Tile 1: 草地 B (稍亮变体)
    grass_b = [
        ["grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_light"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid"],
        ["grass_light","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_mid","grass_light"],
    ]
    draw_tile(1, grass_b)
    
    # Tile 2: 草地 C (带花)
    grass_c = [row[:] for row in grass_a]
    grass_c[4][4] = "flower_pink"
    grass_c[10][12] = "flower_white"
    grass_c[12][8] = "flower_pink"
    draw_tile(2, grass_c)
    
    # Tile 3: 高草丛 (深绿色)
    tall_grass = [
        ["grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark"],
        ["grass_dark","grass_deep","grass_dark","grass_deep","grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_dark","grass_deep","grass_dark","grass_deep","grass_dark","grass_deep","grass_dark"],
        ["grass_dark","grass_deep","grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_dark"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark"],
        ["grass_dark","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep"],
        ["grass_dark","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep","grass_deep"],
        ["grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark","grass_dark"],
    ]
    draw_tile(3, tall_grass)
    
    # Tile 4: 土地路径
    dirt = [
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_light","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_light","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_light","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_light","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_light","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_light","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_light","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_light","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
        ["dirt_mid","dirt_light","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_light","dirt_mid"],
        ["dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid","dirt_mid"],
    ]
    draw_tile(4, dirt)
    
    # Tile 5-15: 继续绘制其他瓦片...
    # 简化处理：复制已有瓦片或绘制基础版本
    
    # Tile 5: 土地边缘（简化为普通土地）
    draw_tile(5, dirt)
    
    # Tile 6-7: 树木（简化版）
    tree_top = [["transparent"]*16 for _ in range(16)]
    # 树冠椭圆
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 8
            if (dx*dx)/(7*7) + (dy*dy)/(7*7) < 1:
                if (dx*dx)/(5*5) + (dy*dy)/(5*5) < 1:
                    tree_top[y][x] = "leaf_light"
                else:
                    tree_top[y][x] = "leaf_mid"
    draw_tile(6, tree_top)
    
    # Tile 7: 树干
    tree_trunk = [["transparent"]*16 for _ in range(16)]
    for y in range(16):
        for x in range(5, 11):
            tree_trunk[y][x] = "trunk" if x < 9 else "trunk_dark"
    draw_tile(7, tree_trunk)
    
    # Tile 8: 水域
    water = [["water_mid"]*16 for _ in range(16)]
    # 添加波纹效果
    water[4][4] = water[4][5] = "water_light"
    water[12][10] = water[12][11] = "water_light"
    water[8][14] = "water_dark"
    draw_tile(8, water)
    
    # Tile 9-10: 栅栏
    fence_h = [["transparent"]*16 for _ in range(16)]
    for x in range(16):
        fence_h[6][x] = "wood_mid"
        fence_h[7][x] = "wood_dark"
    fence_h[6][0] = fence_h[6][15] = "wood_dark"
    draw_tile(9, fence_h)
    
    fence_v = [["transparent"]*16 for _ in range(16)]
    for y in range(16):
        fence_v[y][7] = "wood_mid"
        fence_v[y][8] = "wood_dark"
    draw_tile(10, fence_v)
    
    # Tile 11-12: 房子
    house_wall = [["wood_light"]*16 for _ in range(16)]
    for x in range(16):
        house_wall[0][x] = house_wall[15][x] = "wood_dark"
    for y in range(16):
        house_wall[y][0] = house_wall[y][15] = "wood_dark"
    draw_tile(11, house_wall)
    
    house_roof = [["roof"]*16 for _ in range(16)]
    for y in range(4, 12):
        for x in range(16):
            if abs(x - 7.5) > (y - 2) * 0.8:
                house_roof[y][x] = "transparent"
    draw_tile(12, house_roof)
    
    # Tile 13: 门
    door = [["wood_dark"]*16 for _ in range(16)]
    for y in range(2, 14):
        for x in range(4, 12):
            door[y][x] = "wood_mid"
    door[6][10] = "dirt_light"  # 门把手
    draw_tile(13, door)
    
    # Tile 14: 石板路
    stone = [["dirt_light"]*16 for _ in range(16)]
    for x in range(0, 16, 4):
        for y in range(16):
            stone[y][x] = "dirt_mid"
    for y in range(0, 16, 4):
        for x in range(16):
            stone[y][x] = "dirt_mid"
    draw_tile(14, stone)
    
    # Tile 15: 招牌
    sign = [["wood_dark"]]
    sign = [["transparent"]*16 for _ in range(16)]
    for y in range(4, 12):
        for x in range(2, 14):
            sign[y][x] = "wood_mid"
    for y in range(12, 16):
        sign[y][7] = sign[y][8] = "wood_dark"
    draw_tile(15, sign)
    
    # 保存
    output_path = os.path.join(ASSETS_DIR, "tilesets", "overworld.png")
    img.save(output_path)
    print(f"Created: {output_path}")
    return img

def create_hero_sprite():
    """创建主角精灵表 48x96 (4方向 x 3帧)"""
    frame_w, frame_h = 16, 24
    cols, rows = 3, 4
    img = Image.new("RGBA", (frame_w * cols, frame_h * rows), PALETTE["transparent"])
    
    def draw_pixel(x, y, color):
        if 0 <= x < img.width and 0 <= y < img.height:
            img.putpixel((x, y), PALETTE[color])
    
    def draw_frame(fx, fy, pixels):
        base_x = fx * frame_w
        base_y = fy * frame_h
        for y, row in enumerate(pixels):
            for x, color in enumerate(row):
                if color:
                    draw_pixel(base_x + x, base_y + y, color)
    
    # 基础角色图案 - 正面
    def make_frame(facing, frame_idx):
        """frame_idx: 0=站立, 1=左步, 2=右步"""
        pixels = [[None]*16 for _ in range(24)]
        
        # 偏移（用于行走动画）
        offset_y = 0
        if frame_idx == 1:
            offset_y = -1
        elif frame_idx == 2:
            offset_y = -1
        
        # 鞋子 (底部)
        for x in range(4, 7):
            pixels[20][x] = "shoes"
        for x in range(9, 12):
            pixels[20][x] = "shoes"
        
        # 裤子
        for y in range(14, 20):
            for x in range(4, 12):
                pixels[y][x] = "pants"
        
        # 身体/衣服
        for y in range(6, 14):
            for x in range(3, 13):
                pixels[y][x] = "shirt_red"
        # 衣服阴影
        for y in range(10, 14):
            pixels[y][3] = "shirt_red_dark"
            pixels[y][12] = "shirt_red_dark"
        
        # 手臂
        if facing == "front":
            for y in range(8, 14):
                pixels[y][2] = "skin"
                pixels[y][13] = "skin"
            for y in range(10, 14):
                pixels[y][2] = "shirt_red_dark"
                pixels[y][13] = "shirt_red_dark"
        
        # 脸部
        for y in range(2, 8):
            for x in range(5, 11):
                pixels[y][x] = "skin"
        
        # 头发
        for x in range(4, 12):
            pixels[1][x] = "hair"
            pixels[2][x] = "hair"
        for y in range(3, 6):
            pixels[y][4] = "hair"
            pixels[y][11] = "hair"
        
        # 眼睛
        pixels[5][6] = pixels[5][9] = "black"
        
        # 帽子
        for x in range(3, 13):
            pixels[0][x] = "shirt_red"
        for x in range(2, 14):
            if pixels[1][x] is None:
                pixels[1][x] = "shirt_red"
        # 帽檐
        for x in range(2, 14):
            pixels[2][x] = "shirt_red_dark"
        
        # 根据方向调整
        if facing == "back":
            # 背面：去除脸部细节，头发全覆盖
            for y in range(2, 8):
                for x in range(5, 11):
                    pixels[y][x] = "hair"
        elif facing == "left":
            # 左面：简化处理
            for y in range(2, 8):
                for x in range(5, 11):
                    if x > 7:
                        pixels[y][x] = "hair"  # 后脑勺
        elif facing == "right":
            # 右面
            for y in range(2, 8):
                for x in range(5, 11):
                    if x < 8:
                        pixels[y][x] = "hair"
        
        # 行走动画：腿部调整
        if frame_idx == 1:  # 左步
            pixels[18][3] = pixels[19][3] = pixels[20][3] = "pants"
            pixels[18][11] = pixels[19][11] = None
        elif frame_idx == 2:  # 右步
            pixels[18][11] = pixels[19][11] = pixels[20][11] = "pants"
            pixels[18][3] = pixels[19][3] = None
        
        return pixels
    
    # 绘制所有帧
    directions = ["down", "left", "right", "up"]
    for row, facing in enumerate(directions):
        for col in range(3):
            frame = make_frame(facing if facing != "down" else "front", col)
            draw_frame(col, row, frame)
    
    output_path = os.path.join(ASSETS_DIR, "characters", "hero_male.png")
    img.save(output_path)
    print(f"Created: {output_path}")
    return img

def create_npc_mom():
    """创建妈妈 NPC 精灵"""
    frame_w, frame_h = 16, 24
    cols, rows = 3, 4
    img = Image.new("RGBA", (frame_w * cols, frame_h * rows), PALETTE["transparent"])
    
    def draw_pixel(x, y, color):
        if 0 <= x < img.width and 0 <= y < img.height:
            img.putpixel((x, y), PALETTE[color])
    
    def draw_frame(fx, fy, pixels):
        base_x = fx * frame_w
        base_y = fy * frame_h
        for y, row in enumerate(pixels):
            for x, color in enumerate(row):
                if color:
                    draw_pixel(base_x + x, base_y + y, color)
    
    def make_frame(facing, frame_idx):
        pixels = [[None]*16 for _ in range(24)]
        
        # 鞋子
        for x in range(4, 7):
            pixels[20][x] = "shoes"
        for x in range(9, 12):
            pixels[20][x] = "shoes"
        
        # 裙子/衣服
        for y in range(12, 20):
            for x in range(3, 13):
                pixels[y][x] = "shirt_blue"
        for y in range(16, 20):
            pixels[y][3] = pixels[y][12] = "shirt_blue_dark"
        
        # 围裙
        for y in range(14, 19):
            for x in range(5, 11):
                pixels[y][x] = "dirt_light"
        
        # 上身
        for y in range(6, 12):
            for x in range(4, 12):
                pixels[y][x] = "shirt_blue"
        
        # 脸部
        for y in range(2, 8):
            for x in range(5, 11):
                pixels[y][x] = "skin"
        
        # 头发（棕色，较长）
        for x in range(3, 13):
            pixels[0][x] = "trunk_dark"
            pixels[1][x] = "trunk_dark"
        for y in range(2, 7):
            pixels[y][3] = pixels[y][12] = "trunk_dark"
        pixels[7][4] = pixels[7][11] = "trunk_dark"
        
        # 眼睛
        pixels[5][6] = pixels[5][9] = "black"
        # 微笑
        pixels[6][7] = pixels[6][8] = "dirt_dark"
        
        return pixels
    
    for row in range(4):
        for col in range(3):
            directions = ["down", "left", "right", "up"]
            frame = make_frame(directions[row], col)
            draw_frame(col, row, frame)
    
    output_path = os.path.join(ASSETS_DIR, "characters", "npc_mom.png")
    img.save(output_path)
    print(f"Created: {output_path}")
    return img

def create_sprouty():
    """创建 Sprouty 怪物精灵 (草系)"""
    # 正面 64x64
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    
    def draw_circle(img, cx, cy, r, color_key):
        draw = ImageDraw.Draw(img)
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=PALETTE[color_key])
    
    # 身体 - 圆形
    draw_circle(front, 32, 40, 20, "sprout_body")
    draw_circle(front, 32, 40, 16, "sprout_body_light")
    draw_circle(front, 32, 40, 12, "sprout_body")
    
    # 阴影
    draw = ImageDraw.Draw(front)
    draw.ellipse([20, 52, 44, 60], fill=PALETTE["dirt_dark"])
    
    # 眼睛
    draw.ellipse([24, 32, 30, 38], fill=PALETTE["black"])
    draw.ellipse([34, 32, 40, 38], fill=PALETTE["black"])
    draw.ellipse([26, 34, 28, 36], fill=PALETTE["white"])
    draw.ellipse([36, 34, 38, 36], fill=PALETTE["white"])
    
    # 腮红
    draw.ellipse([20, 38, 26, 44], fill=PALETTE["sprout_cheek"])
    draw.ellipse([38, 38, 44, 44], fill=PALETTE["sprout_cheek"])
    
    # 嘴巴
    draw.arc([28, 40, 36, 48], 0, 180, fill=PALETTE["black"], width=1)
    
    # 头顶叶子
    # 中间叶子
    points = [(32, 18), (26, 8), (32, 4), (38, 8)]
    draw.polygon(points, fill=PALETTE["sprout_leaf"])
    # 左右叶子
    points_left = [(28, 20), (18, 14), (22, 8), (30, 16)]
    draw.polygon(points_left, fill=PALETTE["leaf_mid"])
    points_right = [(36, 20), (46, 14), (42, 8), (34, 16)]
    draw.polygon(points_right, fill=PALETTE["leaf_mid"])
    
    # 小叶子装饰
    draw.ellipse([12, 36, 18, 42], fill=PALETTE["sprout_leaf"])
    draw.ellipse([46, 36, 52, 42], fill=PALETTE["sprout_leaf"])
    
    front.save(os.path.join(ASSETS_DIR, "monsters", "m001_sprouty_front.png"))
    print(f"Created: m001_sprouty_front.png")
    
    # 背面 - 简化版
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw.ellipse([20, 52, 44, 60], fill=PALETTE["dirt_dark"])
    draw.ellipse([12, 20, 52, 52], fill=PALETTE["sprout_body"])
    draw.ellipse([16, 24, 48, 48], fill=PALETTE["sprout_body_light"])
    # 背面叶子更大
    draw.polygon([(32, 8), (22, 18), (32, 14), (42, 18)], fill=PALETTE["sprout_leaf"])
    draw.polygon([(24, 16), (14, 22), (20, 12), (26, 14)], fill=PALETTE["leaf_mid"])
    draw.polygon([(40, 16), (50, 22), (44, 12), (38, 14)], fill=PALETTE["leaf_mid"])
    
    back.save(os.path.join(ASSETS_DIR, "monsters", "m001_sprouty_back.png"))
    print(f"Created: m001_sprouty_back.png")
    
    # 图标 32x32
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw.ellipse([4, 8, 28, 28], fill=PALETTE["sprout_body"])
    draw.ellipse([8, 12, 24, 24], fill=PALETTE["sprout_body_light"])
    draw.ellipse([10, 14, 14, 18], fill=PALETTE["black"])
    draw.ellipse([18, 14, 22, 18], fill=PALETTE["black"])
    draw.polygon([(16, 4), (12, 10), (16, 8), (20, 10)], fill=PALETTE["sprout_leaf"])
    
    icon.save(os.path.join(ASSETS_DIR, "monsters", "m001_sprouty_icon.png"))
    print(f"Created: m001_sprouty_icon.png")

def create_windowskin():
    """创建 UI 对话框皮肤"""
    img = Image.new("RGBA", (128, 128), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    # 9宫格对话框 (32x32 每个区域)
    # 背景
    draw.rectangle([32, 32, 96, 96], fill=PALETTE["ui_bg"])
    
    # 边框
    border_color = PALETTE["ui_border"]
    # 上边框
    draw.rectangle([32, 28, 96, 32], fill=border_color)
    # 下边框
    draw.rectangle([32, 96, 96, 100], fill=border_color)
    # 左边框
    draw.rectangle([28, 32, 32, 96], fill=border_color)
    # 右边框
    draw.rectangle([96, 32, 100, 96], fill=border_color)
    
    # 角落
    draw.rectangle([28, 28, 32, 32], fill=border_color)
    draw.rectangle([96, 28, 100, 32], fill=border_color)
    draw.rectangle([28, 96, 32, 100], fill=border_color)
    draw.rectangle([96, 96, 100, 100], fill=border_color)
    
    # 箭头指示器 (右下角)
    draw.polygon([(104, 28), (112, 28), (108, 36)], fill=border_color)
    
    # HP 条样式 (底部)
    # 空血条
    draw.rectangle([4, 104, 60, 112], outline=PALETTE["ui_border_dark"], width=1)
    # 绿血条
    draw.rectangle([68, 104, 100, 112], fill=PALETTE["hp_green"])
    # 黄血条
    draw.rectangle([68, 116, 100, 124], fill=PALETTE["hp_yellow"])
    # 红血条
    draw.rectangle([4, 116, 36, 124], fill=PALETTE["hp_red"])
    
    # 经验条
    draw.rectangle([4, 68, 24, 72], fill=PALETTE["exp_blue"])
    
    img.save(os.path.join(ASSETS_DIR, "ui", "windowskin.png"))
    print(f"Created: windowskin.png")

def create_item_icons():
    """创建物品图标集"""
    img = Image.new("RGBA", (128, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(img)
    
    # 0: 药水 (红色瓶)
    draw.rectangle([4, 4, 12, 14], fill=PALETTE["shirt_red"], outline=PALETTE["black"])
    draw.rectangle([6, 2, 10, 4], fill=PALETTE["dirt_light"])
    
    # 1: 超级药水 (橙色瓶)
    draw.rectangle([20, 4, 28, 14], fill=PALETTE["hp_yellow"], outline=PALETTE["black"])
    draw.rectangle([22, 2, 26, 4], fill=PALETTE["dirt_light"])
    
    # 2: 怪兽球 (红白)
    draw.ellipse([36, 4, 44, 12], fill=PALETTE["white"], outline=PALETTE["black"])
    draw.arc([36, 4, 44, 12], 0, 180, fill=PALETTE["shirt_red"], width=4)
    draw.line([36, 8, 44, 8], fill=PALETTE["black"])
    
    # 3: 树果 (粉色)
    draw.ellipse([52, 4, 60, 12], fill=PALETTE["flower_pink"], outline=PALETTE["black"])
    draw.line([56, 2, 58, 4], fill=PALETTE["leaf_dark"])
    
    # 4: 复活药
    draw.rectangle([68, 4, 76, 14], fill=PALETTE["water_mid"], outline=PALETTE["black"])
    draw.text([71, 6], "+", fill=PALETTE["white"])
    
    # 5: 钥匙
    draw.rectangle([86, 6, 90, 10], fill=PALETTE["hp_yellow"])
    draw.rectangle([90, 7, 94, 9], fill=PALETTE["hp_yellow"])
    
    # 6: 金钱袋
    draw.rectangle([100, 6, 108, 12], fill=PALETTE["hp_yellow"], outline=PALETTE["black"])
    draw.text([102, 7], "$", fill=PALETTE["black"])
    
    # 7: 地图
    draw.rectangle([116, 4, 124, 14], fill=PALETTE["dirt_light"], outline=PALETTE["black"])
    draw.line([118, 6, 122, 12], fill=PALETTE["leaf_dark"])
    
    img.save(os.path.join(ASSETS_DIR, "ui", "icons_items.png"))
    print(f"Created: icons_items.png")

def create_tileset_data():
    """创建瓦片集元数据"""
    data = {
        "id": "overworld",
        "tile_size": 16,
        "image": "assets/tilesets/overworld.png",
        "tiles": [
            {"index": 0, "tags": ["ground", "walkable"]},
            {"index": 1, "tags": ["ground", "walkable"]},
            {"index": 2, "tags": ["ground", "walkable"]},
            {"index": 3, "tags": ["grass", "encounter"]},
            {"index": 4, "tags": ["ground", "walkable"]},
            {"index": 5, "tags": ["ground", "walkable"]},
            {"index": 6, "tags": ["wall", "blocked"]},
            {"index": 7, "tags": ["wall", "blocked"]},
            {"index": 8, "tags": ["water", "blocked"]},
            {"index": 9, "tags": ["wall", "blocked"]},
            {"index": 10, "tags": ["wall", "blocked"]},
            {"index": 11, "tags": ["wall", "blocked"]},
            {"index": 12, "tags": ["wall", "blocked"]},
            {"index": 13, "tags": ["door", "interactable"]},
            {"index": 14, "tags": ["ground", "walkable"]},
            {"index": 15, "tags": ["sign", "interactable"]},
        ]
    }
    
    output_path = os.path.join(DATA_DIR, "tilesets", "overworld.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_map_town_01():
    """创建初始城镇地图"""
    width, height = 24, 18
    
    # 初始化层
    ground = [0] * (width * height)  # 草地
    decor = [-1] * (width * height)  # 装饰层
    
    # 地图设计 - 绿叶镇
    # 边缘树木
    for y in range(height):
        for x in range(width):
            idx = y * width + x
            # 边界树木
            if x == 0 or x == width - 1 or y == 0 or y == height - 1:
                if x % 2 == 0:
                    decor[idx] = 6  # 树冠
                else:
                    decor[idx] = 7  # 树干
            # 右下角出口 (通往1号道路)
            elif y == height - 2 and x >= width - 4:
                decor[idx] = 4  # 土地路径
            # 主角家位置 (左下)
            elif 2 <= x <= 6 and 10 <= y <= 14:
                if x == 2 or x == 6 or y == 10 or y == 14:
                    if 3 <= x <= 5 and y == 14:
                        decor[idx] = 13  # 门
                    else:
                        decor[idx] = 11  # 墙
                else:
                    ground[idx] = 14  # 石板路 (室内感)
            # 镇中心广场
            elif 10 <= x <= 14 and 6 <= y <= 10:
                ground[idx] = 14  # 石板路
            # 一些装饰性高草丛
            elif (x, y) in [(8, 4), (16, 5), (18, 12)]:
                decor[idx] = 3  # 高草丛
    
    data = {
        "id": "map_town_01",
        "name": "绿叶镇",
        "size": [width, height],
        "tileset": "overworld",
        "layers": [
            {"name": "ground", "type": "tile", "data": ground},
            {"name": "decor", "type": "tile", "data": decor}
        ],
        "events": [
            {"id": "ev_npc_mom", "type": "npc", "pos": [4, 12], "npc_id": "npc_mom"},
            {"id": "ev_sign_welcome", "type": "sign", "pos": [12, 5], "text": "绿叶镇 - 冒险开始的地方"},
        ],
        "exits": [
            {"to": "map_route_01", "from": [23, 16], "to_pos": [0, 16]}
        ]
    }
    
    output_path = os.path.join(DATA_DIR, "maps", "map_town_01.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_npcs():
    """创建 NPC 数据"""
    data = [
        {
            "id": "npc_mom",
            "name": "妈妈",
            "sprite": "assets/characters/npc_mom.png",
            "facing": "down",
            "dialogue": "dialogue_mom_intro"
        }
    ]
    
    output_path = os.path.join(DATA_DIR, "npcs", "npcs.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_dialogue():
    """创建对话数据"""
    data = {
        "id": "dialogue_mom_intro",
        "lines": [
            {"speaker": "妈妈", "text": "早安，我的孩子！今天是个适合冒险的好日子。"},
            {"speaker": "妈妈", "text": "我们的小镇虽小，但充满了温馨。"},
            {"speaker": "妈妈", "text": "听说镇子东边的草丛里偶尔会出现野生的怪物..."},
            {"speaker": "妈妈", "text": "如果你准备好了，就从右边的出口出发吧！路上小心哦~"}
        ]
    }
    
    output_path = os.path.join(DATA_DIR, "dialogue", "town_intro.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_monsters():
    """创建怪物数据"""
    data = [
        {
            "id": "m001_sprouty",
            "name": "苗苗",
            "name_en": "Sprouty",
            "types": ["grass"],
            "base_stats": {
                "hp": 45,
                "atk": 49,
                "def": 49,
                "spd": 45,
                "spa": 65,
                "spd2": 65
            },
            "growth": "medium",
            "moves": ["tackle", "leaf_burst"],
            "evolves_to": None,
            "description": "一只可爱的草系怪物。头顶的叶子会随着心情轻轻摇摆。"
        }
    ]
    
    output_path = os.path.join(DATA_DIR, "monsters", "monsters.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_moves():
    """创建招式数据"""
    data = [
        {
            "id": "tackle",
            "name": "撞击",
            "name_en": "Tackle",
            "type": "normal",
            "category": "physical",
            "power": 40,
            "accuracy": 100,
            "pp": 35,
            "description": "用身体撞击对手。",
            "effects": []
        },
        {
            "id": "leaf_burst",
            "name": "叶爆",
            "name_en": "Leaf Burst",
            "type": "grass",
            "category": "special",
            "power": 40,
            "accuracy": 100,
            "pp": 25,
            "description": "射出锋利的叶片攻击对手。",
            "effects": []
        },
        {
            "id": "growl",
            "name": "吼叫",
            "name_en": "Growl",
            "type": "normal",
            "category": "status",
            "power": 0,
            "accuracy": 100,
            "pp": 40,
            "description": "发出可怕的吼叫，降低对手攻击。",
            "effects": [{"type": "stat_change", "target": "enemy", "stat": "atk", "change": -1}]
        }
    ]
    
    output_path = os.path.join(DATA_DIR, "moves", "moves.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_encounters():
    """创建遭遇表"""
    data = {
        "map_id": "map_town_01",
        "encounters": [
            {"monster_id": "m001_sprouty", "min_lv": 2, "max_lv": 4, "weight": 60},
        ],
        "note": "绿叶镇为安全区，草丛中遭遇率较低"
    }
    
    output_path = os.path.join(DATA_DIR, "encounters", "map_town_01.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def create_items():
    """创建物品数据"""
    data = [
        {
            "id": "potion",
            "name": "伤药",
            "name_en": "Potion",
            "type": "consumable",
            "desc": "恢复一只怪物 20 HP。",
            "effects": [{"type": "heal_hp", "value": 20}],
            "price": 100
        },
        {
            "id": "super_potion",
            "name": "好伤药",
            "name_en": "Super Potion",
            "type": "consumable",
            "desc": "恢复一只怪物 50 HP。",
            "effects": [{"type": "heal_hp", "value": 50}],
            "price": 300
        },
        {
            "id": "monster_ball",
            "name": "怪兽球",
            "name_en": "Monster Ball",
            "type": "ball",
            "desc": "用于捕捉野生怪物的道具。",
            "effects": [{"type": "catch", "rate": 1.0}],
            "price": 200
        },
        {
            "id": "berry",
            "name": "树果",
            "name_en": "Berry",
            "type": "consumable",
            "desc": "携带后，在危急时自动恢复 10 HP。",
            "effects": [{"type": "heal_hp", "value": 10}],
            "price": 50
        }
    ]
    
    output_path = os.path.join(DATA_DIR, "items", "items.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Created: {output_path}")

def main():
    print("=" * 50)
    print("Emerald 素材生成开始")
    print("=" * 50)
    
    # 创建目录
    for d in ["tilesets", "characters", "monsters", "ui"]:
        os.makedirs(os.path.join(ASSETS_DIR, d), exist_ok=True)
    for d in ["tilesets", "maps", "npcs", "dialogue", "monsters", "moves", "encounters", "items"]:
        os.makedirs(os.path.join(DATA_DIR, d), exist_ok=True)
    
    print("\n[图像素材]")
    create_tileset()
    create_hero_sprite()
    create_npc_mom()
    create_sprouty()
    create_windowskin()
    create_item_icons()
    
    print("\n[数据配置]")
    create_tileset_data()
    create_map_town_01()
    create_npcs()
    create_dialogue()
    create_monsters()
    create_moves()
    create_encounters()
    create_items()
    
    print("\n" + "=" * 50)
    print("素材生成完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()
