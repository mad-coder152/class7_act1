import cv2 
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("Nature.png")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
(h,w) = img.shape[:2]
centre = (w//2, h//2)
m = cv2.getRotationMatrix2D(centre,-45,1.0)
rotated = cv2.warpAffine(img,m,(w,h))

rotated_rgb = cv2.cvtColor(rotated,cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated Image")
plt.show()

brightness_matrix = np.ones(img.shape,dtype = "uint8")*100
bright_img= cv2.add(img_rgb,brightness_matrix)
brightened_rgb = cv2.cvtColor(bright_img,cv2.COLOR_BGR2RGB)
plt.imshow(bright_img)
plt.title("Brightened Image")
plt.show()
