#bitwise and, bitwise or, bitwise xor, bitwise NOT

import cv2 as cv
import numpy as np

blank=np.zeros((500,500),dtype='uint8')
# cv.imshow('Blank',blank)

rectangle= cv.rectangle(blank.copy(),(20,20),(480,480),255,-1)
circle=cv.circle(blank.copy(),(250,250),250,255,-1)

cv.imshow('Rectangle',rectangle)
cv.imshow('Circle',circle)

#Bitwise_And
bitwise_and=cv.bitwise_and(circle,rectangle)
cv.imshow('Bitwise_and',bitwise_and)

#Bitwise_OR
bitwise_or=cv.bitwise_or(circle,rectangle)
cv.imshow('Bitwise_or',bitwise_or)

#Bitwise_Xor
bitwise_xor=cv.bitwise_xor(circle,rectangle)
cv.imshow('Bitwise_xor',bitwise_xor)

#Bitwise_NOT
bitwise_not=cv.bitwise_not(circle,rectangle)
cv.imshow('Bitwise_NOT',bitwise_not)

cv.waitKey(0)