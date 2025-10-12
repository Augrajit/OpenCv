import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt 

img=cv.imread('Photos/cats.jpg')
cv.imshow('Goup',img)
blank=np.zeros(img.shape[:2],dtype='uint8')



circle=cv.circle(blank.copy(),(img.shape[1]//2,img.shape[0]//2),75,255,-1)
cv.imshow('circle',circle)


mask=cv.bitwise_and(img,img,mask=circle)
cv.imshow('Mask',mask)
gray=cv.cvtColor(mask,cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)


gray_hist=cv.calcHist([gray],[0],gray,[256],[0,256])

plt.figure()
plt.title('Grayscale Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
plt.plot(gray_hist)
plt.xlim([0,256])
plt.show()


cv.waitKey(0)
