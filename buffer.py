import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("Nature.png")
cropped_img = img[0:200,0:200]
cropped_rgb = cv2.cvtColor(cropped_img,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("Cropped Image")
plt.show()

(h,w) = img.shape[:2]
centre = (w//2,h//2)
m = cv2.getRotationMatrix2D(centre,60,1.0)
rotated_img = cv2.warpAffine(img,m,(w,h))

rotated_rgb = cv2.cvtColor(rotated_img,cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated Image")
plt.show()