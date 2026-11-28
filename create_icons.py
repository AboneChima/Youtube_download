#!/usr/bin/env python3
"""Create simple icons for the PWA"""

from pathlib import Path

def create_svg_icon(size, output_path):
    """Create a simple SVG icon"""
    svg = f'''<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{size}" height="{size}" rx="{size//8}" fill="#007AFF"/>
  <g transform="translate({size//2}, {size//2})">
    <path d="M 0 -{size//4} L 0 {size//4} M -{size//4} 0 L {size//4} 0" 
          stroke="white" 
          stroke-width="{size//16}" 
          stroke-linecap="round"/>
  </g>
</svg>'''
    
    with open(output_path, 'w') as f:
        f.write(svg)

# Create icons directory
icons_dir = Path('static/icons')
icons_dir.mkdir(exist_ok=True)

# Create icon files
create_svg_icon(192, icons_dir / 'icon-192.svg')
create_svg_icon(512, icons_dir / 'icon-512.svg')

print("Icons created successfully!")
