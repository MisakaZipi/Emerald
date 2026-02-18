#!/usr/bin/env python3
"""
生成所有怪物详细图像 - 根据ART_AGENT_TASK.md设计描述
16只怪物 × 3视角 (front/back/icon)
"""

from PIL import Image, ImageDraw
import os
import math

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "monsters")

os.makedirs(ASSETS_DIR, exist_ok=True)

# 绿宝石风格调色板
PALETTE = {
    "transparent": (0, 0, 0, 0),
    "black": (33, 33, 33, 255),
    "white": (255, 255, 255, 255),
    
    # 草系 - 绿色调
    "grass_light": (144, 238, 144, 255),   # 嫩绿 #90ee90
    "grass_mid": (34, 139, 34, 255),       # 翠绿 #228b22
    "grass_dark": (0, 100, 0, 255),        # 深绿 #006400
    "grass_yellow": (154, 205, 50, 255),   # 黄绿 #9acd32
    "flower_pink": (255, 182, 193, 255),   # 粉红 #ffb6c1
    "flower_red": (220, 20, 60, 255),      # 鲜红 #dc143c
    "earth": (210, 180, 140, 255),         # 土黄 #d2b48c
    
    # 火系 - 红橙调
    "fire_light": (255, 69, 0, 255),       # 橙红 #ff4500
    "fire_mid": (255, 140, 0, 255),        # 深橙 #ff8c00
    "fire_dark": (139, 0, 0, 255),         # 暗红 #8b0000
    "fire_gold": (255, 215, 0, 255),       # 金色 #ffd700
    "fire_black": (47, 0, 0, 255),         # 黑红 #2f0000
    "bear_brown": (205, 92, 92, 255),      # 棕红 #cd5c5c
    
    # 水系 - 蓝调
    "water_light": (135, 206, 235, 255),   # 天蓝 #87ceeb
    "water_mid": (0, 191, 255, 255),       # 湖蓝 #00bfff
    "water_dark": (65, 105, 225, 255),     # 宝蓝 #4169e1
    "water_deep": (0, 0, 139, 255),        # 深蓝 #00008b
    "water_cyan": (0, 206, 209, 255),      # 青 #00ced1
    
    # 虫系 - 黄绿/棕
    "bug_yellow": (154, 205, 50, 255),     # 黄绿
    "bug_brown": (139, 69, 19, 255),       # 棕色 #8b4513
    "cocoon_cream": (245, 245, 220, 255),  # 米色 #f5f5dc
    
    # 一般系
    "normal_fur": (210, 180, 140, 255),    # 棕白
    "normal_gray": (169, 169, 169, 255),   # 灰
    "normal_dark": (101, 67, 33, 255),     # 深棕
    
    # 岩石系
    "rock_gray": (128, 128, 128, 255),     # 灰
    "rock_dark": (105, 105, 105, 255),     # 深灰
    "rock_light": (192, 192, 192, 255),    # 浅灰
    "rock_brown": (112, 128, 144, 255),    # 灰褐
    "ground": (139, 119, 101, 255),        # 土色
    
    # 通用
    "eye_black": (20, 20, 20, 255),
    "eye_white": (255, 255, 240, 255),
    "cheek": (255, 160, 122, 255),
}

def draw_ellipse(img, cx, cy, rx, ry, color_key):
    """绘制椭圆"""
    draw = ImageDraw.Draw(img)
    draw.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=PALETTE[color_key])

def draw_circle(img, cx, cy, r, color_key):
    """绘制圆形"""
    draw_ellipse(img, cx, cy, r, r, color_key)

def draw_rect(img, x1, y1, x2, y2, color_key):
    """绘制矩形"""
    draw = ImageDraw.Draw(img)
    draw.rectangle([x1, y1, x2, y2], fill=PALETTE[color_key])

def draw_polygon(img, points, color_key):
    """绘制多边形"""
    draw = ImageDraw.Draw(img)
    draw.polygon(points, fill=PALETTE[color_key])

def draw_line(img, x1, y1, x2, y2, color_key, width=1):
    """绘制线条"""
    draw = ImageDraw.Draw(img)
    draw.line([(x1, y1), (x2, y2)], fill=PALETTE[color_key], width=width)

# ==================== 草系进化链 ====================

def create_sprouty():
    """m001 苗苗 - 小树苗，圆润身体，头顶两片嫩叶"""
    # 正面
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 身体 - 圆润的小树苗
    draw_ellipse(front, 32, 40, 14, 12, "grass_light")
    draw_ellipse(front, 32, 40, 10, 8, "grass_mid")
    
    # 头顶两片嫩叶
    draw_polygon(front, [(28, 28), (24, 18), (32, 22), (40, 18), (36, 28)], "grass_light")
    draw_polygon(front, [(26, 30), (22, 20), (28, 26)], "grass_mid")
    draw_polygon(front, [(38, 30), (42, 20), (36, 26)], "grass_mid")
    
    # 脸
    draw_ellipse(front, 28, 36, 2, 3, "eye_black")  # 左眼
    draw_ellipse(front, 36, 36, 2, 3, "eye_black")  # 右眼
    draw_ellipse(front, 29, 37, 1, 1, "eye_white")  # 高光
    draw_ellipse(front, 37, 37, 1, 1, "eye_white")
    draw_arc(front, 30, 42, 34, 44, 0, 180, "eye_black", 1)  # 微笑
    
    # 腮红
    draw_circle(front, 24, 40, 3, "cheek")
    draw_circle(front, 40, 40, 3, "cheek")
    
    # 底部泥土
    draw_ellipse(front, 32, 52, 12, 4, "earth")
    
    front.save(os.path.join(ASSETS_DIR, "m001_sprouty_front.png"))
    
    # 背面 - 简化版
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 40, 14, 12, "grass_mid")
    draw_polygon(back, [(28, 28), (24, 18), (32, 22), (40, 18), (36, 28)], "grass_light")
    back.save(os.path.join(ASSETS_DIR, "m001_sprouty_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 20, 8, 6, "grass_light")
    draw_ellipse(icon, 14, 14, 2, 2, "grass_mid")
    draw_ellipse(icon, 18, 14, 2, 2, "grass_mid")
    draw_ellipse(icon, 15, 15, 1, 1, "eye_white")
    draw_ellipse(icon, 19, 15, 1, 1, "eye_white")
    icon.save(os.path.join(ASSETS_DIR, "m001_sprouty_icon.png"))
    print("Created: m001_sprouty")

def create_bloomster():
    """m002 花叶兽 - 两足行走，背上花苞，手臂变成叶子"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 身体
    draw_ellipse(front, 32, 38, 16, 14, "grass_mid")
    draw_ellipse(front, 32, 38, 12, 10, "grass_light")
    
    # 头部
    draw_circle(front, 32, 24, 10, "grass_mid")
    
    # 背上的花苞
    draw_ellipse(front, 32, 18, 8, 10, "flower_pink")
    draw_ellipse(front, 32, 16, 6, 4, "flower_red")
    
    # 叶子手臂
    draw_polygon(front, [(16, 32), (8, 28), (14, 36)], "grass_light")
    draw_polygon(front, [(48, 32), (56, 28), (50, 36)], "grass_light")
    
    # 腿
    draw_rect(front, 24, 48, 28, 56, "grass_dark")
    draw_rect(front, 36, 48, 40, 56, "grass_dark")
    
    # 脸部
    draw_ellipse(front, 28, 22, 2, 3, "eye_black")
    draw_ellipse(front, 36, 22, 2, 3, "eye_black")
    draw_arc(front, 30, 28, 34, 30, 0, 180, "eye_black", 1)
    
    front.save(os.path.join(ASSETS_DIR, "m002_bloomster_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 38, 16, 14, "grass_mid")
    draw_ellipse(back, 32, 18, 10, 12, "flower_pink")
    back.save(os.path.join(ASSETS_DIR, "m002_bloomster_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 18, 8, 7, "grass_mid")
    draw_ellipse(icon, 16, 10, 5, 6, "flower_pink")
    icon.save(os.path.join(ASSETS_DIR, "m002_bloomster_icon.png"))
    print("Created: m002_bloomster")

def create_titanbloom():
    """m003 巨花皇 - 巨大花朵在背上，藤蔓手臂，威严姿态"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 巨大身体
    draw_ellipse(front, 32, 36, 20, 18, "grass_dark")
    
    # 背上的巨大花朵
    draw_ellipse(front, 32, 16, 18, 16, "flower_red")
    draw_ellipse(front, 32, 14, 12, 8, "fire_gold")  # 花蕊
    
    # 花瓣细节
    for angle in [0, 45, 90, 135, 180, 225, 270, 315]:
        rad = math.radians(angle)
        x1 = 32 + int(12 * math.cos(rad))
        y1 = 16 + int(10 * math.sin(rad))
        x2 = 32 + int(18 * math.cos(rad))
        y2 = 16 + int(14 * math.sin(rad))
        draw_line(front, x1, y1, x2, y2, "flower_red", 2)
    
    # 藤蔓手臂
    draw_line(front, 14, 32, 6, 24, "grass_mid", 3)
    draw_line(front, 50, 32, 58, 24, "grass_mid", 3)
    draw_circle(front, 6, 22, 4, "grass_light")
    draw_circle(front, 58, 22, 4, "grass_light")
    
    # 威严的脸
    draw_ellipse(front, 26, 30, 3, 4, "eye_black")
    draw_ellipse(front, 38, 30, 3, 4, "eye_black")
    draw_line(front, 28, 40, 36, 40, "eye_black", 2)  # 严肃嘴
    
    front.save(os.path.join(ASSETS_DIR, "m003_titanbloom_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 36, 20, 18, "grass_dark")
    draw_ellipse(back, 32, 14, 20, 16, "flower_red")
    draw_ellipse(back, 32, 12, 14, 10, "fire_gold")
    back.save(os.path.join(ASSETS_DIR, "m003_titanbloom_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 20, 10, 8, "grass_dark")
    draw_ellipse(icon, 16, 10, 8, 6, "flower_red")
    icon.save(os.path.join(ASSETS_DIR, "m003_titanbloom_icon.png"))
    print("Created: m003_titanbloom")

# ==================== 火系进化链 ====================

def create_embercub():
    """m004 小火熊 - 小熊，尾巴火焰，腹部浅色"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 身体
    draw_ellipse(front, 32, 40, 12, 10, "bear_brown")
    draw_ellipse(front, 32, 42, 8, 6, "fire_light")  # 浅色腹部
    
    # 头
    draw_circle(front, 32, 26, 10, "bear_brown")
    draw_ellipse(front, 32, 32, 6, 4, "fire_light")  # 嘴部浅色
    
    # 耳朵
    draw_circle(front, 22, 20, 4, "bear_brown")
    draw_circle(front, 42, 20, 4, "bear_brown")
    
    # 眼睛 - 活泼好奇
    draw_ellipse(front, 28, 24, 3, 4, "eye_black")
    draw_ellipse(front, 36, 24, 3, 4, "eye_black")
    draw_ellipse(front, 29, 25, 1, 1, "eye_white")
    draw_ellipse(front, 37, 25, 1, 1, "eye_white")
    
    # 鼻子
    draw_circle(front, 32, 30, 2, "eye_black")
    
    # 尾巴火焰
    draw_polygon(front, [(46, 42), (52, 32), (56, 40), (54, 48), (48, 46)], "fire_mid")
    draw_polygon(front, [(50, 40), (52, 34), (54, 38)], "fire_gold")
    
    # 四肢
    draw_ellipse(front, 20, 48, 4, 6, "bear_brown")
    draw_ellipse(front, 44, 48, 4, 6, "bear_brown")
    
    front.save(os.path.join(ASSETS_DIR, "m004_embercub_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 40, 12, 10, "bear_brown")
    draw_circle(back, 32, 26, 10, "bear_brown")
    draw_polygon(back, [(46, 42), (54, 30), (58, 42), (52, 50)], "fire_mid")
    back.save(os.path.join(ASSETS_DIR, "m004_embercub_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 14, 18, 6, 5, "bear_brown")
    draw_ellipse(icon, 22, 18, 3, 4, "fire_mid")
    icon.save(os.path.join(ASSETS_DIR, "m004_embercub_icon.png"))
    print("Created: m004_embercub")

def create_inferbear():
    """m005 烈焰熊 - 站立熊，火焰更旺，肌肉线条"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 肌肉身体
    draw_ellipse(front, 32, 36, 16, 14, "fire_dark")
    draw_ellipse(front, 32, 38, 10, 8, "bear_brown")
    
    # 头
    draw_ellipse(front, 32, 22, 12, 10, "fire_dark")
    
    # 火焰鬃毛
    for i in range(5):
        angle = i * 30 - 60
        rad = math.radians(angle)
        x = 32 + int(14 * math.cos(rad))
        y = 18 + int(8 * math.sin(rad))
        draw_circle(front, x, y, 4, "fire_mid")
    
    # 燃烧的尾巴
    draw_polygon(front, [(50, 44), (58, 28), (62, 38), (60, 50), (54, 48)], "fire_mid")
    draw_polygon(front, [(56, 38), (60, 30), (62, 36)], "fire_gold")
    
    # 勇猛的眼睛
    draw_ellipse(front, 26, 20, 4, 5, "eye_black")
    draw_ellipse(front, 38, 20, 4, 5, "eye_black")
    draw_line(front, 26, 20, 30, 22, "eye_black", 2)  # 锐利的眉毛
    draw_line(front, 34, 22, 38, 20, "eye_black", 2)
    
    # 强壮的手臂
    draw_ellipse(front, 16, 36, 6, 10, "fire_dark")
    draw_ellipse(front, 48, 36, 6, 10, "fire_dark")
    
    front.save(os.path.join(ASSETS_DIR, "m005_inferbear_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 36, 16, 14, "fire_dark")
    draw_ellipse(back, 32, 22, 12, 10, "fire_dark")
    draw_polygon(back, [(50, 44), (60, 24), (64, 40), (56, 52)], "fire_mid")
    back.save(os.path.join(ASSETS_DIR, "m005_inferbear_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 18, 8, 7, "fire_dark")
    draw_ellipse(icon, 24, 14, 4, 6, "fire_mid")
    icon.save(os.path.join(ASSETS_DIR, "m005_inferbear_icon.png"))
    print("Created: m005_inferbear")

def create_volcanic_bear():
    """m006 火山巨熊 - 巨型熊，背上有火山状突起，岩浆纹路"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 巨大身体
    draw_ellipse(front, 32, 38, 22, 18, "fire_black")
    
    # 背上火山突起
    draw_ellipse(front, 32, 16, 16, 14, "rock_dark")
    draw_ellipse(front, 32, 12, 8, 6, "fire_gold")  # 火山口
    
    # 岩浆纹路
    draw_line(front, 20, 30, 16, 20, "fire_light", 2)
    draw_line(front, 44, 30, 48, 20, "fire_light", 2)
    draw_line(front, 32, 34, 32, 24, "fire_gold", 2)
    
    # 霸气的头
    draw_ellipse(front, 32, 26, 14, 12, "fire_black")
    
    # 燃烧的眼睛
    draw_ellipse(front, 26, 24, 4, 5, "eye_black")
    draw_ellipse(front, 38, 24, 4, 5, "eye_black")
    draw_circle(front, 27, 25, 2, "fire_gold")  # 金色瞳孔
    draw_circle(front, 39, 25, 2, "fire_gold")
    
    # 巨大的手臂
    draw_ellipse(front, 12, 38, 8, 14, "fire_black")
    draw_ellipse(front, 52, 38, 8, 14, "fire_black")
    
    # 岩浆在手掌
    draw_circle(front, 12, 48, 4, "fire_light")
    draw_circle(front, 52, 48, 4, "fire_light")
    
    front.save(os.path.join(ASSETS_DIR, "m006_volcanic_bear_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 38, 22, 18, "fire_black")
    draw_ellipse(back, 32, 14, 18, 16, "rock_dark")
    draw_ellipse(back, 32, 10, 10, 8, "fire_gold")
    back.save(os.path.join(ASSETS_DIR, "m006_volcanic_bear_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 20, 10, 8, "fire_black")
    draw_ellipse(icon, 16, 10, 8, 6, "fire_gold")
    icon.save(os.path.join(ASSETS_DIR, "m006_volcanic_bear_icon.png"))
    print("Created: m006_volcanic_bear")

# ==================== 水系进化链 ====================

def create_aqualing():
    """m007 小水灵 - 小海龟/海豹混合，壳上有水滴图案"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 圆润身体
    draw_ellipse(front, 32, 40, 14, 10, "water_light")
    
    # 壳/背部
    draw_ellipse(front, 32, 36, 12, 8, "water_dark")
    # 水滴图案
    draw_circle(front, 28, 34, 2, "water_cyan")
    draw_circle(front, 36, 34, 2, "water_cyan")
    draw_circle(front, 32, 38, 2, "water_cyan")
    
    # 头部
    draw_circle(front, 32, 24, 10, "water_light")
    
    # 鳍状四肢
    draw_ellipse(front, 16, 40, 5, 8, "water_light")
    draw_ellipse(front, 48, 40, 5, 8, "water_light")
    
    # 温和的眼睛
    draw_ellipse(front, 28, 22, 3, 4, "eye_black")
    draw_ellipse(front, 36, 22, 3, 4, "eye_black")
    draw_ellipse(front, 29, 23, 1, 1, "eye_white")
    draw_ellipse(front, 37, 23, 1, 1, "eye_white")
    
    # 微笑
    draw_arc(front, 30, 28, 34, 30, 0, 180, "eye_black", 1)
    
    front.save(os.path.join(ASSETS_DIR, "m007_aqualing_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 40, 14, 10, "water_light")
    draw_ellipse(back, 32, 36, 12, 8, "water_dark")
    back.save(os.path.join(ASSETS_DIR, "m007_aqualing_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 20, 7, 5, "water_light")
    draw_ellipse(icon, 16, 14, 6, 4, "water_dark")
    icon.save(os.path.join(ASSETS_DIR, "m007_aqualing_icon.png"))
    print("Created: m007_aqualing")

def create_aquador():
    """m008 水灵兽 - 流线型身体，鳍状四肢，尾巴展开"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 流线身体
    draw_ellipse(front, 32, 38, 18, 12, "water_mid")
    
    # 头部
    draw_ellipse(front, 32, 24, 12, 10, "water_mid")
    
    # 优雅的鳍
    draw_polygon(front, [(14, 32), (8, 24), (16, 30)], "water_light")
    draw_polygon(front, [(50, 32), (56, 24), (48, 30)], "water_light")
    
    # 展开的尾巴
    draw_polygon(front, [(26, 48), (20, 56), (32, 52), (44, 56), (38, 48)], "water_light")
    
    # 优雅的眼睛
    draw_ellipse(front, 28, 22, 3, 4, "eye_black")
    draw_ellipse(front, 36, 22, 3, 4, "eye_black")
    
    front.save(os.path.join(ASSETS_DIR, "m008_aquador_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 38, 18, 12, "water_mid")
    draw_ellipse(back, 32, 24, 12, 10, "water_mid")
    draw_polygon(back, [(20, 50), (14, 58), (32, 54), (50, 58), (44, 50)], "water_light")
    back.save(os.path.join(ASSETS_DIR, "m008_aquador_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 16, 8, 6, "water_mid")
    draw_polygon(icon, [(12, 22), (8, 26), (16, 24), (24, 26), (20, 22)], "water_light")
    icon.save(os.path.join(ASSETS_DIR, "m008_aquador_icon.png"))
    print("Created: m008_aquador")

def create_hydrotitan():
    """m009 海洋泰坦 - 巨大海洋生物，触手/鳍，发光纹路"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 巨大身体
    draw_ellipse(front, 32, 36, 22, 16, "water_deep")
    
    # 触手
    for i in range(4):
        angle = i * 45 + 22
        rad = math.radians(angle)
        x1 = 32 + int(16 * math.cos(rad))
        y1 = 44 + int(8 * math.sin(rad))
        x2 = 32 + int(26 * math.cos(rad))
        y2 = 48 + int(12 * math.sin(rad))
        draw_line(front, x1, y1, x2, y2, "water_mid", 3)
    
    # 发光纹路
    draw_line(front, 20, 32, 44, 32, "water_cyan", 2)
    draw_line(front, 24, 36, 40, 36, "water_cyan", 2)
    
    # 神秘的头
    draw_ellipse(front, 32, 22, 14, 12, "water_deep")
    
    # 发光的眼睛
    draw_circle(front, 28, 20, 3, "water_cyan")
    draw_circle(front, 36, 20, 3, "water_cyan")
    
    # 背鳍
    draw_polygon(front, [(32, 8), (24, 18), (40, 18)], "water_mid")
    
    front.save(os.path.join(ASSETS_DIR, "m009_hydrotitan_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 36, 22, 16, "water_deep")
    draw_polygon(back, [(32, 10), (22, 20), (42, 20)], "water_mid")
    back.save(os.path.join(ASSETS_DIR, "m009_hydrotitan_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 18, 10, 7, "water_deep")
    draw_circle(icon, 14, 14, 2, "water_cyan")
    draw_circle(icon, 18, 14, 2, "water_cyan")
    icon.save(os.path.join(ASSETS_DIR, "m009_hydrotitan_icon.png"))
    print("Created: m009_hydrotitan")

# ==================== 虫系进化链 ====================

def create_bugnome():
    """m010 虫虫 - 常见虫系，弱小"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 小身体
    draw_ellipse(front, 32, 40, 10, 8, "bug_yellow")
    
    # 头部
    draw_circle(front, 32, 28, 8, "bug_yellow")
    
    # 触角
    draw_line(front, 26, 22, 22, 14, "bug_brown", 2)
    draw_line(front, 38, 22, 42, 14, "bug_brown", 2)
    draw_circle(front, 22, 14, 2, "bug_brown")
    draw_circle(front, 42, 14, 2, "bug_brown")
    
    # 小眼睛
    draw_circle(front, 29, 28, 2, "eye_black")
    draw_circle(front, 35, 28, 2, "eye_black")
    
    # 小翅膀
    draw_ellipse(front, 22, 36, 4, 6, "grass_light")
    draw_ellipse(front, 42, 36, 4, 6, "grass_light")
    
    front.save(os.path.join(ASSETS_DIR, "m010_bugnome_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 40, 10, 8, "bug_yellow")
    draw_circle(back, 32, 28, 8, "bug_yellow")
    back.save(os.path.join(ASSETS_DIR, "m010_bugnome_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 20, 6, 4, "bug_yellow")
    draw_circle(icon, 16, 14, 4, "bug_yellow")
    icon.save(os.path.join(ASSETS_DIR, "m010_bugnome_icon.png"))
    print("Created: m010_bugnome")

def create_cocoon():
    """m011 茧蛹 - 虫虫进化，茧中积蓄"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 茧身
    draw_ellipse(front, 32, 36, 12, 16, "cocoon_cream")
    draw_ellipse(front, 32, 36, 10, 14, "bug_yellow")
    
    # 茧的纹路
    draw_line(front, 24, 30, 40, 30, "bug_brown", 1)
    draw_line(front, 22, 36, 42, 36, "bug_brown", 1)
    draw_line(front, 24, 42, 40, 42, "bug_brown", 1)
    
    # 隐约的眼睛
    draw_ellipse(front, 28, 34, 2, 3, "eye_black")
    draw_ellipse(front, 36, 34, 2, 3, "eye_black")
    
    front.save(os.path.join(ASSETS_DIR, "m011_cocoon_front.png"))
    
    # 背面 - 一样
    back = front.copy()
    back.save(os.path.join(ASSETS_DIR, "m011_cocoon_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 18, 7, 8, "cocoon_cream")
    draw_ellipse(icon, 16, 18, 6, 7, "bug_yellow")
    icon.save(os.path.join(ASSETS_DIR, "m011_cocoon_icon.png"))
    print("Created: m011_cocoon")

def create_butterfly():
    """m012 幻彩蝶 - 虫/飞行，翅膀鳞粉幻觉"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 身体
    draw_ellipse(front, 32, 36, 6, 14, "bug_brown")
    
    # 大翅膀 - 左
    draw_ellipse(front, 18, 30, 12, 16, "bug_yellow")
    draw_ellipse(front, 18, 30, 10, 14, "flower_pink")
    draw_circle(front, 14, 22, 4, "water_cyan")  # 斑点
    
    # 大翅膀 - 右
    draw_ellipse(front, 46, 30, 12, 16, "bug_yellow")
    draw_ellipse(front, 46, 30, 10, 14, "flower_pink")
    draw_circle(front, 50, 22, 4, "water_cyan")
    
    # 头部
    draw_circle(front, 32, 22, 6, "bug_brown")
    
    # 大眼睛
    draw_ellipse(front, 30, 20, 2, 4, "eye_black")
    draw_ellipse(front, 34, 20, 2, 4, "eye_black")
    
    # 触角
    draw_line(front, 28, 16, 24, 10, "bug_brown", 2)
    draw_line(front, 36, 16, 40, 10, "bug_brown", 2)
    
    front.save(os.path.join(ASSETS_DIR, "m012_butterfly_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 36, 6, 14, "bug_brown")
    draw_ellipse(back, 18, 32, 10, 14, "grass_dark")
    draw_ellipse(back, 46, 32, 10, 14, "grass_dark")
    back.save(os.path.join(ASSETS_DIR, "m012_butterfly_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 10, 16, 5, 7, "bug_yellow")
    draw_ellipse(icon, 22, 16, 5, 7, "bug_yellow")
    draw_ellipse(icon, 16, 20, 3, 6, "bug_brown")
    icon.save(os.path.join(ASSETS_DIR, "m012_butterfly_icon.png"))
    print("Created: m012_butterfly")

# ==================== 一般系进化链 ====================

def create_furball():
    """m013 毛球 - 毛茸茸，温顺"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 毛茸茸身体 - 用多个圆表示毛
    for i in range(8):
        angle = i * 45
        rad = math.radians(angle)
        x = 32 + int(10 * math.cos(rad))
        y = 36 + int(8 * math.sin(rad))
        draw_circle(front, x, y, 6, "normal_fur")
    draw_circle(front, 32, 36, 10, "normal_fur")
    
    # 脸
    draw_circle(front, 32, 32, 8, "normal_fur")
    
    # 小耳朵
    draw_circle(front, 24, 26, 4, "normal_fur")
    draw_circle(front, 40, 26, 4, "normal_fur")
    
    # 圆眼睛
    draw_circle(front, 28, 32, 3, "eye_black")
    draw_circle(front, 36, 32, 3, "eye_black")
    draw_circle(front, 29, 31, 1, "eye_white")
    draw_circle(front, 37, 31, 1, "eye_white")
    
    # 小鼻子
    draw_circle(front, 32, 36, 2, "eye_black")
    
    front.save(os.path.join(ASSETS_DIR, "m013_furball_front.png"))
    
    # 背面 - 毛球
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    for i in range(10):
        angle = i * 36
        rad = math.radians(angle)
        x = 32 + int(12 * math.cos(rad))
        y = 36 + int(10 * math.sin(rad))
        draw_circle(back, x, y, 7, "normal_fur")
    draw_circle(back, 32, 36, 12, "normal_fur")
    back.save(os.path.join(ASSETS_DIR, "m013_furball_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_circle(icon, 16, 16, 8, "normal_fur")
    draw_circle(icon, 16, 16, 6, "normal_gray")
    icon.save(os.path.join(ASSETS_DIR, "m013_furball_icon.png"))
    print("Created: m013_furball")

def create_furbeast():
    """m014 狂暴兽 - 毛球进化，暴躁"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 更大更凶猛的身体
    draw_ellipse(front, 32, 40, 18, 14, "normal_dark")
    
    # 头部
    draw_ellipse(front, 32, 26, 14, 12, "normal_dark")
    
    # 尖耳朵
    draw_polygon(front, [(20, 20), (16, 10), (26, 16)], "normal_dark")
    draw_polygon(front, [(44, 20), (48, 10), (38, 16)], "normal_dark")
    
    # 凶狠的眼睛
    draw_ellipse(front, 26, 24, 4, 5, "eye_black")
    draw_ellipse(front, 38, 24, 4, 5, "eye_black")
    draw_line(front, 22, 20, 30, 24, "eye_black", 2)  # 愤怒的眉毛
    draw_line(front, 34, 24, 42, 20, "eye_black", 2)
    
    # 尖牙
    draw_polygon(front, [(28, 34), (30, 40), (32, 34)], "eye_white")
    draw_polygon(front, [(36, 34), (34, 40), (32, 34)], "eye_white")
    
    # 利爪
    draw_line(front, 14, 44, 10, 52, "eye_black", 3)
    draw_line(front, 50, 44, 54, 52, "eye_black", 3)
    
    front.save(os.path.join(ASSETS_DIR, "m014_furbeast_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_ellipse(back, 32, 40, 18, 14, "normal_dark")
    draw_ellipse(back, 32, 26, 14, 12, "normal_dark")
    back.save(os.path.join(ASSETS_DIR, "m014_furbeast_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_ellipse(icon, 16, 20, 9, 7, "normal_dark")
    draw_ellipse(icon, 16, 12, 7, 5, "normal_dark")
    icon.save(os.path.join(ASSETS_DIR, "m014_furbeast_icon.png"))
    print("Created: m014_furbeast")

# ==================== 岩石系进化链 ====================

def create_rockling():
    """m015 小石怪 - 岩石系，坚硬矿石"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 石头身体
    draw_polygon(front, [(24, 48), (20, 32), (32, 20), (44, 32), (40, 48)], "rock_gray")
    draw_polygon(front, [(26, 44), (23, 34), (32, 26), (41, 34), (38, 44)], "rock_light")
    
    # 石头纹理
    draw_line(front, 26, 36, 30, 40, "rock_dark", 1)
    draw_line(front, 34, 32, 38, 38, "rock_dark", 1)
    
    # 小眼睛
    draw_circle(front, 28, 32, 2, "eye_black")
    draw_circle(front, 36, 32, 2, "eye_black")
    
    # 小石头手臂
    draw_circle(front, 18, 40, 4, "rock_gray")
    draw_circle(front, 46, 40, 4, "rock_gray")
    
    front.save(os.path.join(ASSETS_DIR, "m015_rockling_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_polygon(back, [(24, 48), (20, 32), (32, 20), (44, 32), (40, 48)], "rock_gray")
    back.save(os.path.join(ASSETS_DIR, "m015_rockling_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_polygon(icon, [(10, 24), (8, 16), (16, 10), (24, 16), (22, 24)], "rock_gray")
    icon.save(os.path.join(ASSETS_DIR, "m015_rockling_icon.png"))
    print("Created: m015_rockling")

def create_rockgolem():
    """m016 岩石巨像 - 移动的山峰，防御力极高"""
    front = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(front)
    
    # 巨大石头身体
    draw_polygon(front, [(16, 56), (12, 36), (24, 20), (40, 16), (52, 28), (56, 48), (48, 56)], "rock_dark")
    
    # 身体细节 - 岩石层次
    draw_polygon(front, [(20, 50), (17, 38), (28, 26), (40, 24), (48, 32), (50, 46), (42, 50)], "rock_gray")
    
    # 裂缝纹理
    draw_line(front, 24, 36, 32, 42, "rock_brown", 2)
    draw_line(front, 36, 30, 44, 38, "rock_brown", 2)
    draw_line(front, 28, 48, 38, 44, "rock_brown", 2)
    
    # 发光的眼睛
    draw_circle(front, 26, 32, 3, "eye_black")
    draw_circle(front, 42, 28, 3, "eye_black")
    draw_circle(front, 27, 31, 1, "fire_gold")
    draw_circle(front, 43, 27, 1, "fire_gold")
    
    # 巨大的石头拳头
    draw_circle(front, 10, 44, 8, "rock_dark")
    draw_circle(front, 58, 40, 8, "rock_dark")
    
    front.save(os.path.join(ASSETS_DIR, "m016_rockgolem_front.png"))
    
    # 背面
    back = Image.new("RGBA", (64, 64), PALETTE["transparent"])
    draw = ImageDraw.Draw(back)
    draw_polygon(back, [(16, 56), (12, 36), (24, 20), (40, 16), (52, 28), (56, 48), (48, 56)], "rock_dark")
    draw_polygon(back, [(20, 50), (17, 38), (28, 26), (40, 24), (48, 32), (50, 46), (42, 50)], "rock_gray")
    back.save(os.path.join(ASSETS_DIR, "m016_rockgolem_back.png"))
    
    # 图标
    icon = Image.new("RGBA", (32, 32), PALETTE["transparent"])
    draw = ImageDraw.Draw(icon)
    draw_polygon(icon, [(8, 26), (6, 18), (14, 12), (24, 10), (28, 18), (26, 26)], "rock_dark")
    icon.save(os.path.join(ASSETS_DIR, "m016_rockgolem_icon.png"))
    print("Created: m016_rockgolem")

def draw_arc(img, x1, y1, x2, y2, start, end, color_key, width=1):
    """绘制弧线"""
    draw = ImageDraw.Draw(img)
    draw.arc([x1, y1, x2, y2], start, end, fill=PALETTE[color_key], width=width)

def main():
    print("=" * 60)
    print("生成16只怪物图像 - 详细设计版")
    print("=" * 60)
    
    print("\n[草系进化链]")
    create_sprouty()
    create_bloomster()
    create_titanbloom()
    
    print("\n[火系进化链]")
    create_embercub()
    create_inferbear()
    create_volcanic_bear()
    
    print("\n[水系进化链]")
    create_aqualing()
    create_aquador()
    create_hydrotitan()
    
    print("\n[虫系进化链]")
    create_bugnome()
    create_cocoon()
    create_butterfly()
    
    print("\n[一般系进化链]")
    create_furball()
    create_furbeast()
    
    print("\n[岩石系进化链]")
    create_rockling()
    create_rockgolem()
    
    print("\n" + "=" * 60)
    print("全部16只怪物生成完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()
