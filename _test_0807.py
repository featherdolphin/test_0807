import cv2

img_1 = cv2.imread("316_px_Lenna.jpg")
#cv2.imshow("win",img_1)
#cv2.waitKey(0)

img_2 = cv2.imread("../_640_480Two_dogs_in_TaijianNP.jpg")
#cv2.imshow("win",img_2)
#cv2.waitKey(0)

img_3 = cv2.imread("../_240_640_px_TSA_observation_deck.jpg")
#cv2.imshow("win",img_3)
#cv2.waitKey(0)

img_4 = cv2.imread("image/_HFU.svg")
#cv2.imshow("win",img_4)
#cv2.waitKey(0)

img_5 = cv2.imread("../Enscape_2023-07-14-14-00-48_edited.jpeg")
#cv2.imshow("win",img_5)
#cv2.waitKey(0)


i =int(input("1, 2, 3, 4 ,5 "))

if i == 1:
    cv2.imshow("win",img_1)
elif i == 2:
    cv2.imshow("win",img_2)
elif i == 3:
    cv2.imshow("win",img_3)
elif i == 4:
    cv2.imshow("win",img_4)
elif i == 5:
    cv2.imshow("win",img_5)
cv2.waitKey(0)