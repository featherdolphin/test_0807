import cv2

#img_1 = cv2.imread("316_px_Lenna.jpg")
#img_2 = cv2.imread("../_640_480Two_dogs_in_TaijianNP.jpg")
img_5 = cv2.imread("../Enscape_2023-07-14-14-00-48_edited.jpeg")

#oriImg = img_1.copy()
#oriImg = img_2.copy()
oriImg = img_5.copy()

#cv2.circle(img_1, (150,150), 15, (0,0,255), -1)
#cv2.rectangle(img_2, (300,700), (5,5), (0,0,255), 2)
cv2.circle(img_5, (240,270), 30, (0,0,255), 2)

#cv2.imshow("win", img_2)
#cv2.waitKey(0)

cv2.imwrite("circle_lean.jpg", img_5)
