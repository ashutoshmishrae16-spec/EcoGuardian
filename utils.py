# utils.py
from PIL import Image, ImageDraw, ImageFont
import os

def create_thumbnail():
    img = Image.new('RGB', (1200, 630), color=(34, 139, 34))  # Forest green
    draw = ImageDraw.Draw(img)
    
    # Earth + AI circuit
    draw.ellipse([400, 100, 800, 500], fill=(30, 100, 30), outline=(255,255,255), width=8)
    draw.arc([450, 150, 750, 450], 0, 360, fill=None, width=6)
    draw.arc([480, 180, 720, 420], 0, 360, fill=None, width=4)
    
    # Shield
    shield = [(550, 200), (650, 200), (700, 300), (600, 450), (500, 300)]
    draw.polygon(shield, fill=(0, 100, 0), outline=(255,255,255), width=6)
    
    # Trash & smoke
    draw.rectangle([900, 400, 950, 450], fill=(100,100,100))
    draw.ellipse([910, 370, 940, 400], fill=(150,150,150))
    
    # Text
    try:
        font = ImageFont.truetype("arial.ttf", 90)
        font_small = ImageFont.truetype("arial.ttf", 50)
    except:
        font = ImageFont.load_default()
        font_small = font
    
    draw.text((100, 450), "EcoGuardian", fill=(255,255,255), font=font)
    draw.text((100, 530), "AI Agent for Good", fill=(200,255,200), font=font_small)
    
    os.makedirs("static", exist_ok=True)
    img.save("static/thumbnail.png")
    print("Thumbnail generated: static/thumbnail.png")

def create_card():
    img = Image.new('RGB', (800, 400), color=(240, 248, 255))
    draw = ImageDraw.Draw(img)
    draw.rectangle([20, 20, 780, 380], outline=(0,100,0), width=5)
    
    try:
        font_title = ImageFont.truetype("arial.ttf", 50)
        font_body = ImageFont.truetype("arial.ttf", 28)
    except:
        font_title = ImageFont.load_default()
        font_body = font_title
    
    draw.text((50, 40), "EcoGuardian", fill=(0,100,0), font=font_title)
    draw.text((50, 110), "Category: Agent for Good", fill=(0,0,0), font=font_body)
    draw.text((50, 160), "• Real-time pollution detection", fill=(0,0,0), font=font_body)
    draw.text((50, 200), "• Community reporting via SMS", fill=(0,0,0), font=font_body)
    draw.text((50, 240), "• Auto-alerts to NGOs", fill=(0,0,0), font=font_body)
    draw.text((50, 300), "Tech: Python • Simulated AI • Streamlit", fill=(100,100,100), font=font_body)
    
    img.save("static/card.png")
    print("Card generated: static/card.png")