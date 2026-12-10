from PIL import Image
img = Image.open(r'C:\Pris-Portfolio\prisca-portrait.png')
print(f"Original size: {img.size}")
print(f"Original mode: {img.mode}")

# Calculate new size for 16:9 aspect ratio (common for hero portraits)
# The hero section has min-height:60vh and the grid uses 5fr:7fr ratio
# Let's crop to a suitable aspect ratio

width, height = img.size
print(f"\nCurrent dimensions: {width} x {height}")

# Common aspect ratios for hero images:
# 16:9 = 1.778
# 4:3 = 1.333
# 3:2 = 1.5

# Calculate ratios
ratio_16x9 = width / height
ratio_4x3 = (width * 3) / (height * 4)
ratio_3x2 = (width * 2) / (height * 3)

print(f"Current aspect ratio: {ratio_16x9:.3f}")
print(f"16:9 ratio: 1.778")
print(f"4:3 ratio: 1.333")
print(f"3:2 ratio: 1.5")

# For the portrait area, let's crop to 16:9 which is common for hero sections
# If current ratio is taller than 16:9, we need to crop width
# If current ratio is shorter than 16:9, we need to crop height

target_ratio = 1.778  # 16:9

if ratio_16x9 > target_ratio:
    # Image is too wide, crop width
    new_width = int(height * target_ratio)
    left = (width - new_width) // 2
    right = left + new_width
    top = 0
    bottom = height
    print(f"Cropping to 16:9: width={new_width}, height={height}")
    print(f"  Crop box: ({left}, {top}) to ({right}, {bottom})")
elif ratio_16x9 < target_ratio:
    # Image is too tall, crop height
    new_height = int(width / target_ratio)
    left = 0
    right = width
    top = (height - new_height) // 2
    bottom = top + new_height
    print(f"Cropping to 16:9: width={width}, height={new_height}")
    print(f"  Crop box: ({left}, {top}) to ({right}, {bottom})")
else:
    print("Image already has 16:9 aspect ratio")

# Perform the crop
img_cropped = img.crop((left, top, right, bottom))
print(f"\nCropped size: {img_cropped.size}")

# Save the cropped image
img_cropped.save(r'C:\Pris-Portfolio\prisca-portrait-cropped.png')
print(f"Saved: C:\Pris-Portfolio\prisca-portrait-cropped.png")