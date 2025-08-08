import mediapipe as mp
import cv2

mp_face = mp.solutions.face_detection
mp_draw = mp.solutions.drawing_utils
#try:
img = cv2.imread("316_px_Lenna.jpg")
rgbImg = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

face_detect = mp_face.FaceDetection(model_selection = 1, min_detection_confidence = 0.5)
results = face_detect.process(rgbImg)
print(results.detections)

if results.detections is None:
    print("ERROR:FIND NOT IMAGE!")
else:   
    for detection in results.detections:
        print(detection)
        mp_draw.draw_detection(img,detection)
        print(detection.location_data.relative_bounding_box.width)
        print(detection.location_data.relative_bounding_box.height)
        print(detection.location_data.relative_bounding_box.xmin)
        print(detection.location_data.relative_bounding_box.ymin)
    cv2.imshow("result", img)
    cv2.waitKey(0)
#except Exception as e:
