import cv2 as cv
import numpy as np

blank=np.zeros((500,500,3), dtype='uint8')
# cv.imshow('Blank',blank)

#1.paint the image in a certain colour

# blank[200:300, 300:400] = 0,255,0 #: --> references all the pixels
# cv.imshow('Green',blank)

#2. Draw a rectangle
cv.rectangle(blank,(100,100),(250,250),(0,250,0),thickness =-1)
cv.imshow('Tectangle',blank)

#Another process
cv.rectangle(blank, (0,0), (blank.shape[1]//2, blank.shape[0]//2), (0,200,0), thickness=-1)
cv.imshow('Rectangle',blank)

#3. Draw a circle
cv.circle(blank, (blank.shape[1]//2, blank.shape[0]//2), 40, (0,0,255), thickness=-1)
cv.imshow('Circle',blank)


#4. Draw a line
cv.line(blank,(0,0),(blank.shape[1]//2, blank.shape[0]//2),(255,255,255),thickness=3)
# cv.imshow('Line',blank)

#Write text 

cv.putText(blank,'Hello',(255,255), cv.FONT_HERSHEY_TRIPLEX, 1.0,(255,0,255),thickness=3)
cv.imshow('Blank',blank)
cv.waitKey(0)


