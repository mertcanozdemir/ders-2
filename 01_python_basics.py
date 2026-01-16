"""
BMM 411 - Biomedical Image Processing
Week 2: Python for Image Processing
Bolum 1: Python Temelleri
"""

# =============================================================================
# VARIABLES VE DATA TYPES
# =============================================================================

# Sayilar - goruntu boyutlari, pixel degerleri icin
width = 512
height = 512
intensity = 127.5

# String - dosya adlari icin
filename = "chest_xray.jpg"
patient_id = "PAT001"

# Boolean - kosullar icin
is_grayscale = True
is_normalized = False

# Tipleri kontrol edelim
print(f"Width: {width}, Type: {type(width)}")
print(f"Intensity: {intensity}, Type: {type(intensity)}")
print(f"Filename: {filename}, Type: {type(filename)}")
print(f"Is grayscale: {is_grayscale}, Type: {type(is_grayscale)}")

# =============================================================================
# LISTS
# =============================================================================

# Tek pixel (RGB)
pixel = [255, 128, 0]  # Turuncu

# Bir sira pixel
row = [0, 64, 128, 192, 255]

# 2D yapi (kucuk bir goruntu gibi)
tiny_image = [
    [0, 128, 255],
    [64, 192, 32],
    [255, 0, 128]
]

# Erisim
print(f"\nIlk deger: {row[0]}")
print(f"Son deger: {row[-1]}")
print(f"Ortadaki pixel: {tiny_image[1][1]}")

# =============================================================================
# LOOPS VE CONDITIONALS
# =============================================================================

print("\n--- For Loop ---")
for i in range(5):
    print(f"Pixel {i}: {row[i]}")

print("\n--- Conditional ---")
threshold = 128
for value in row:
    if value > threshold:
        print(f"{value} parlak")
    else:
        print(f"{value} koyu")

# NOT: Buyuk goruntulerde loop yazmayacagiz, NumPy kullanacagiz!
