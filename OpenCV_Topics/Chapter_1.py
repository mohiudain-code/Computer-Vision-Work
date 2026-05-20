import cv2
# print("Package Imported")

# Structure 1 -> Images,Videos,WebCam

# img=cv2.imread('Resources/j..jpg')
# res_img=cv2.resize(img,(500,500))
# cv2.imshow('Output',res_img)
# cv2.waitKey(0)

# Webcam,Videos ma url dy gy
video=cv2.VideoCapture(0)
video.set(2,1280)
video.set(3,720)
# video.set(10,100)

while True:
    success,cap=video.read()
    cv2.imshow('Output',cap)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
print(success)