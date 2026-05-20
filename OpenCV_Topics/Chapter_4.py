import cv2
import numpy as np
img=np.zeros((512,512,3),np.uint8)

cv2.line(img,(0,0),(300,100),(0,255,0),3)
cv2.rectangle(img,(0,0),(250,350),(255,0,0),2)
cv2.circle(img,(450,150),30,(0,255,255),2)
cv2.putText(img,'Ghulam Mohi u Dain',(350,200),cv2.FONT_HERSHEY_PLAIN,1,(255,255,0),2)
cv2.imshow("BlackImage",img)
cv2.waitKey(0)