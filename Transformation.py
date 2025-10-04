import cv2 as cv
import numpy as np
img=cv.imread('Photos/dog.jpg')

cv.imshow('Dog',img)

#Translation (shifting a image left, right, up,down)

def translate(img,x,y):
    transMat=np.float32([[1,0,x],[0,1,y]]) 
    dimensions=(img.shape[1], img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)

#-x ---> left
#-y ---> Up
#x-----> Right
#y ----> Down

translate=translate(img,100,100)
#cv.imshow('Translate',translate)


#Rotation

def rotate(img, angle, rotPoint=None):
    (width,height)=img.shape[:2]

    if rotPoint is None:
        rotPoint= (width//2 , height//2)

    rotMat=cv.getRotationMatrix2D(rotPoint, angle, scale=1.0)
    dimentions=(width,height)

    return cv.warpAffine(img, rotMat, dimentions)

rotated=rotate(img,90) 
cv.imshow('rotated',rotated)

#Resize

resized=cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)
cv.imshow('Resized',resized)

#Flipping
flip= cv.flip(img,0)
cv.imshow('Flip',flip)

#Cropped
cropped = img[200:400, 300:400]
cv.imshow('Cropped',cropped)


cv.waitKey(0)