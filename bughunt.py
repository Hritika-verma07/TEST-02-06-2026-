# vehicle_count = 15
# green_time = 10 + vehiclecount * 2
# print('Green time:', green_time)

vehicle_count = 15 
green_time = 10 + vehicle_count * 2 
print('Green time:', green_time)

# signal_state = 'GREEN'
# if signal_state = 'GREEN': 
#        print('Gaadiyaan chal sakti hain!')
#        else:    print('Ruko!')

signal_state = 'GREEN' 
if signal_state == 'GREEN': 
       print('Gaadiyaan chal sakti hain!')
else:   
       print('Ruko!')

    #    lanes = ['North', 'South', 'East', 'West']
    #    for lane in lanes 
    #    print('Lane:', lane)

lanes = ['North', 'South', 'East', 'West']
for lane in lanes:
    print('Lane:', lane)

        #    import cv2
        #    img = cv2.imread('traffic.jpg')
        #    cv2.imshow('Traffic', img)
        #    cv2.destroyAllWindows()

import cv2
img = cv2.imread('download.jpg')
if img is  None:
   print('Image not found!')
else:
  cv2.imshow('download', img)
  cv2.waitKey(0) 
  cv2.destroyAllWindows()

# from ultralytics import YOLO
# import cv2
# model = YOLO('yolov8n.pt') 
# img   = cv2.imread('download.jpg')
# results = model(img)

from ultralytics import YOLO
import cv2

model = YOLO('yolov8n.pt')

img = cv2.imread('download.jpg')
results = model(img)

annotated = results[0].plot()

cv2.imshow("YOLO Detection", annotated)
cv2.waitKey(0)
cv2.destroyAllWindows()