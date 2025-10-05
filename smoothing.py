#Averaging, Gaussing blur, median blur, bilateral bluring

import cv2 as cv

img=cv.imread('Photos/cats.jpg')
cv.imshow('Cats',img)

Average=cv.blur(img,(3,3))
cv.imshow('Average',Average)

Gauss=cv.GaussianBlur(img,(3,3),0)
# Gauss2=cv.GaussianBlur(img,(3,3),100)
cv.imshow('Gauss',Gauss)
# cv.imshow('Gauss2',Gauss2)

Median=cv.medianBlur(img,3)
cv.imshow('Median',Median)

Bilateral=cv.bilateralFilter(img,10,50,70)
cv.imshow('Bilateral',Bilateral)

cv.waitKey(0)