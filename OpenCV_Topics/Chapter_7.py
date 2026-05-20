import cv2
import numpy as np



def empty(a): pass

img=cv2.imread("OpenCV_Topics/Resources/j..jpg")
res_img=cv2.resize(img,(300,300))
HSV_img=cv2.cvtColor(res_img,cv2.COLOR_BGR2HSV)

cv2.namedWindow('Trackbars')
cv2.resizeWindow("Trackbars",(500,230))

Hue_min=cv2.createTrackbar("HueMin","Trackbars",88,179,empty)
Hue_max=cv2.createTrackbar("HueMax","Trackbars",145,179,empty)
Sat_min=cv2.createTrackbar("SatMin","Trackbars",0,255,empty)
Sat_max=cv2.createTrackbar("SatMax","Trackbars",255,255,empty)
Val_min=cv2.createTrackbar("ValMin","Trackbars",0,255,empty)
Val_max=cv2.createTrackbar("ValMax","Trackbars",194,255,empty)

while True:
    Hue_min=cv2.getTrackbarPos("HueMin","Trackbars")
    Hue_max=cv2.getTrackbarPos("HueMax","Trackbars")
    Sat_min=cv2.getTrackbarPos("SatMin","Trackbars")
    Sat_max=cv2.getTrackbarPos("SatMax","Trackbars")
    Val_min=cv2.getTrackbarPos("ValMin","Trackbars")
    Val_max=cv2.getTrackbarPos("ValMax","Trackbars")
    print(Hue_min,Hue_max,Sat_min,Sat_max,Val_min,Val_max)

    lower_array=np.array([Hue_min,Sat_min,Val_min])
    upper_array=np.array([Hue_max,Sat_max,Val_max])
    mask=cv2.inRange(HSV_img,lower_array,upper_array)

    Result_img=cv2.bitwise_and(res_img,res_img,mask=mask)

    cv2.imshow("Orignal_Image",res_img)
    cv2.imshow("HSV_Image",HSV_img)
    cv2.imshow("Mask_Image",mask)
    cv2.imshow("Result_Image",Result_img)
    
    if cv2.waitKey(1) & 0xFF==ord('a'):
        break

