
import cv2
import matplotlib.pyplot as plt

# Read image
img = cv2.imread('D:\DIP PRACTICAL\image.png')
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Basic operations
resize = cv2.resize(img, (300, 300))
crop = img[50:200, 50:200]
rotate = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
flip = cv2.flip(img, 1)

# Display images
images = [img, resize, crop, rotate, flip]
titles = ['Original', 'Resize', 'Crop', 'Rotate', 'Flip']

for i in range(5):
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i])
    plt.title(titles[i])
    plt.axis('off')

plt.show()

# Save image
cv2.imwrite('output.jpg', cv2.cvtColor(flip, cv2.COLOR_RGB2BGR))
