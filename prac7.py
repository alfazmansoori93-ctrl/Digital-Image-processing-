import cv2
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

nearest = cv2.resize(img, None, fx=2, fy=2,
                     interpolation=cv2.INTER_NEAREST)

bilinear = cv2.resize(img, None, fx=2, fy=2,
                      interpolation=cv2.INTER_LINEAR)

images = [img, nearest, bilinear]
titles = ['Original', 'Nearest Neighbour', 'Bilinear']

for i in range(3):
    plt.subplot(1, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.show()