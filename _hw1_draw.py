import cv2

#img_1 = cv2.imread("316_px_Lenna.jpg")
#img_2 = cv2.imread("../_640_480Two_dogs_in_TaijianNP.jpg")
#img_5 = cv2.imread("../Enscape_2023-07-14-14-00-48_edited.jpeg")

value = int(input("Please enter 1, 2, 3 "))
if value == 1:
    img_1 = cv2.imread("316_px_Lenna.jpg")
    cv2.circle(img_1, (150,150), 15, (0,0,255), -1)
elif value == 2:
    img_2 = cv2.imread("../_640_480Two_dogs_in_TaijianNP.jpg")
    cv2.rectangle(img_2, (300,700), (5,5), (0,0,255), 2)
elif value == 3:
    img_5 = cv2.imread("../Enscape_2023-07-14-14-00-48_edited.jpeg")
    cv2.circle(img_5, (240,270), 30, (0,0,255), 2)

cv2.waitKey(0)