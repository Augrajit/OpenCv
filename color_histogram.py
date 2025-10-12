import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt 

img=cv.imread('Photos/cats.jpg')
cv.imshow('cat',img)
blank=np.zeros(img.shape[:2],dtype='uint8')



mask=cv.circle(blank.copy(),(img.shape[1]//2,img.shape[0]//2),75,255,-1)
# cv.imshow('circle',circle)


masked=cv.bitwise_and(img,img,mask=mask)
cv.imshow('Mask',masked)
gray=cv.cvtColor(masked,cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)


# gray_hist=cv.calcHist([gray],[0],gray,[256],[0,256])


plt.figure()
plt.title('Color Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')

colors=('b','g','r')
for i, col in enumerate(colors):
    hist = cv.calcHist([img], [i], mask, [256], [0,256])
    plt.plot(hist, color=col)
    plt.xlim([0,256])

plt.show()


cv.waitKey(0)