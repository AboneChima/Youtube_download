#!/usr/bin/env python3
"""Generate PWA icons from SVG"""

try:
    from PIL import Image, ImageDraw
    
    def create_icon(size):
        # Create a white background
        img = Image.new('RGB', (size, size), 'white')
        draw = ImageDraw.Draw(img)
        
        # Draw black rounded square
        margin = size // 10
        rect = [margin, margin, size - margin, size - margin]
        draw.rounded_rectangle(rect, radius=size//8, fill='black')
        
        # Draw white cross in center
        center = size // 2
        line_width = size // 16
        line_length = size // 3
        
        # Horizontal line
        draw.rectangle([
            center - line_length,
            center - line_width,
            center + line_length,
            center + line_width
        ], fill='white')
        
        # Vertical line
        draw.rectangle([
            center - line_width,
            center - line_length,
            center + line_width,
            center + line_length
        ], fill='white')
        
        return img
    
    # Generate icons
    icon_192 = create_icon(192)
    icon_512 = create_icon(512)
    
    icon_192.save('icon-192.png', 'PNG')
    icon_512.save('icon-512.png', 'PNG')
    
    print("✓ Icons generated successfully!")
    print("  - icon-192.png")
    print("  - icon-512.png")
    
except ImportError:
    print("⚠ PIL/Pillow not installed")
    print("Run: pip install Pillow")
    print("Or use the SVG icons instead")
