import cv2
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

slice_img = img.copy()
slice_img[(img >= 100) & (img <= 200)] = 255
slice_img[(img < 100) | (img > 200)] = 0

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Original')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(slice_img, cmap='gray')
plt.title('Grey Level Slicing')
plt.axis('off')

plt.show()