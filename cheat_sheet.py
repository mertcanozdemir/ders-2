"""
BMM 411 - Biomedical Image Processing
Week 2: Python for Image Processing

HIZLI REFERANS KARTI (CHEAT SHEET)
==================================
"""

import numpy as np
import cv2
import matplotlib.pyplot as plt

# =============================================================================
# ARRAY OLUSTURMA
# =============================================================================

h, w = 512, 512  # yukseklik, genislik

# Siyah goruntu (tum sifir)
black = np.zeros((h, w), dtype=np.uint8)

# Beyaz goruntu (tum 255)
white = np.ones((h, w), dtype=np.uint8) * 255

# Gri goruntu (sabit deger)
gray = np.full((h, w), 128, dtype=np.uint8)

# Random goruntu
random_img = np.random.randint(0, 256, (h, w), dtype=np.uint8)

# Renkli siyah goruntu (3 kanal)
black_color = np.zeros((h, w, 3), dtype=np.uint8)

# =============================================================================
# OKUMA / YAZMA
# =============================================================================

# Grayscale oku
img = cv2.imread('chest_xray.jpg', 0)           # 0 = grayscale
img = cv2.imread('chest_xray.jpg', cv2.IMREAD_GRAYSCALE)

# Renkli oku (BGR!)
img_color = cv2.imread('image.jpg', 1)          # 1 = color
img_color = cv2.imread('image.jpg', cv2.COLOR_BGR2RGB)

# BGR -> RGB donusumu (matplotlib icin)
img_rgb = cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB)

# Kaydet
cv2.imwrite('output.jpg', img)                  # JPEG
cv2.imwrite('output.png', img)                  # PNG (lossless)
cv2.imwrite('output.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 95])  # Kaliteli JPEG

# =============================================================================
# GOSTERME (MATPLOTLIB)
# =============================================================================

# Tek goruntu
plt.imshow(img, cmap='gray')
plt.axis('off')
plt.show()

# Colorbar ile
plt.imshow(img, cmap='gray')
plt.colorbar()
plt.show()

# Yan yana (subplot)
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].imshow(img1, cmap='gray')
axes[0].set_title('Image 1')
axes[0].axis('off')
axes[1].imshow(img2, cmap='gray')
axes[1].set_title('Image 2')
axes[1].axis('off')
plt.tight_layout()
plt.show()

# Kaydet
plt.savefig('output.png', dpi=150, bbox_inches='tight')

# =============================================================================
# TEMEL ISLEMLER
# =============================================================================

# Parlaklik artir/azalt
bright = np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)
dark = np.clip(img.astype(np.int16) - 50, 0, 255).astype(np.uint8)

# Kontrast artir
contrast = np.clip(img.astype(np.float32) * 1.5, 0, 255).astype(np.uint8)

# Negatif (inverse)
negative = 255 - img

# Normalize (0-1 araligina)
normalized = img.astype(np.float32) / 255.0

# 0-255'e geri don
back = (normalized * 255).astype(np.uint8)

# Clipping (degerleri sinirla) - COK ONEMLI!
result = np.clip(result, 0, 255).astype(np.uint8)

# =============================================================================
# OZELLIKLER
# =============================================================================

print(f"Shape: {img.shape}")           # (yukseklik, genislik) veya (h, w, 3)
print(f"Size: {img.size}")             # toplam pixel
print(f"Dtype: {img.dtype}")           # veri tipi (uint8, float32, vs)
print(f"Min: {img.min()}")             # minimum deger
print(f"Max: {img.max()}")             # maximum deger
print(f"Mean: {img.mean():.2f}")       # ortalama
print(f"Std: {img.std():.2f}")         # standart sapma
print(f"Memory: {img.nbytes/1024:.1f} KB")  # bellek kullanimi

# Grayscale mi color mi?
if len(img.shape) == 2:
    print("Grayscale")
elif len(img.shape) == 3:
    print(f"Color, {img.shape[2]} channels")

# =============================================================================
# INDEXING & SLICING
# =============================================================================

# Tek pixel - DIKKAT: img[satir, sutun] = img[y, x]
pixel = img[100, 200]           # satir 100, sutun 200

# Satir
row = img[50, :]                # 50. satir, tum sutunlar

# Sutun
col = img[:, 100]               # tum satirlar, 100. sutun

# ROI (Region of Interest)
roi = img[100:200, 150:250]     # satir 100-199, sutun 150-249

# Her 2 pixel'de bir
downsampled = img[::2, ::2]     # yari boyut

# Ters cevir
flipped_v = img[::-1, :]        # dikey
flipped_h = img[:, ::-1]        # yatay
flipped_both = img[::-1, ::-1]  # her ikisi

# =============================================================================
# HISTOGRAM
# =============================================================================

# Histogram hesapla
hist = cv2.calcHist([img], [0], None, [256], [0, 256])

# Goruntule
plt.plot(hist)
plt.xlim([0, 256])
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')
plt.show()

# =============================================================================
# YAYGIN HATALAR VE COZUMLERI
# =============================================================================

"""
1. OVERFLOW HATASI
-----------------
YANLIS:
    result = img + 50  # uint8 tasabilir!

DOGRU:
    result = np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)


2. KOORDINAT HATASI
-------------------
YANLIS:
    pixel = img[x, y]  # matematik gibi

DOGRU:
    pixel = img[y, x]  # img[satir, sutun]


3. BGR/RGB HATASI
-----------------
OpenCV BGR okur, matplotlib RGB bekler!

COZUM:
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)


4. DOSYA YOLU (WINDOWS)
-----------------------
YANLIS:
    path = "C:\\Users\\image.jpg"  # backslash problemi

DOGRU:
    path = r"C:\\Users\\image.jpg"  # raw string
    path = "C:/Users/image.jpg"    # forward slash


5. NONE KONTROLU
----------------
img = cv2.imread('dosya.jpg', 0)
if img is None:
    print("HATA: Dosya bulunamadi!")
    exit()
"""

# =============================================================================
# KULLANISLI COLORMAP'LER
# =============================================================================

"""
GRAYSCALE GORUNTULER ICIN:
- 'gray'    : Standart gri tonlari
- 'bone'    : Mavi tonlu, X-ray icin iyi
- 'hot'     : Isi haritasi (siyah-kirmizi-sari-beyaz)
- 'viridis' : Modern, erisilebilir
- 'plasma'  : Sicak renkler

KULLANIM:
plt.imshow(img, cmap='bone')
"""

# =============================================================================
# DATA TYPES
# =============================================================================

"""
uint8   : 0-255         -> Standart goruntuler
uint16  : 0-65535       -> Medikal (CT, MRI)
float32 : herhangi      -> Isleme icin
float64 : herhangi      -> Yuksek hassasiyet

DONUSUM:
img_float = img.astype(np.float32) / 255.0
img_uint8 = (img_float * 255).astype(np.uint8)
"""

print("Cheat sheet yuklendi!")
print("Bu dosyayi referans olarak kullanabilirsiniz.")
