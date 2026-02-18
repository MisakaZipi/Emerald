#!/usr/bin/env python3
"""
生成缺失的战斗背景图 V2
- bg_forest.png (森林)
- bg_cave.png (洞穴)
- bg_water.png (水面)
"""

from PIL import Image, ImageDraw
import os
import math

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "battle")

os.makedirs(ASSETS_DIR, exist_ok=True)

def create_forest_bg():
    """森林战斗背景 - 茂密的树林深处"""
    img = Image.new("RGBA", (480, 320), (34, 85, 51, 255))  # 深绿底色
    draw = ImageDraw.Draw(img)
    
    # 远景 - 模糊的树木轮廓 (浅绿雾气)
    for i in range(8):
        x = i * 60 + 20
        # 树冠
        draw.ellipse([x-30, 80, x+30, 140], fill=(60, 120, 80, 200))
        draw.ellipse([x-20, 60, x+20, 120], fill=(80, 140, 100, 180))
        # 树干
        draw.rectangle([x-5, 140, x+5, 200], fill=(101, 67, 33, 200))
    
    # 中景 - 几棵大树的树干
    for i in range(4):
        x = i * 120 + 40
        # 粗树干
        draw.rectangle([x-15, 100, x+15, 240], fill=(101, 67, 33, 255))
        # 树皮纹理
        for y in range(110, 230, 15):
            draw.line([(x-12, y), (x-8, y)], fill=(80, 50, 25), width=2)
        # 树冠部分
        draw.ellipse([x-50, 40, x+50, 120], fill=(34, 100, 34, 230))
        draw.ellipse([x-35, 20, x+35, 100], fill=(50, 130, 50, 200))
    
    # 斑驳的阳光 (光斑)
    for i in range(10):
        x = i * 50 + 25
        y = 60 + (i % 3) * 30
        draw.ellipse([x-15, y-10, x+15, y+10], fill=(144, 238, 144, 100))
    
    # 近景 - 灌木丛
    for i in range(6):
        x = i * 80 + 20
        # 灌木
        draw.ellipse([x-25, 220, x+25, 270], fill=(0, 100, 0, 255))
        draw.ellipse([x-15, 210, x+15, 250], fill=(34, 139, 34, 255))
    
    # 蕨类植物
    for i in range(8):
        x = i * 60 + 15
        draw.polygon([(x, 270), (x-10, 310), (x+10, 310)], fill=(85, 107, 47, 255))
        draw.polygon([(x+5, 275), (x-5, 315), (x+15, 315)], fill=(107, 142, 35, 230))
    
    # 落叶地面
    for i in range(20):
        x = i * 25 + 10
        y = 290 + (i % 4) * 8
        draw.ellipse([x-3, y-2, x+3, y+2], fill=(139, 90, 43, 255))
    
    img.save(os.path.join(ASSETS_DIR, "bg_forest.png"))
    print("Created: bg_forest.png")

def create_cave_bg():
    """洞穴战斗背景 - 幽深的地下洞穴"""
    img = Image.new("RGBA", (480, 320), (47, 47, 47, 255))  # 深灰底色
    draw = ImageDraw.Draw(img)
    
    # 远景 - 黑暗深处，岩石轮廓
    for i in range(5):
        x = i * 100 + 20
        # 模糊的岩石
        points = [
            (x-40, 150), (x-20, 100), (x, 80),
            (x+20, 100), (x+40, 150)
        ]
        draw.polygon(points, fill=(60, 60, 60, 200))
    
    # 中景 - 钟乳石/石笋
    # 顶部钟乳石
    for i in range(6):
        x = i * 80 + 40
        # 钟乳石
        points = [
            (x-15, 0), (x-5, 60), (x, 80), (x+5, 60), (x+15, 0)
        ]
        draw.polygon(points, fill=(105, 105, 105, 255))
        # 纹理
        draw.line([(x, 0), (x, 70)], fill=(80, 80, 80), width=2)
    
    # 地面石笋
    for i in range(5):
        x = i * 90 + 45
        # 石笋
        points = [
            (x-12, 320), (x-4, 260), (x, 240), (x+4, 260), (x+12, 320)
        ]
        draw.polygon(points, fill=(112, 128, 144, 255))
        draw.line([(x, 320), (x, 250)], fill=(90, 105, 120), width=2)
    
    # 岩壁纹理
    for i in range(10):
        x = i * 50 + 10
        y = 100 + (i % 3) * 40
        draw.polygon([(x, y), (x+20, y-10), (x+25, y+15), (x+5, y+20)], 
                    fill=(80, 80, 80, 200))
    
    # 发光晶体/蘑菇提供微弱光源
    # 蓝色晶体
    crystals = [(100, 200), (250, 180), (380, 220), (150, 280), (350, 260)]
    for x, y in crystals:
        # 晶体光晕
        draw.ellipse([x-20, y-15, x+20, y+15], fill=(65, 105, 225, 100))
        # 晶体主体
        draw.polygon([(x, y-10), (x-8, y), (x, y+15), (x+8, y)], 
                    fill=(100, 149, 237, 230))
        draw.polygon([(x, y-10), (x, y+15), (x+5, y+5)], 
                    fill=(150, 180, 255, 200))
    
    # 紫色蘑菇
    mushrooms = [(60, 280), (180, 290), (420, 275)]
    for x, y in mushrooms:
        # 蘑菇柄
        draw.rectangle([x-3, y, x+3, y+15], fill=(200, 200, 200))
        # 蘑菇帽
        draw.ellipse([x-12, y-10, x+12, y+5], fill=(147, 112, 219, 255))
        # 发光点
        draw.ellipse([x-8, y-5, x-4, y-1], fill=(200, 180, 255, 200))
    
    # 碎石地面
    for i in range(30):
        x = i * 16 + 8
        y = 300 + (i % 3) * 7
        size = 3 + (i % 4)
        draw.polygon([
            (x, y), (x+size, y-2), (x+size+2, y+3), (x+1, y+4)
        ], fill=(100, 100, 100, 255))
    
    img.save(os.path.join(ASSETS_DIR, "bg_cave.png"))
    print("Created: bg_cave.png")

def create_water_bg():
    """水面战斗背景 - 海边或湖边"""
    img = Image.new("RGBA", (480, 320), (135, 206, 235, 255))  # 天蓝底色
    draw = ImageDraw.Draw(img)
    
    # 天空渐变
    for y in range(120):
        ratio = y / 120
        r = int(135 + (255 - 135) * ratio)
        g = int(206 + (255 - 206) * ratio)
        b = int(235 + (255 - 235) * ratio)
        draw.line([(0, y), (480, y)], fill=(r, g, b, 255))
    
    # 云朵
    clouds = [(80, 40), (200, 60), (350, 35), (450, 50)]
    for x, y in clouds:
        draw.ellipse([x-30, y-15, x+30, y+15], fill=(255, 255, 255, 200))
        draw.ellipse([x-20, y-20, x+20, y+10], fill=(255, 255, 255, 220))
        draw.ellipse([x-10, y-10, x+40, y+10], fill=(255, 255, 255, 200))
    
    # 水平线
    draw.line([(0, 120), (480, 120)], fill=(100, 180, 220), width=2)
    
    # 中景 - 波浪
    for wave_row in range(3):
        y_base = 130 + wave_row * 40
        for i in range(12):
            x = i * 40 + 20
            # 波浪
            draw.arc([x-20, y_base-10, x+20, y_base+10], 0, 180, 
                    (30 + wave_row * 20, 144 - wave_row * 10, 255, 255), 3)
            # 水面反光
            draw.ellipse([x-15, y_base+5, x+15, y_base+15], 
                        fill=(200, 230, 255, 150 - wave_row * 30))
    
    # 海浪波纹
    for i in range(20):
        x = i * 25 + 10
        y = 150 + (i % 4) * 30
        draw.line([(x, y), (x+15, y)], fill=(255, 255, 255, 100), width=1)
    
    # 近景 - 沙滩或岩石岸边
    # 沙滩
    for i in range(480):
        y_offset = math.sin(i * 0.02) * 10
        draw.line([(i, 260 + y_offset), (i, 320)], 
                 fill=(245, 222, 179, 255))
    
    # 沙滩纹理
    for i in range(50):
        x = i * 10 + 5
        y = 270 + (i % 8) * 6
        draw.ellipse([x-1, y-1, x+1, y+1], fill=(222, 184, 135, 255))
    
    # 岩石
    rocks = [(30, 270), (100, 280), (400, 265), (450, 275)]
    for x, y in rocks:
        draw.polygon([
            (x, y), (x+15, y-10), (x+30, y), (x+25, y+15), (x+5, y+15)
        ], fill=(128, 128, 128, 255))
        draw.polygon([
            (x+5, y+2), (x+15, y-5), (x+25, y+2)
        ], fill=(169, 169, 169, 255))
    
    # 贝壳
    shells = [(80, 290), (200, 300), (350, 295)]
    for x, y in shells:
        draw.arc([x-8, y-5, x+8, y+5], 0, 180, (255, 228, 225, 255), 3)
        draw.line([(x, y), (x, y-3)], fill=(255, 192, 203, 255), width=1)
    
    img.save(os.path.join(ASSETS_DIR, "bg_water.png"))
    print("Created: bg_water.png")

def check_existing():
    """检查已有背景"""
    existing = []
    missing = []
    
    bgs = ["bg_grass.png", "bg_route.png", "bg_forest.png", "bg_cave.png", "bg_water.png"]
    
    for bg in bgs:
        path = os.path.join(ASSETS_DIR, bg)
        if os.path.exists(path):
            existing.append(bg)
        else:
            missing.append(bg)
    
    print("\n已有背景:")
    for bg in existing:
        print(f"  ✅ {bg}")
    
    print("\n缺失背景:")
    for bg in missing:
        print(f"  🆕 {bg}")
    
    return missing

def main():
    print("=" * 60)
    print("生成战斗背景图 V2")
    print("=" * 60)
    
    missing = check_existing()
    
    print("\n开始生成缺失背景...")
    
    if "bg_forest.png" in missing:
        create_forest_bg()
    
    if "bg_cave.png" in missing:
        create_cave_bg()
    
    if "bg_water.png" in missing:
        create_water_bg()
    
    print("\n" + "=" * 60)
    print("背景图生成完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()
