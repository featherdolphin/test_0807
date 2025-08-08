import mediapipe as mp
import cv2


mp_face = mp.solutions.face_detection
mp_draw = mp.solutions.drawing_utils


#try:

#img = cv2.imread("316_px_Lenna.jpg")
#img = cv2.imread("../_000580770006.jpg")
#img = cv2.imread("../_000580770029.jpg")
img = cv2.imread("../_LINE_P20230617_095010411.jpg")

rgbImg = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)


face_detect = mp_face.FaceDetection(model_selection = 1, min_detection_confidence = 0.5)
results = face_detect.process(rgbImg)
print(results.detections)

if results.detections is None:
    print("ERROR:FIND NOT IMAGE!")
else:   
    for detection in results.detections:

        (h, w, c) = (rgbImg.shape)
        print(rgbImg.shape)

        print(detection)

        """
        mp_draw.draw_detection(img,detection)
        """

        boxWidth = int(detection.location_data.relative_bounding_box.width*w)
        #px = 111.5114929676056
        boxHeight = int(detection.location_data.relative_bounding_box.height*h)
        #px = 111.51541066169738772
        boxXmin = int(detection.location_data.relative_bounding_box.xmin*w)
        #px = 128.45875954627990656
        boxYmin = int(detection.location_data.relative_bounding_box.ymin*h)
        #px = 125.3381843566894472
        print(boxWidth)
        print(boxHeight)
        print(boxXmin)
        print(boxYmin)
        x2 = boxXmin+boxWidth
        y2 = boxYmin+boxHeight
    
        cv2.rectangle(img, (boxXmin,boxYmin), (boxXmin+boxWidth,boxYmin+boxHeight), (0,255,0), 2)
        img2 = cv2.resize(img,(40,40))
        img3 = cv2.resize(img2,(500,500), interpolation = cv2.INTER_NEAREST)
        newImg = img3[boxYmin:y2, boxXmin:x2]
        img[boxYmin:y2, boxXmin:x2]=newImg
        #rgbImg[boxYmin:y2, boxXmin:x2] = newImg
            

#cv2.imshow("result", img3)
cv2.imshow("new img", img)


cv2.waitKey(0)
#except Exception as e:
