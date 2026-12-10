#!/usr/bin/env python3
from PIL import Image
import sys

try:
    # Open the original image
    img = Image.open(r'C:\Pris-Portfolio\prisca-portrait.png')
    width, height = img.size
    print(f"Original size: {width}x{height}")
    print(f"Current aspect ratio: {width/height:.3f}")
    
    # The portrait section uses object-fit:cover with min-height:60vh
    # The hero-left has min-height:88vh and the grid is 5:7 ratio
    # For a typical hero portrait, 16:9 or 4:3 aspect ratios work well
    
    # Let's crop to 16:9 (1.778 ratio) which is common for hero sections
    target_ratio = 16/9  # 1.778
    current_ratio = width / height
    
    print(f"Target 16:9 ratio: {target_ratio:.3f}")
    
    if abs(current_ratio - target_ratio) < 0.1:
        print("Aspect ratio is close to 16:9, no significant crop needed")
    elif current_ratio > target_ratio:
        # Image is too wide - crop width to match 16:9
        new_width = int(height * target_ratio)
        left = (width - new_width) // 2
        right = left + new_width
        top = 0
        bottom = height
        print(f"Cropping: too wide, new width={new_width}")
    else:
        # Image is too tall - crop height to match 16:9
        new_height = int(width / target_ratio)
        left = 0
        right = width
        top = (height - new_height) // 2
        bottom = top + new_height
        print(f"Cropping: too tall, new height={new_height}")
    
    # Perform the crop
    img_cropped = img.crop((left, top, right, bottom))
    new_width, new_height = img_cropped.size
    print(f"Cropped size: {new_width}x{new_height}")
    print(f"New aspect ratio: {new_width/new_height:.3f}")
    
    # Save the cropped image with high quality
    img_cropped.save(r'C:\Pris-Portfolio\prisca-portrait-cropped.png', quality=95)
    print(f"Saved cropped image: C:\\Pris-Portfolio\\prisca-portrait-cropped.png")
    
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)