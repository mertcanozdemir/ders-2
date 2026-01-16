"""
BMM 411 - Biomedical Image Processing
Week 2: Python for Image Processing
Bolum 2: NumPy Temelleri

ONEMLI KAVRAM: Digital Image = NumPy Array
"""

import numpy as np

# =============================================================================
# ILK NUMPY ARRAY
# =============================================================================

# List'ten array
arr1 = np.array([1, 2, 3, 4, 5])
print(f"1D array: {arr1}")

# 2D array (goruntu gibi)
arr2 = np.array([[0, 128, 255],
                 [64, 192, 32],
                 [255, 0, 128]])
print(f"\n2D array:\n{arr2}")

# Ozellikleri kontrol et
print(f"\nShape (boyut): {arr2.shape}")      # (3, 3)
print(f"Size (eleman sayisi): {arr2.size}")  # 9
print(f"Ndim (kac boyutlu): {arr2.ndim}")    # 2
print(f"Dtype (veri tipi): {arr2.dtype}")    # int64

# =============================================================================
# ARRAY OLUSTURMA FONKSIYONLARI
# =============================================================================

print("\n" + "="*50)
print("ARRAY OLUSTURMA")
print("="*50)

# Siyah goruntu (tum degerler 0)
black = np.zeros((5, 5), dtype=np.uint8)
print("\nSiyah goruntu:")
print(black)

# Beyaz goruntu (tum degerler 255)
white = np.ones((5, 5), dtype=np.uint8) * 255
print("\nBeyaz goruntu:")
print(white)

# Gri goruntu (sabit deger)
gray = np.full((5, 5), 128, dtype=np.uint8)
print("\nGri goruntu:")
print(gray)

# Random goruntu
random_img = np.random.randint(0, 256, (5, 5), dtype=np.uint8)
print("\nRandom goruntu:")
print(random_img)

# Gercek boyutta (512x512)
large_black = np.zeros((512, 512), dtype=np.uint8)
print(f"\nBuyuk goruntu shape: {large_black.shape}")

# =============================================================================
# DATA TYPES (COK ONEMLI!)
# =============================================================================

print("\n" + "="*50)
print("DATA TYPES")
print("="*50)

# uint8 - en yaygin (0-255)
img_uint8 = np.array([0, 128, 255], dtype=np.uint8)
print(f"uint8: {img_uint8}")

# float - isleme icin (0.0-1.0 veya herhangi)
img_float = np.array([0.0, 0.5, 1.0], dtype=np.float32)
print(f"float32: {img_float}")

# Tip donusumu - normalizasyon
img_normalized = img_uint8.astype(np.float32) / 255.0
print(f"Normalized: {img_normalized}")

# Geri donusum
img_back = (img_normalized * 255).astype(np.uint8)
print(f"Geri uint8: {img_back}")

"""
Data Type Rehberi:
- uint8: 0-255, standart goruntuler icin
- uint16: 0-65535, medikal goruntuler (CT, MRI)
- float32/float64: normalize edilmis degerler, isleme icin
"""

# =============================================================================
# ARRAY INDEXING
# =============================================================================

print("\n" + "="*50)
print("ARRAY INDEXING")
print("="*50)

# Ornek goruntu
img = np.array([[10, 20, 30, 40],
                [50, 60, 70, 80],
                [90, 100, 110, 120],
                [130, 140, 150, 160]], dtype=np.uint8)

print("Tam goruntu:")
print(img)

# Tek eleman (satir, sutun) - 0'dan baslar!
pixel = img[0, 0]  # Sol ust: 10
print(f"\nSol ust pixel: {pixel}")

pixel = img[1, 2]  # 2. satir, 3. sutun: 70
print(f"img[1,2]: {pixel}")

# Bir satir
first_row = img[0, :]
print(f"\nIlk satir: {first_row}")

# Bir sutun
first_col = img[:, 0]
print(f"Ilk sutun: {first_col}")

# Region of Interest (ROI)
roi = img[1:3, 1:3]
print(f"\nROI (img[1:3, 1:3]):")
print(roi)

# ONEMLI: img[satir, sutun] veya img[y, x]

# =============================================================================
# ARRAY SLICING
# =============================================================================

print("\n" + "="*50)
print("ARRAY SLICING")
print("="*50)

# 6x6 goruntu
img = np.arange(36).reshape(6, 6)
print("Tam goruntu:")
print(img)

# Sol ust ceyrek
top_left = img[0:3, 0:3]
print("\nSol ust ceyrek:")
print(top_left)

# Sag alt ceyrek
bottom_right = img[3:6, 3:6]
print("\nSag alt ceyrek:")
print(bottom_right)

# Her 2 satirda bir
even_rows = img[::2, :]
print("\nHer 2 satirda bir:")
print(even_rows)

# Ters cevir
flipped = img[::-1, ::-1]
print("\nTers cevrilmis:")
print(flipped)

# Merkez 2x2 bolge
center = img[2:4, 2:4]
print("\nMerkez:")
print(center)

# Syntax: array[start:stop:step]
# start: baslangic (dahil)
# stop: bitis (haric!)
# step: adim

# =============================================================================
# ARRAY ISLEMLERI - ASIL GUC!
# =============================================================================

print("\n" + "="*50)
print("ARRAY ISLEMLERI (Vectorized Operations)")
print("="*50)

# Ornek goruntu
img = np.array([[100, 150, 200],
                [50, 100, 150],
                [25, 75, 125]], dtype=np.uint8)

print("Orijinal:")
print(img)

# Aritmetik islemler - TUM ARRAY'E AYNI ANDA!
# Not: uint8 overflow'a dikkat!
brightened = np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)
print("\nParlaklasmis (+50):")
print(brightened)

darkened = np.clip(img.astype(np.int16) - 30, 0, 255).astype(np.uint8)
print("\nKarartilmis (-30):")
print(darkened)

scaled = np.clip(img.astype(np.float32) * 1.5, 0, 255).astype(np.uint8)
print("\nOlceklenmis (x1.5):")
print(scaled)

# Negatif (inverse)
inverted = 255 - img
print("\nNegatif:")
print(inverted)

# =============================================================================
# OVERFLOW UYARISI!
# =============================================================================

print("\n" + "="*50)
print("OVERFLOW UYARISI!")
print("="*50)

# YANLIS - overflow!
img_uint8 = np.array([200, 250], dtype=np.uint8)
wrong = img_uint8 + 100  # Tasar! [44, 94]
print(f"Yanlis (tasma): {wrong}")

# DOGRU - clipping kullan
correct = np.clip(img_uint8.astype(np.int16) + 100, 0, 255).astype(np.uint8)
print(f"Dogru (clip): {correct}")  # [255, 255]

print("\nONEMLI: np.clip() cok onemli! 0-255 araliginda tutar")

# =============================================================================
# GRAYSCALE VS COLOR GORUNTULER
# =============================================================================

print("\n" + "="*50)
print("GRAYSCALE VS COLOR")
print("="*50)

# Grayscale: 2D array (yukseklik, genislik)
gray_img = np.array([[0, 128, 255],
                     [64, 192, 32],
                     [255, 0, 128]], dtype=np.uint8)

print(f"Grayscale Shape: {gray_img.shape}")  # (3, 3)
print("Grayscale goruntu:")
print(gray_img)

# Color: 3D array (yukseklik, genislik, 3)
# 3 kanal: Red, Green, Blue

# 2x2 renkli goruntu
color_img = np.array([
    [[255, 0, 0], [0, 255, 0]],    # Kirmizi, Yesil
    [[0, 0, 255], [255, 255, 0]]   # Mavi, Sari
], dtype=np.uint8)

print(f"\nColor Shape: {color_img.shape}")  # (2, 2, 3)

# Bir pixel'in degeri
red_pixel = color_img[0, 0]
print(f"Kirmizi pixel RGB: {red_pixel}")  # [255, 0, 0]

"""
OZET:
- Grayscale: (H, W)
- Color: (H, W, 3)
"""

# =============================================================================
# KOORDINAT SISTEMI (ONEMLI!)
# =============================================================================

print("\n" + "="*50)
print("KOORDINAT SISTEMI")
print("="*50)

"""
Dikkat! Goruntu koordinatlari matematik gibi degil:

(0,0) -----> x (sutun)
  |
  |
  v
  y (satir)
"""

img = np.zeros((480, 640), dtype=np.uint8)  # Height=480, Width=640

# Koseler
print(f"Goruntu boyutu: {img.shape}")  # (480, 640)
print(f"Yukseklik (satir sayisi): {img.shape[0]}")
print(f"Genislik (sutun sayisi): {img.shape[1]}")

# Erisim ornekleri
# top_left = img[0, 0]        # (0, 0)
# top_right = img[0, 639]     # (0, 639)
# bottom_left = img[479, 0]   # (479, 0)
# bottom_right = img[479, 639]  # (479, 639)

print("\nONEMLI!")
print("img[x, y]  # YANLIS!")
print("img[y, x]  # DOGRU!")
print("img[satir, sutun] = img[y, x] - Unutmayin!")
