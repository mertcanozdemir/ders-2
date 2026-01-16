"""
BMM 411 - Biomedical Image Processing
Week 2: Python for Image Processing
Bolum 4: Histogram

Histogram - pixel degerlerinin dagilimi
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# GORUNTU YUKLE
# =============================================================================

img = cv2.imread('chest_xray.jpg', 0)

if img is None:
    print("HATA: Goruntu okunamadi!")
    print("'chest_xray.jpg' dosyasinin bu klasorde oldugunu kontrol edin.")
    exit()

print(f"Goruntu yuklendi: {img.shape}")

# =============================================================================
# HISTOGRAM HESAPLAMA
# =============================================================================

# OpenCV ile histogram hesapla
# calcHist([images], [channels], mask, [histSize], [ranges])
hist = cv2.calcHist([img], [0], None, [256], [0, 256])

print(f"Histogram shape: {hist.shape}")
print(f"Toplam pixel sayisi: {hist.sum()}")  # img.size ile ayni olmali

# =============================================================================
# GORUNTU VE HISTOGRAM GORSELLESTIRME
# =============================================================================

fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# Goruntu
axes[0].imshow(img, cmap='gray')
axes[0].set_title('Image')
axes[0].axis('off')

# Histogram
axes[1].plot(hist, color='black')
axes[1].set_title('Histogram')
axes[1].set_xlabel('Pixel Intensity')
axes[1].set_ylabel('Frequency')
axes[1].set_xlim([0, 256])
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('histogram_output.png', dpi=150, bbox_inches='tight')
plt.show()

print("Histogram kaydedildi: histogram_output.png")

# =============================================================================
# HISTOGRAM YORUMLAMA
# =============================================================================

"""
Histogram Yorumlama:
- X-ekseni: pixel degerleri (0-255)
- Y-ekseni: kac pixel o degerde

Dagilim Analizi:
- Solda yigilma: koyu goruntu (underexposed)
- Sagda yigilma: parlak goruntu (overexposed)
- Yayilmis: iyi kontrast
- Dar aralik: dusuk kontrast
"""

print("\n" + "="*50)
print("HISTOGRAM ISTATISTIKLERI")
print("="*50)

# Istatistikler
print(f"Min pixel degeri: {img.min()}")
print(f"Max pixel degeri: {img.max()}")
print(f"Ortalama: {img.mean():.2f}")
print(f"Medyan: {np.median(img):.2f}")
print(f"Std sapma: {img.std():.2f}")

# Kontrast degerlendirmesi
contrast_range = img.max() - img.min()
print(f"\nKontrast araligi: {contrast_range}")

if contrast_range < 100:
    print("Dusuk kontrastli goruntu")
elif contrast_range < 200:
    print("Orta kontrastli goruntu")
else:
    print("Yuksek kontrastli goruntu")

# =============================================================================
# FARKLI GORUNTULER ICIN HISTOGRAM KARSILASTIRMASI
# =============================================================================

print("\n" + "="*50)
print("FARKLI ISLENMIS GORUNTULER")
print("="*50)

# Orijinal, parlak ve koyu versiyonlar
bright = np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)
dark = np.clip(img.astype(np.int16) - 50, 0, 255).astype(np.uint8)

# Histogramlari hesapla
hist_orig = cv2.calcHist([img], [0], None, [256], [0, 256])
hist_bright = cv2.calcHist([bright], [0], None, [256], [0, 256])
hist_dark = cv2.calcHist([dark], [0], None, [256], [0, 256])

# Gorsellestir
fig, axes = plt.subplots(2, 3, figsize=(15, 8))

# Ust satir: Goruntuler
axes[0, 0].imshow(dark, cmap='gray', vmin=0, vmax=255)
axes[0, 0].set_title(f'Dark (mean={dark.mean():.1f})')
axes[0, 0].axis('off')

axes[0, 1].imshow(img, cmap='gray', vmin=0, vmax=255)
axes[0, 1].set_title(f'Original (mean={img.mean():.1f})')
axes[0, 1].axis('off')

axes[0, 2].imshow(bright, cmap='gray', vmin=0, vmax=255)
axes[0, 2].set_title(f'Bright (mean={bright.mean():.1f})')
axes[0, 2].axis('off')

# Alt satir: Histogramlar
axes[1, 0].plot(hist_dark, color='darkblue')
axes[1, 0].set_xlim([0, 256])
axes[1, 0].set_title('Dark Histogram')
axes[1, 0].grid(True, alpha=0.3)

axes[1, 1].plot(hist_orig, color='black')
axes[1, 1].set_xlim([0, 256])
axes[1, 1].set_title('Original Histogram')
axes[1, 1].grid(True, alpha=0.3)

axes[1, 2].plot(hist_bright, color='orange')
axes[1, 2].set_xlim([0, 256])
axes[1, 2].set_title('Bright Histogram')
axes[1, 2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('histogram_comparison.png', dpi=150, bbox_inches='tight')
plt.show()

print("Histogram karsilastirmasi kaydedildi: histogram_comparison.png")
