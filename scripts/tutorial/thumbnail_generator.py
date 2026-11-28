"""
thumbnail_generator.py — Reusable Technical Thumbnail Generator
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio

Generates professional, high-contrast YouTube (16:9, 1920x1080) and
Vertical (9:16, 1080x1920) thumbnails with technical illustrations,
series badges, and studio branding.
"""

import os
import sys
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TUTORIAL_PROJECT_ROOT = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio")


def draw_rounded_card(draw: ImageDraw.Draw, box, fill, outline=None, width=1, radius=16):
    """Draws a rounded rectangle card with optional border."""
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def generate_thumbnail(
    title: str,
    subtitle: str,
    series_tag: str,
    output_path: str,
    aspect_ratio: str = "16:9",
    hero_frame_path: str = None,
    badge_text: str = "SYSTEM DESIGN"
) -> str:
    """Generates an eye-catching technical thumbnail in 16:9 or 9:16."""
    is_landscape = (aspect_ratio == "16:9")
    width, height = (1920, 1080) if is_landscape else (1080, 1920)

    # Base background: Deep technical navy with radial gradient effect
    img = Image.new("RGB", (width, height), color=(8, 13, 26))
    draw = ImageDraw.Draw(img)

    # Gradient glow background
    glow = Image.new("RGBA", (width, height), color=(0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    if is_landscape:
        glow_draw.ellipse([width * 0.5, -200, width * 1.1, height * 0.8], fill=(0, 242, 254, 45))
        glow_draw.ellipse([width * 0.7, height * 0.4, width * 1.2, height * 1.1], fill=(255, 107, 53, 35))
    else:
        glow_draw.ellipse([width * 0.2, height * 0.2, width * 0.9, height * 0.6], fill=(0, 242, 254, 45))
        glow_draw.ellipse([width * 0.1, height * 0.5, width * 0.8, height * 0.9], fill=(255, 107, 53, 35))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    img.paste(glow, (0, 0), glow)

    # If hero frame provided, paste with smooth vignette/blend
    if hero_frame_path and os.path.exists(hero_frame_path):
        try:
            hero = Image.open(hero_frame_path).convert("RGBA")
            if is_landscape:
                # Place hero illustration on right half
                hero_w = int(width * 0.52)
                hero_h = int(height * 0.82)
                hero_resized = hero.resize((hero_w, hero_h), Image.Resampling.LANCZOS)
                
                # Create subtle card container for hero
                card_x1 = int(width * 0.45)
                card_y1 = int(height * 0.10)
                card_x2 = card_x1 + hero_w
                card_y2 = card_y1 + hero_h
                
                draw_rounded_card(draw, [card_x1 - 4, card_y1 - 4, card_x2 + 4, card_y2 + 4], fill=(14, 23, 38), outline=(0, 242, 254), width=3, radius=24)
                img.paste(hero_resized, (card_x1, card_y1))
            else:
                # Place hero illustration in center of 9:16 canvas
                hero_w = int(width * 0.88)
                hero_h = int(height * 0.44)
                hero_resized = hero.resize((hero_w, hero_h), Image.Resampling.LANCZOS)
                
                card_x1 = int(width * 0.06)
                card_y1 = int(height * 0.28)
                card_x2 = card_x1 + hero_w
                card_y2 = card_y1 + hero_h
                
                draw_rounded_card(draw, [card_x1 - 4, card_y1 - 4, card_x2 + 4, card_y2 + 4], fill=(14, 23, 38), outline=(0, 242, 254), width=3, radius=24)
                img.paste(hero_resized, (card_x1, card_y1))
            hero.close()
        except Exception as e:
            print(f"[WARN] Failed to composite hero frame: {e}")

    # Text Layout & Typography
    if is_landscape:
        # Left Side Content
        left_margin = 100
        
        # Series Tag Pill
        tag_w = len(series_tag) * 11 + 36
        draw_rounded_card(draw, [left_margin, 90, left_margin + tag_w, 140], fill=(14, 23, 38), outline=(0, 242, 254), width=2, radius=12)
        draw.text((left_margin + 18, 103), series_tag.upper(), fill=(0, 242, 254))

        # Main Title (Large, Bold, High Contrast)
        # Break title into 2-3 lines
        words = title.split()
        lines = []
        cur_line = []
        for w in words:
            if len(" ".join(cur_line + [w])) <= 20:
                cur_line.append(w)
            else:
                lines.append(" ".join(cur_line))
                cur_line = [w]
        if cur_line:
            lines.append(" ".join(cur_line))

        y_text = 180
        for i, line in enumerate(lines[:3]):
            # Shadow
            draw.text((left_margin + 3, y_text + 3), line, fill=(0, 0, 0))
            # Text fill (first line white, second line yellow/orange or cyan)
            col = (255, 255, 255) if i == 0 else (255, 107, 53) if i == 1 else (0, 242, 254)
            draw.text((left_margin, y_text), line, fill=col)
            y_text += 80

        # Subtitle / Key Benefit
        y_text += 20
        draw.text((left_margin + 2, y_text + 2), subtitle, fill=(0, 0, 0))
        draw.text((left_margin, y_text), subtitle, fill=(148, 163, 184))

        # Bottom Studio Branding Badge
        draw_rounded_card(draw, [left_margin, height - 130, left_margin + 280, height - 80], fill=(255, 107, 53), radius=10)
        draw.text((left_margin + 20, height - 114), "100% VISUAL GUIDE", fill=(255, 255, 255))
        
        draw.text((left_margin + 310, height - 114), "AI TUTORIAL STUDIO", fill=(100, 116, 139))

    else:
        # 9:16 Portrait Content Layout
        top_margin = 120
        
        # Series Tag Pill (Top Center)
        tag_w = len(series_tag) * 11 + 36
        center_x = width // 2
        draw_rounded_card(draw, [center_x - tag_w // 2, top_margin, center_x + tag_w // 2, top_margin + 50], fill=(14, 23, 38), outline=(0, 242, 254), width=2, radius=12)
        draw.text((center_x - tag_w // 2 + 18, top_margin + 15), series_tag.upper(), fill=(0, 242, 254))

        # Main Title (Upper Portion)
        words = title.split()
        lines = []
        cur_line = []
        for w in words:
            if len(" ".join(cur_line + [w])) <= 16:
                cur_line.append(w)
            else:
                lines.append(" ".join(cur_line))
                cur_line = [w]
        if cur_line:
            lines.append(" ".join(cur_line))

        y_text = top_margin + 80
        for i, line in enumerate(lines[:3]):
            col = (255, 255, 255) if i == 0 else (255, 107, 53) if i == 1 else (0, 242, 254)
            draw.text((80, y_text), line, fill=col)
            y_text += 65

        # Subtitle below hero card
        sub_y = int(height * 0.76)
        draw_rounded_card(draw, [60, sub_y, width - 60, sub_y + 110], fill=(14, 23, 38), outline=(255, 255, 255, 40), radius=16)
        draw.text((90, sub_y + 36), subtitle, fill=(248, 250, 252))

        # Bottom Badge
        bot_y = height - 180
        draw_rounded_card(draw, [center_x - 160, bot_y, center_x + 160, bot_y + 60], fill=(255, 107, 53), radius=30)
        draw.text((center_x - 110, bot_y + 18), "WATCH FULL TUTORIAL", fill=(255, 255, 255))

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img.save(output_path, quality=95)
    print(f"[OK] Generated {aspect_ratio} thumbnail: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Tutorial Studio Thumbnail Generator")
    parser.add_argument("--title", required=True, help="Tutorial main title")
    parser.add_argument("--subtitle", default="Architecture & Step-by-Step Breakdown", help="Subtitle")
    parser.add_argument("--series", default="System Design & Backend", help="Series tag")
    parser.add_argument("--hero", help="Path to hero keyframe image")
    parser.add_argument("--output", required=True, help="Output image file path")
    parser.add_argument("--ratio", default="16:9", choices=["16:9", "9:16"], help="Aspect ratio")

    args = parser.parse_args()
    generate_thumbnail(
        title=args.title,
        subtitle=args.subtitle,
        series_tag=args.series,
        output_path=args.output,
        aspect_ratio=args.ratio,
        hero_frame_path=args.hero
    )


if __name__ == "__main__":
    main()
