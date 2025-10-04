import cv2 as cv
import matplotlib.pyplot as plt 

img=cv.imread('Photos/city.jpg')
img=cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)
cv.imshow('City',img)



# #BGR to Grayscale
# gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
# cv.imshow('Gray',gray)

# #BGR to HSV
# hsv=cv.cvtColor(img,cv.COLOR_BGR2HSV)
# cv.imshow('hsv',hsv)

# #BGR to LAB
# lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
# cv.imshow('lab',lab)

#BGR to RGB

rgb=cv.cvtColor(img,cv.COLOR_BGR2RGB)
cv.imshow('rgb',rgb)
plt.imshow(rgb) #The matplot basically converts the bgr image to rgb image, so we have to first convert the bgr image to rgb image and then we get the actual image in the matplotlib
plt.show()

cv.waitKey(0)

#Note: we cannot convert a gray image directly to lab/hsv, first we have to convert it to bgr and then to any other format 