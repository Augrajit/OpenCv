#Lapalcian, sobel

import cv2 as cv
import numpy as np

img=cv.imread('Photos/cats.jpg')
# img=cv.resize(img,(1000,700))
# cv.imshow('store',img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

canny=cv.Canny(gray,100,70)
cv.imshow('Canny',canny)

#Laplacian 
lap=cv.Laplacian(gray,cv.CV_64F)
lap=np.uint8(np.absolute(lap))
cv.imshow('Laplacian',lap)

#Sobel
sobelx=cv.Sobel(gray,cv.CV_64F,1,0)
sobely=cv.Sobel(gray,cv.CV_64F,0,1)
cv.imshow('Sobelx',sobelx)
cv.imshow('Sobely',sobely)
sobel_combined=cv.bitwise_or(sobelx,sobely)
cv.imshow('Combined', sobel_combined)

cv.waitKey(0)
cv.destroyAllWindows()