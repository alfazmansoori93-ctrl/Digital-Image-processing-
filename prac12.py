
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread(r'D:\DIP PRACTICAL\image.png', 0)

if img is None:
    print("Image not found!")
else:
    # Edge Detection
    edge = cv2.Canny(img, 100, 200)

    # Line Detection
    lines = cv2.HoughLinesP(edge, 1, np.pi/180, 100,
                            minLineLength=50, maxLineGap=10)

    line_img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

    if lines is not None:
        for x1, y1, x2, y2 in lines.reshape(-1, 4):
            cv2.line(line_img, (x1, y1), (x2, y2),
                     (0, 0, 255), 2)

    # Point Detection
    kernel = np.array([[-1, -1, -1],
                       [-1,  8, -1],
                       [-1, -1, -1]])

    point = cv2.filter2D(img, cv2.CV_32F, kernel)
    point = cv2.convertScaleAbs(point)
    _, point = cv2.threshold(point, 50, 255,
                             cv2.THRESH_BINARY)

    images = [img, edge, line_img, point]
    titles = ['Original', 'Edge', 'Line', 'Point']

    for i in range(4):
        plt.subplot(2, 2, i+1)

        if i == 2:
            plt.imshow(cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB))
        else:
            plt.imshow(images[i], cmap='gray')

        plt.title(titles[i])
        plt.axis('off')

    plt.show()
