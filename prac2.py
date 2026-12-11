import cv2
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

bright = cv2.convertScaleAbs(gray, alpha=1, beta=50)
dark = cv2.convertScaleAbs(gray, alpha=1, beta=-50)
contrast = cv2.convertScaleAbs(gray, alpha=2, beta=0)

images = [gray, bright, dark, contrast]
titles = ['Gray', 'Bright', 'Dark', 'Contrast']

for i in range(4):
    plt.subplot(2, 2, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.show()