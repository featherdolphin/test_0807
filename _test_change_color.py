import cv2

img = cv2.imread("../Enscape_2023-07-14-14-00-48_edited.jpeg")
h,w,c = img.shape

"""
print(h)
print(w)
print(c)
"""

grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print(grayImg.shape)

cv2.imshow("win",grayImg)
cv2.waitKey(0)