import cv2

#img_1 = cv2.imread("316_px_Lenna.jpg")
#img_2 = cv2.imread("../_640_480Two_dogs_in_TaijianNP.jpg")
#img_5 = cv2.imread("../Enscape_2023-07-14-14-00-48_edited.jpeg")

def show_and_draw_1():
    img = cv2.imread("316_px_Lenna.jpg")
    cv2.circle(img, (150,150), 15, (0,0,255), -1)
    cv2.imshow("win",img)
    cv2.waitKey(0)
def show_and_draw_2():
    img = cv2.imread("../_640_480Two_dogs_in_TaijianNP.jpg")
    cv2.rectangle(img, (300,700), (5,5), (0,0,255), 2)
    cv2.imshow("win",img)
    cv2.waitKey(0)
def show_and_draw_3():
    img = cv2.imread("../Enscape_2023-07-14-14-00-48_edited.jpeg")
    cv2.circle(img, (240,270), 30, (0,0,255), 2)
    cv2.imshow("win",img)
    cv2.waitKey(0)



funcList = [show_and_draw_1,show_and_draw_2,show_and_draw_3]
value = int(input("Please enter 1, 2, 3 "))
funcList[value-1]()