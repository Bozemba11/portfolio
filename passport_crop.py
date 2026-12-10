#!/usr/bin/env python3
from PIL import Image
import sys

try:
    # Open the original image
    img = Image.open(r'C:\Pris-Portfolio\prisca-portrait.png')
    width, height = img.size
    print(f"Original size: {width}x{height}")
    
    # Passport photo aspect ratio: 3:4 (portrait orientation)
    # Standard passport: 35mm x 45mm = 3:4 ratio
    # In pixels, common sizes: 600x800, 800x1067, etc.
    
    target_ratio = 3/4  # 0.75
    current_ratio = width / height
    
    print(f"Target 3:4 ratio: {target_ratio:.3f}")
    print(f"Current aspect ratio: {current_ratio:.3f}")
    
    # Calculate crop box for 3:4 ratio
    # We want to center-crop to 3:4
    
    if current_ratio > target_ratio:
        # Image is too wide, need to crop width
        # New width = height * 3/4
        new_width = int(height * target_ratio)
        left = (width - new_width) // 2
        right = left + new_width
        top = 0
        bottom = height
        print(f"Cropping: too wide, new width={new_width}")
    else:
        # Image is too tall, need to crop height
        # New height = width * 4/3
        new_height = int(width * 4/3)
        # But we need to fit within original height, so let's recalculate
        # Actually for passport, we want 3:4 ratio where width:height = 3:4
        # So if current is taller than 3:4 (i.e., current_ratio < 3/4 means taller)
        # Wait, let me reconsider:
        # current_ratio = width/height
        # If current_ratio > 3/4, image is wider than 3:4
        # If current_ratio < 3/4, image is taller than 3:4
        
        # For passport 3:4, we want width/height = 3/4
        # So height should be width * 4/3
        
        # Let's just compute the crop directly for 3:4
        # Target: new_width / new_height = 3/4
        # new_height = new_width * 4/3
        
        # If image is too wide (current_ratio > 3/4):
        #   new_width = height * 3/4 (but this might not be integer friendly)
        #   Actually better: new_width = int(width * 3/4 / (3/4)) hmm let me think differently
        
        # Simplest approach: compute crop box for 3:4 centered crop
        # Crop box: (left, top, right, bottom) where right-left : bottom-top = 3:4
        
        # Let's use the standard approach:
        # If width/height > 3/4, crop width
        # If width/height <= 3/4, crop height
        
        if current_ratio > target_ratio:
            # Too wide - crop width to match 3:4
            new_width = int(height * target_ratio)
            # But actually we want width:height = 3:4, so if height stays same:
            # new_width / height = 3/4, so new_width = height * 3/4
            # But that gives us width:height = 3:4, yes
            left = (width - new_width) // 2
            right = left + new_width
            top = 0
            bottom = height
        else:
            # Too tall - crop height to match 3:4
            # width / new_height = 3/4, so new_height = width * 4/3
            new_height = int(width * 4/3)
            # But new_height can't exceed original height, so if it does, we need to cap it
            if new_height > height:
                new_height = height
                new_width = int(height * target_ratio)
                left = (width - new_width) // 2
                right = left + new_width
                top = 0
                bottom = height
            else:
                left = 0
                right = width
                top = (height - new_height) // 2
                bottom = top + new_height
    
    print(f"Crop box: ({left}, {top}) to ({right}, {bottom})")
    
    # Perform the crop
    img_cropped = img.crop((left, top, right, bottom))
    new_width, new_height = img_cropped.size
    print(f"Cropped size: {new_width}x{new_height}")
    print(f"New aspect ratio: {new_width/new_height:.3f} (should be ~0.75)")
    
    # Save the cropped image with high quality
    img_cropped.save(r'C:\Pris-Portfolio\prisca-portrait-passport.png', quality=95)
    print(f"\nSaved passport photo: C:\\Pris-Portfolio\\prisca-portrait-passport.png")
    
    # Also save a smaller version for the web if needed
    # Resize maintaining aspect ratio to typical passport photo dimensions
    # Typical: 600x800 pixels for passport
    if new_width != 600 or new_height != 800:
        # Calculate resize maintaining aspect ratio
        target_w, target_h = 600, 800
        ratio = min(target_w/new_width, target_h/new_height)
        new_size = (int(new_width * ratio), int(new_height * ratio))
        img_resized = img_cropped.resize(new_size, Image.LANCZOS)
        img_resized.save(r'C:\Pris-Portfolio\prisca-portrait-passport-small.png', quality=95)
        print(f"Also saved small version: {new_size}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)