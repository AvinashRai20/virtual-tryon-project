"""
Cloth Changer - Sample Image Generator
Generate Sample Images for Testing
"""

from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path

def create_sample_images():
    """Create sample cloth and model images for testing"""
    
    # Create directories if they don't exist
    clothes_dir = "images/clothes"
    models_dir = "images/models"
    
    os.makedirs(clothes_dir, exist_ok=True)
    os.makedirs(models_dir, exist_ok=True)
    
    print("🎨 Generating sample images...")
    print()
    
    # Create sample cloth images
    cloth_colors = [
        ("Red Shirt", (220, 20, 60), "#DC143C"),
        ("Blue Shirt", (30, 144, 255), "#1E90FF"),
        ("Green Shirt", (34, 139, 34), "#228B22"),
        ("Yellow Shirt", (255, 215, 0), "#FFD700"),
        ("Purple Shirt", (147, 51, 234), "#9333EA"),
        ("Pink Shirt", (255, 192, 203), "#FFC0CB"),
    ]
    
    for name, color, hex_code in cloth_colors:
        path = os.path.join(clothes_dir, f"{name.replace(' ', '_')}.jpg")
        
        # Create image with gradient and pattern
        img = Image.new('RGB', (500, 600), color)
        draw = ImageDraw.Draw(img)
        
        # Add some pattern
        for i in range(0, 600, 40):
            draw.line([(0, i), (500, i)], fill=(255, 255, 255), width=2)
        
        # Add text
        try:
            # Try to use default font, if it doesn't work, use default
            draw.text((250, 300), name, fill=(255, 255, 255), anchor="mm")
        except:
            draw.text((200, 300), name, fill=(255, 255, 255))
        
        img.save(path)
        print(f"✓ Created: {path}")
    
    print()
    
    # Create sample model images (simple silhouettes)
    model_names = ["Model_1", "Model_2", "Model_3"]
    model_colors = [(240, 230, 200), (210, 180, 140), (255, 224, 189)]  # Skin tones
    
    for name, skin_color in zip(model_names, model_colors):
        path = os.path.join(models_dir, f"{name}.jpg")
        
        # Create a simple human silhouette
        img = Image.new('RGB', (500, 600), (100, 100, 100))  # Gray background
        draw = ImageDraw.Draw(img)
        
        # Draw simple human silhouette
        # Head
        draw.ellipse([175, 50, 325, 150], fill=skin_color, outline=(200, 150, 100))
        
        # Body (will be covered by clothes)
        draw.rectangle([150, 160, 350, 350], fill=skin_color, outline=(200, 150, 100))
        
        # Arms
        draw.rectangle([80, 170, 150, 340], fill=skin_color, outline=(200, 150, 100))
        draw.rectangle([350, 170, 420, 340], fill=skin_color, outline=(200, 150, 100))
        
        # Legs
        draw.rectangle([180, 350, 240, 550], fill=skin_color, outline=(200, 150, 100))
        draw.rectangle([260, 350, 320, 550], fill=skin_color, outline=(200, 150, 100))
        
        # Add text
        try:
            draw.text((250, 580), name, fill=(255, 255, 255), anchor="mm")
        except:
            draw.text((200, 580), name, fill=(255, 255, 255))
        
        img.save(path)
        print(f"✓ Created: {path}")
    
    print()
    print("✅ Sample images created successfully!")
    print()
    print("📁 Images location:")
    print(f"   Clothes: {clothes_dir}/")
    print(f"   Models: {models_dir}/")
    print()
    print("🚀 You can now run: python app.py")
    print()

if __name__ == "__main__":
    try:
        create_sample_images()
    except Exception as e:
        print(f"❌ Error: {e}")
        print()
        print("Make sure Pillow is installed:")
        print("  pip install Pillow")
