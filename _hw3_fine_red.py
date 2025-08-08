import cv2
import numpy as np

img = cv2.imread("../mcdonald_point_card.png")
#img = cv2.imread("../_P1232309.png")
#img = cv2.imread("../_P1222285.png")
hsvImg = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
print(hsvImg.shape)

lowRange = np.array([0, 123, 100])
hightRange = np.array([360, 255, 255])

mask = cv2.inRange(hsvImg, lowRange, hightRange)


#膨脹與侵蝕切換高斯模糊
value = int(input("Please enter 1, 2, 3, "))
if value == 1:
    kernel = np.ones((10,10), np.uint8)
    erodeImg = cv2.erode(mask, kernel)
    dilateImg = cv2.dilate(erodeImg, kernel)
elif value == 2:
    #dilateImg = mask
    newImg = cv2.GaussianBlur(img, (5,5), 0)
    cv2.imshow("winblur", newImg)
elif value == 3:
    newImg = cv2.medianBlur(mask, 3)
    cv2.imshow("winblur", newImg)


countours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

for count in countours:
    x, y, w, h = cv2.boundingRect(count)
    cv2.rectangle(img, (x,y),(x+w,y+h) , (255,0,0),2)

cv2.imshow("win",img)
cv2.imshow("mask",mask)
cv2.imshow("img",img)
cv2.waitKey(0)