import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

# Create mask
mask = np.zeros((img.shape[0]+2, img.shape[1]+2), np.uint8)

# Region Growing
cv2.floodFill(img.copy(), mask, (100, 100), 255,
              loDiff=10, upDiff=10)

region = mask[1:-1, 1:-1] * 255

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Original')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(region, cmap='gray')
plt.title('Region Segmentation')
plt.axis('off')

plt.show()