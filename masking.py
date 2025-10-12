#masking 

import cv2 as cv
import numpy as np 

img=cv.imread('Photos/cats.jpg')
cv.imshow('Cats',img)

blank=np.zeros(img.shape[:2],dtype='uint8')
# cv.imshow('Blanked image',blank)

circle=cv.circle(blank.copy(),(img.shape[1]//2,img.shape[0]//2),70,255,-1)
cv.imshow('circle',circle)

masked=cv.bitwise_and(img,circle,mask=circle)
cv.imshow('Masked image',masked)

cv.waitKey(0)