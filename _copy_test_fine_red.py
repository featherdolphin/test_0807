import cv2
import numpy as np

img = cv2.imread("../mcdonald_point_card.png")
#img = cv2.imread("../_P1232309.png")
rgbImg = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
print(rgbImg.shape)

lowRange = np.array([0, 123, 100])
hightRange = np.array([5, 255, 255])

mask = cv2.inRange(rgbImg, lowRange, hightRange)

#膨脹與侵蝕
kernel = np.ones((3,3), np.uint8)
erodeImg = cv2.erode(mask, kernel)
dilateImg = cv2.dilate(erodeImg, kernel)

countours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

for count in countours:
    x, y, w, h = cv2.boundingRect(count)
    cv2.rectangle(img, (x,y),(x+w,y+h) , (255,0,0),2)

cv2.imshow("win",img)
cv2.imshow("mask",mask)
cv2.imshow("img",img)
cv2.waitKey(0)