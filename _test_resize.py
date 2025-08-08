import cv2

img_1 = cv2.imread("316_px_Lenna.jpg")
img_1 = cv2.resize(img_1,(60,60))
img_1 = cv2.resize(img_1,(500,500), interpolation = cv2.INTER_NEAREST)

cv2.imshow("win",img_1)
cv2.waitKey(0)