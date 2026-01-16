"""
BMM 411 - Biomedical Image Processing
Week 2: Python for Image Processing
Bolum 6: Pratik Alistirma - Checkerboard Pattern

GOREV:
1. 8x8 array olustur
2. Alternatif 0 ve 255 degerleri (satranc tahtasi gibi)
3. 256x256'ya buyut (her kare 32x32 pixel)
4. Goster ve kaydet
"""

import numpy as np
import cv2
import matplotlib.pyplot as plt

print("="*50)
print("CHECKERBOARD PATTERN OLUSTURMA")
print("="*50)

# =============================================================================
# YONTEM 1: LOOP ILE (BASIT)
# =============================================================================

print("\nYontem 1: Loop ile...")

checkerboard_loop = np.zeros((8, 8), dtype=np.uint8)
for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 0:
            checkerboard_loop[i, j] = 255

print("8x8 Checkerboard (loop):")
print(checkerboard_loop)

# =============================================================================
# YONTEM 2: VECTORIZED (HIZLI)
# =============================================================================

print("\nYontem 2: Vectorized (NumPy)...")

# np.indices ile
# np.indices((8,8)) iki tane 8x8 array dondurur:
# birincisi satir indeksleri, ikincisi sutun indeksleri
indices = np.indices((8, 8))
checkerboard_vec = (indices.sum(axis=0) % 2) * 255
checkerboard_vec = checkerboard_vec.astype(np.uint8)

print("8x8 Checkerboard (vectorized):")
print(checkerboard_vec)

# Tek satirda:
# checkerboard = ((np.indices((8, 8)).sum(axis=0) % 2) * 255).astype(np.uint8)

# =============================================================================
# BUYUTME: 8x8 -> 256x256
# =============================================================================

print("\n" + "="*50)
print("BUYUTME")
print("="*50)

# Kullanacagimiz checkerboard
checkerboard = checkerboard_vec.copy()

# Yontem 1: np.kron (Kronecker product)
print("\nYontem 1: np.kron ile...")
square_size = 32  # Her kare 32x32 pixel
large_kron = np.kron(checkerboard, np.ones((square_size, square_size)))
large_kron = large_kron.astype(np.uint8)
print(f"Buyutulmus shape (kron): {large_kron.shape}")

# Yontem 2: np.repeat
print("\nYontem 2: np.repeat ile...")
large_repeat = np.repeat(np.repeat(checkerboard, square_size, axis=0),
                         square_size, axis=1)
print(f"Buyutulmus shape (repeat): {large_repeat.shape}")

# Yontem 3: cv2.resize (interpolation)
print("\nYontem 3: cv2.resize ile...")
large_resize = cv2.resize(checkerboard, (256, 256), interpolation=cv2.INTER_NEAREST)
print(f"Buyutulmus shape (resize): {large_resize.shape}")

# =============================================================================
# GORSELLESTIRME
# =============================================================================

print("\n" + "="*50)
print("GORSELLESTIRME")
print("="*50)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# 8x8 orijinal
axes[0].imshow(checkerboard, cmap='gray', vmin=0, vmax=255)
axes[0].set_title('8x8 Checkerboard')
axes[0].axis('off')
# Grid cizgileri ekle
for i in range(9):
    axes[0].axhline(y=i-0.5, color='red', linewidth=0.5)
    axes[0].axvline(x=i-0.5, color='red', linewidth=0.5)

# 256x256 buyutulmus
axes[1].imshow(large_kron, cmap='gray', vmin=0, vmax=255)
axes[1].set_title('256x256 Checkerboard')
axes[1].axis('off')

# Farkli colormap ile
axes[2].imshow(large_kron, cmap='coolwarm', vmin=0, vmax=255)
axes[2].set_title('Coolwarm Colormap')
axes[2].axis('off')

plt.tight_layout()
plt.savefig('checkerboard_output.png', dpi=150, bbox_inches='tight')
plt.show()

print("Gorsel kaydedildi: checkerboard_output.png")

# =============================================================================
# KAYDETME
# =============================================================================

cv2.imwrite('checkerboard.png', large_kron)
print("Checkerboard kaydedildi: checkerboard.png")

# =============================================================================
# EKSTRA: FARKLI BOYUTLARDA CHECKERBOARD
# =============================================================================

print("\n" + "="*50)
print("EKSTRA: FARKLI BOYUTLAR")
print("="*50)

def create_checkerboard(rows, cols, square_size=1):
    """
    Checkerboard pattern olusturur.

    Args:
        rows: Satir sayisi (kare sayisi)
        cols: Sutun sayisi (kare sayisi)
        square_size: Her karenin pixel boyutu

    Returns:
        uint8 numpy array
    """
    pattern = ((np.indices((rows, cols)).sum(axis=0) % 2) * 255).astype(np.uint8)
    if square_size > 1:
        pattern = np.kron(pattern, np.ones((square_size, square_size))).astype(np.uint8)
    return pattern

# Farkli boyutlarda ornekler
cb_4x4 = create_checkerboard(4, 4, 64)      # 256x256
cb_8x8 = create_checkerboard(8, 8, 32)      # 256x256
cb_16x16 = create_checkerboard(16, 16, 16)  # 256x256

fig, axes = plt.subplots(1, 3, figsize=(12, 4))

axes[0].imshow(cb_4x4, cmap='gray')
axes[0].set_title('4x4 Pattern')
axes[0].axis('off')

axes[1].imshow(cb_8x8, cmap='gray')
axes[1].set_title('8x8 Pattern')
axes[1].axis('off')

axes[2].imshow(cb_16x16, cmap='gray')
axes[2].set_title('16x16 Pattern')
axes[2].axis('off')

plt.tight_layout()
plt.savefig('checkerboard_sizes.png', dpi=150, bbox_inches='tight')
plt.show()

print("Farkli boyutlar kaydedildi: checkerboard_sizes.png")

print("\n" + "="*50)
print("TAMAMLANDI!")
print("="*50)
