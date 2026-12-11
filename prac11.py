import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

# Blur image
blur = cv2.GaussianBlur(img, (15, 15), 5)

# Create Gaussian PSF
psf = np.zeros(img.shape, np.float32)
kernel = cv2.getGaussianKernel(15, 5)
psf[:15, :15] = kernel @ kernel.T
psf = np.fft.ifftshift(psf)

# Wiener filtering
H = np.fft.fft2(psf)
G = np.fft.fft2(blur)

K = 0.01
F = (np.conj(H) / (np.abs(H)**2 + K)) * G

deblur = np.abs(np.fft.ifft2(F))
deblur = np.uint8(np.clip(deblur, 0, 255))

images = [img, blur, deblur]
titles = ['Original', 'Blurred', 'Deblurred']

for i in range(3):
    plt.subplot(1, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.show()