
import cv2
import matplotlib.pyplot as plt

img = cv2.imread(r'D:\DIP PRACTICAL\image.png', 0)

reference = cv2.imread(r'D:\DIP PRACTICAL\reference.png', 0)

# Check images
if img is None:
    print("Original image not found!")
elif reference is None:
    print("Reference image not found!")
else:
    equalized = cv2.equalizeHist(img)
    specified = cv2.equalizeHist(reference)

    images = [img, equalized, reference, specified]
    titles = ['Original', 'Equalized', 'Reference', 'Specified']

    for i in range(4):
        plt.subplot(2, 2, i+1)
        plt.imshow(images[i], cmap='gray')
        plt.title(titles[i])
        plt.axis('off')

    plt.show()
