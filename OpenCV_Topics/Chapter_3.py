import cv2

img=cv2.imread('Resources/j..jpg')
res_img=cv2.resize(img,(500,400))
img_Cropped=res_img[0:200,0:300]
cv2.imshow('Resize_Image',res_img)
cv2.imshow('Cropped_Image',img_Cropped)
print(res_img.shape)
print(img_Cropped.shape)
cv2.waitKey(0)