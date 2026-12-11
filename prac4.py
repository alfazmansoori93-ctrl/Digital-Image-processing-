import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

c = 255 / np.log(1 + np.max(img))
log_img = c * np.log(1 + img)
log_img = np.uint8(log_img)

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Original')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(log_img, cmap='gray')
plt.title('Log Image')
plt.axis('off')

plt.show()