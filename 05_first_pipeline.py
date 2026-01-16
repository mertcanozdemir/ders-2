"""
BMM 411 - Biomedical Image Processing
Week 2: Python for Image Processing
Bolum 5: Ilk Komple Ornek - Image Processing Pipeline

Pipeline: Okuma -> Isleme -> Kaydetme
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

print("="*60)
print("ILK IMAGE PROCESSING PIPELINE")
print("="*60)

# =============================================================================
# 1. GORUNTU OKU
# =============================================================================

print("\n1. Goruntu okunuyor...")
img = cv2.imread('chest_xray.jpg', 0)

if img is None:
    print("HATA: Goruntu bulunamadi!")
    print("'chest_xray.jpg' dosyasinin bu klasorde oldugunu kontrol edin.")
    exit()

print("   Goruntu basariyla yuklendi!")

# =============================================================================
# 2. OZELLIKLERI KONTROL ET
# =============================================================================

print("\n2. Ozellikler kontrol ediliyor...")
print(f"   Orijinal - Min: {img.min()}, Max: {img.max()}, Mean: {img.mean():.1f}")
print(f"   Shape: {img.shape}")
print(f"   Dtype: {img.dtype}")

# =============================================================================
# 3. ISLE: Parlaklik ve kontrast artir
# =============================================================================

print("\n3. Goruntu isleniyor...")
print("   Parlaklik ve kontrast artiriliyor...")

# Formul: yeni = eski * kontrast + parlaklik
# kontrast > 1: kontrast artar
# parlaklik > 0: goruntu parlaklaşır

kontrast = 1.5
parlaklik = 30

# Islem
enhanced = img * kontrast + parlaklik

# Degerleri 0-255 arasinda tut (ONEMLI!)
enhanced = np.clip(enhanced, 0, 255)

# uint8'e donustur (ONEMLI!)
enhanced = enhanced.astype(np.uint8)

# Tek satirda yazim:
# enhanced = np.clip(img * 1.5 + 30, 0, 255).astype(np.uint8)

print("   Isleme tamamlandi!")

# =============================================================================
# 4. SONUCLARI KONTROL ET
# =============================================================================

print("\n4. Sonuclar kontrol ediliyor...")
print(f"   Islenmis - Min: {enhanced.min()}, Max: {enhanced.max()}, Mean: {enhanced.mean():.1f}")

# Karsilastirma
print(f"\n   Degisim:")
print(f"   - Mean: {img.mean():.1f} -> {enhanced.mean():.1f} ({enhanced.mean() - img.mean():+.1f})")
print(f"   - Min:  {img.min()} -> {enhanced.min()}")
print(f"   - Max:  {img.max()} -> {enhanced.max()}")

# =============================================================================
# 5. GORSELLESTIR
# =============================================================================

print("\n5. Gorsellestiriliyor...")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Orijinal
axes[0].imshow(img, cmap='gray', vmin=0, vmax=255)
axes[0].set_title(f'Original\n(mean={img.mean():.1f}, min={img.min()}, max={img.max()})')
axes[0].axis('off')

# Islenmis
axes[1].imshow(enhanced, cmap='gray', vmin=0, vmax=255)
axes[1].set_title(f'Enhanced (x{kontrast} + {parlaklik})\n(mean={enhanced.mean():.1f}, min={enhanced.min()}, max={enhanced.max()})')
axes[1].axis('off')

plt.tight_layout()
plt.savefig('pipeline_output.png', dpi=150, bbox_inches='tight')
plt.show()

print("   Gorsel kaydedildi: pipeline_output.png")

# =============================================================================
# 6. KAYDET
# =============================================================================

print("\n6. Goruntu kaydediliyor...")
cv2.imwrite('enhanced_xray.jpg', enhanced)
print("   Islenmis goruntu kaydedildi: enhanced_xray.jpg")

# =============================================================================
# 7. HISTOGRAMLAR ILE KARSILASTIR (BONUS)
# =============================================================================

print("\n7. Histogram karsilastirmasi...")

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Goruntuler
axes[0, 0].imshow(img, cmap='gray', vmin=0, vmax=255)
axes[0, 0].set_title('Original Image')
axes[0, 0].axis('off')

axes[0, 1].imshow(enhanced, cmap='gray', vmin=0, vmax=255)
axes[0, 1].set_title('Enhanced Image')
axes[0, 1].axis('off')

# Histogramlar
hist_orig = cv2.calcHist([img], [0], None, [256], [0, 256])
hist_enhanced = cv2.calcHist([enhanced], [0], None, [256], [0, 256])

axes[1, 0].plot(hist_orig, color='gray')
axes[1, 0].set_title('Original Histogram')
axes[1, 0].set_xlim([0, 256])
axes[1, 0].set_xlabel('Pixel Intensity')
axes[1, 0].set_ylabel('Frequency')
axes[1, 0].grid(True, alpha=0.3)

axes[1, 1].plot(hist_enhanced, color='blue')
axes[1, 1].set_title('Enhanced Histogram')
axes[1, 1].set_xlim([0, 256])
axes[1, 1].set_xlabel('Pixel Intensity')
axes[1, 1].set_ylabel('Frequency')
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('pipeline_histogram.png', dpi=150, bbox_inches='tight')
plt.show()

print("   Histogram kaydedildi: pipeline_histogram.png")

# =============================================================================
# OZET
# =============================================================================

print("\n" + "="*60)
print("PIPELINE TAMAMLANDI!")
print("="*60)
print("""
Adimlar:
1. Okuma    : cv2.imread()
2. Kontrol  : shape, min, max, dtype
3. Isleme   : matematiksel operasyonlar
4. Clipping : np.clip() ile degerleri sinirla
5. Tip      : .astype(np.uint8)
6. Gorsel   : matplotlib
7. Kaydetme : cv2.imwrite()

Olusturulan dosyalar:
- enhanced_xray.jpg     : Islenmis goruntu
- pipeline_output.png   : Karsilastirma gorseli
- pipeline_histogram.png: Histogram karsilastirmasi
""")
