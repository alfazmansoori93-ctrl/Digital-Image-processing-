import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

bright = np.uint8(255 * (img / 255) ** 0.5)
dark = np.uint8(255 * (img / 255) ** 2)

images = [img, bright, dark]
titles = ['Original', 'Bright', 'Dark']

for i in range(3):
    plt.subplot(1, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.show()