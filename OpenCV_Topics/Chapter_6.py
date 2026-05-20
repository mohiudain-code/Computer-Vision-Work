import cv2
import numpy as np

img=cv2.imread('Resources/j..jpg')
res_img=cv2.resize(img,(300,300))

HSV_img=cv2.cvtColor(res_img,cv2.COLOR_BGR2HSV)

cv2.namedWindow("Trackbars")
cv2.resizeWindow("Trackbars",640,240)

def empty(a):
    pass

cv2.createTrackbar("Huemin","Trackbars",79,179,empty)
cv2.createTrackbar("Huemax","Trackbars",179,179,empty)
cv2.createTrackbar("Satmin","Trackbars",0,255,empty)
cv2.createTrackbar("Satmax","Trackbars",219,255,empty)
cv2.createTrackbar("Valmin","Trackbars",38,255,empty)
cv2.createTrackbar("Valmax","Trackbars",255,255,empty)
while True:
    hue_min=cv2.getTrackbarPos("Huemin","Trackbars")
    hue_max=cv2.getTrackbarPos("Huemax","Trackbars")
    sat_min=cv2.getTrackbarPos("Satmin","Trackbars")
    sat_max=cv2.getTrackbarPos("Satmax","Trackbars")
    val_min=cv2.getTrackbarPos("Valmin","Trackbars")
    val_max=cv2.getTrackbarPos("Valmax","Trackbars")
    print(hue_min,hue_max,sat_min,sat_max,val_min,val_max)

    lower=np.array([hue_min,sat_min,val_min])
    upper=np.array([hue_max,sat_max,val_max])

    mask=cv2.inRange(HSV_img,lower,upper)
    Result_img=cv2.bitwise_and(res_img,res_img,mask=mask)

    cv2.imshow("Orignal_img",res_img)
    cv2.imshow("HSV_img",HSV_img)
    cv2.imshow("Mask", mask)
    cv2.imshow("Color_Detected", Result_img)

    if cv2.waitKey(1) & 0xFF==ord('q'):
        break