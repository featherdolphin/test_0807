import mediapipe as mp
import cv2

mp_face = mp.solutions.face_detection
mp_draw = mp.solutions.drawing_utils
#try:
img = cv2.imread("316_px_Lenna.jpg")
rgbImg = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

face_detect = mp_face.FaceDetection(model_selection = 1, min_detection_confidence = 0.5)
results = face_detect.process(rgbImg)
print(results.detections)

if results.detections:
    
    for detection in results.detections:
        mp_draw.draw_detection(img,detection)
    cv2.imshow("result", img)
    cv2.waitKey(0)
#except Exception as e:
else:
    print("ERROR:FIND NOT IMAGE!")