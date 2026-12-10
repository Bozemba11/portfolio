from PIL import Image

img = Image.open(r'C:\Pris-Portfolio\prisca-portrait.png')
w, h = img.size
print(f"Original: {w}x{h}")

# Passport ratio 3:4 = width:height = 3:4
# So new_w / new_h = 3/4, meaning new_h = new_w * 4/3

# For center crop to 3:4:
# If w/h > 3/4 (too wide), crop width
# If w/h < 3/4 (too tall), crop height

ratio = w / h
target = 3/4  # 0.75

if ratio > target:
    # Too wide - crop width
    new_w = int(h * target)  # h * 3/4
    new_h = h
    left = (w - new_w) // 2
    right = left + new_w
    top = 0
    bottom = h
else:
    # Too tall - crop height  
    new_h = int(w / target)  # w * 4/3, but capped
    if new_h > h:
        new_h = h
        new_w = int(h * target)
        left = (w - new_w) // 2
        right = left + new_w
        top = 0
        bottom = h
    else:
        new_w = w
        left = 0
        right = w
        top = (h - new_h) // 2
        bottom = top + new_h

print(f"Cropped to: {new_w}x{new_h} (ratio: {new_w/new_h:.3f})")
print(f"Crop box: ({left}, {top}) -> ({right}, {bottom})")

# Crop and save
img_cropped = img.crop((left, top, right, bottom))
img_cropped.save(r'C:\Pris-Portfolio\prisca-portrait-passport.png')
img_cropped.save(r'C:\Pris-Portfolio\prisca-portrait.png')  # overwrite original

print("Saved: C:\Pris-Portfolio\prisca-portrait-passport.png")
print("Also overwrote: C:\Pris-Portfolio\prisca-portrait.png")