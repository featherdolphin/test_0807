import cv2

img = cv2.imread("316_px_Lenna.jpg")
cv2.namedWindow("win")

circle = 6
def update_it(x):
    global circle
    circle = x
    print(circle)

cv2.createTrackbar("circle", "win", 0, 100, update_it)
center = (158,158)
color = (0,0,255)

while cv2.waitKey(60) != 27:        
    oriImg = img.copy()    
    cv2.circle(oriImg, center, circle, color, -1)
    cv2.imshow("win", oriImg)
    
    #print(cv2.waitKey(60))
    


    