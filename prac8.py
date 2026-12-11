import cv2
import matplotlib.pyplot as plt

img = cv2.imread('D:\DIP PRACTICAL\image.png', 0)

plt.figure(figsize=(10, 6))

for i in range(8):
    bit = cv2.bitwise_and(img, 1 << i)
    bit = bit * (255 // (1 << i))

    plt.subplot(2, 4, i+1)
    plt.imshow(bit, cmap='gray')
    plt.title('Bit Plane ' + str(i))
    plt.axis('off')

plt.show()