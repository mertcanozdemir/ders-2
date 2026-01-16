"""
BMM 411 - Biomedical Image Processing
Week 2: Python for Image Processing
Bolum 3: Goruntu Okuma/Yazma (Image I/O)
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# OPENCV ILE GORUNTU OKUMA
# =============================================================================

print("="*50)
print("OPENCV ILE GORUNTU OKUMA")
print("="*50)

# Grayscale okuma
img_gray = cv2.imread('chest_xray.jpg', cv2.IMREAD_GRAYSCALE)
# veya kisaca: cv2.imread('chest_xray.jpg', 0)

# Renkli okuma
# img_color = cv2.imread('photo.jpg', cv2.IMREAD_COLOR)
# veya: cv2.imread('photo.jpg', 1)

# Kontrol et
if img_gray is None:
    print("HATA: Goruntu okunamadi!")
    print("Dosya yolunu kontrol edin.")
else:
    print(f"Goruntu yuklendi: {img_gray.shape}")
    print(f"Veri tipi: {img_gray.dtype}")
    print(f"Min deger: {img_gray.min()}")
    print(f"Max deger: {img_gray.max()}")
    print(f"Ortalama: {img_gray.mean():.2f}")

# ONEMLI UYARI: OpenCV renkli goruntuleri BGR olarak okur, RGB degil!

# =============================================================================
# MATPLOTLIB ILE GOSTERME
# =============================================================================

print("\n" + "="*50)
print("MATPLOTLIB ILE GOSTERME")
print("="*50)

if img_gray is not None:
    # Tek goruntu goster
    plt.figure(figsize=(8, 6))
    plt.imshow(img_gray, cmap='gray')
    plt.title('Chest X-Ray')
    plt.axis('off')  # Eksenleri gizle
    plt.colorbar()   # Yogunluk skalasi
    plt.savefig('output_single.png', dpi=150, bbox_inches='tight')
    plt.show()
    print("Tek goruntu kaydedildi: output_single.png")

# =============================================================================
# BIRDEN FAZLA GORUNTU (SUBPLOT)
# =============================================================================

print("\n" + "="*50)
print("BIRDEN FAZLA GORUNTU")
print("="*50)

if img_gray is not None:
    # 1 satir, 3 sutun
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    # Orijinal
    axes[0].imshow(img_gray, cmap='gray')
    axes[0].set_title('Original (gray)')
    axes[0].axis('off')

    # Farkli colormap - hot
    axes[1].imshow(img_gray, cmap='hot')
    axes[1].set_title('Hot Colormap')
    axes[1].axis('off')

    # Farkli colormap - bone
    axes[2].imshow(img_gray, cmap='bone')
    axes[2].set_title('Bone Colormap')
    axes[2].axis('off')

    plt.tight_layout()
    plt.savefig('output_colormaps.png', dpi=150, bbox_inches='tight')
    plt.show()
    print("Colormap karsilastirmasi kaydedildi: output_colormaps.png")

# =============================================================================
# COLORMAP'LER
# =============================================================================

"""
Medikal goruntuler icin onerilen colormap'ler:
- 'gray'   : Standart grayscale
- 'bone'   : Mavi tonlu, X-ray icin populer
- 'hot'    : Isi haritasi gibi
- 'viridis': Modern, perceptually uniform
- 'jet'    : Renkli ama dikkatli kullanin

Genelde 'gray' kullanacagiz ama bazen 'hot' detaylari daha iyi gosterir
"""

# =============================================================================
# GORUNTU KAYDETME
# =============================================================================

print("\n" + "="*50)
print("GORUNTU KAYDETME")
print("="*50)

if img_gray is not None:
    # Basit kaydetme
    cv2.imwrite('output.jpg', img_gray)
    print("Kaydedildi: output.jpg")

    # Kalite ayarli (JPEG icin 0-100)
    cv2.imwrite('output_high.jpg', img_gray,
                [cv2.IMWRITE_JPEG_QUALITY, 95])
    print("Yuksek kalite kaydedildi: output_high.jpg")

    # PNG (lossless)
    cv2.imwrite('output.png', img_gray)
    print("PNG kaydedildi: output.png")

    # Islenmis goruntu kaydet
    inverted = 255 - img_gray
    cv2.imwrite('inverted.jpg', inverted)
    print("Negatif goruntu kaydedildi: inverted.jpg")

"""
Format karsilastirmasi:
- JPEG: kayipli sikistirma, kucuk dosya
- PNG: kayipsiz, buyuk dosya
- TIFF: medikal goruntuler icin
- BMP: sikistirilmamis
"""

# =============================================================================
# GORUNTU OZELLIKLERI
# =============================================================================

print("\n" + "="*50)
print("GORUNTU OZELLIKLERI")
print("="*50)

if img_gray is not None:
    img = img_gray

    # Temel ozellikler
    print(f"Shape: {img.shape}")       # (yukseklik, genislik)
    print(f"Size: {img.size}")         # toplam pixel
    print(f"Dtype: {img.dtype}")       # veri tipi

    # Istatistikler
    print(f"\nMin yogunluk: {img.min()}")
    print(f"Max yogunluk: {img.max()}")
    print(f"Ortalama: {img.mean():.2f}")
    print(f"Std sapma: {img.std():.2f}")

    # Bellek kullanimi
    memory_mb = img.nbytes / (1024 * 1024)
    print(f"\nBellek: {memory_mb:.2f} MB")

    # Grayscale mi color mi?
    if len(img.shape) == 2:
        print("Tip: Grayscale goruntu")
    elif len(img.shape) == 3:
        print(f"Tip: Renkli goruntu, {img.shape[2]} kanal")

# =============================================================================
# BGR VS RGB DONUSUMU
# =============================================================================

print("\n" + "="*50)
print("BGR VS RGB DONUSUMU")
print("="*50)

"""
OpenCV BGR okur, matplotlib RGB bekler!

# Renkli goruntu okuma ve donusum
img_bgr = cv2.imread('photo.jpg')  # BGR!

# RGB'ye cevir (matplotlib icin)
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

# Veya grayscale oku (problem yok)
img_gray = cv2.imread('photo.jpg', 0)
"""

# =============================================================================
# DOSYA YOLU UYARISI
# =============================================================================

print("\n" + "="*50)
print("DOSYA YOLU UYARISI")
print("="*50)

"""
Windows'ta backslash problemi:

# Yontem 1: raw string (r)
path = r"C:\\Users\\Data\\image.jpg"

# Yontem 2: forward slash
path = "C:/Users/Data/image.jpg"

# Yontem 3: double backslash
path = "C:\\\\Users\\\\Data\\\\image.jpg"
"""

print("Windows'ta dosya yolu icin r'' veya / kullanin")
print('Ornek: r"C:\\Users\\Data\\image.jpg"')
print('Ornek: "C:/Users/Data/image.jpg"')
