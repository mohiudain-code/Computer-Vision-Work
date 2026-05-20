import cv2
import numpy as np
img=cv2.imread('Resources/j..jpg')
res_img=cv2.resize(img,(300,300))
h_img=np.hstack((res_img,res_img))
v_img=np.vstack((h_img,h_img))
cv2.imshow('Horizontal',h_img)
cv2.imshow('Vertial',v_img)
cv2.waitKey(0)