import cv2
import numpy as np

img=cv2.imread('Resources/j..jpg')
res_img=cv2.resize(img,(500,500))
img_gray=cv2.cvtColor(res_img,cv2.COLOR_BGR2GRAY)
img_Blur=cv2.GaussianBlur(img_gray,(5,5),0)
img_canny=cv2.Canny(img_gray,100,100)
kernel=np.ones((5,5),np.uint8)
img_dilate=cv2.dilate(img_canny,kernel,iterations=1)
img_erode = cv2.erode(img_dilate, kernel, iterations=1)

# cv2.imshow('GrayImage',img_gray)
# cv2.imshow('BlurImage',img_Blur)
cv2.imshow('EdgeImage',img_canny)
cv2.imshow('DilateImage',img_dilate)
cv2.imshow("ErodeImage",img_erode)
cv2.waitKey(0)