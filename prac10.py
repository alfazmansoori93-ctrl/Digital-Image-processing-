import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

# Add Gaussian noise
noise = np.random.normal(0, 25, img.shape)
gaussian = np.uint8(np.clip(img + noise, 0, 255))

# Add Salt and Pepper noise
sp = img.copy()
sp[np.random.random(img.shape) < 0.05] = 0
sp[np.random.random(img.shape) < 0.05] = 255

# Apply filters
mean = cv2.blur(gaussian, (3, 3))
median = cv2.medianBlur(sp, 3)
gaussian_filter = cv2.GaussianBlur(gaussian, (3, 3), 0)

images = [img, gaussian, sp, mean, median, gaussian_filter]
titles = ['Original', 'Gaussian Noise', 'Salt & Pepper',
          'Mean Filter', 'Median Filter', 'Gaussian Filter']

for i in range(6):
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.show()