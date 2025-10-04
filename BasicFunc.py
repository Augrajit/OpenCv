import cv2 as cv

img=cv.imread('Photos/dog.jpg')
cv.imshow('Dog',img)

#Converting to grayscale

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
#cv.imshow('Gray',gray)


#Blur

blur=cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow('Blur',blur)

#Edge casecade
canny=cv.Canny(blur,125,200)
cv.imshow('Canny ',canny)

#Dilating the image // Thickens the white line around canny images

dialated= cv.dilate(canny, (3,3), iterations=3)
cv.imshow('Dialated',dialated)

#Eroded the image // Thines the white line around the canny images

eroded=cv.erode(dialated,(1,1),iterations=3) #Iterations = “how many times you apply the operation.”
cv.imshow('Eroded',eroded)

#Resize 
resize=cv.resize(img, (500,500),interpolation=cv.INTER_CUBIC)
cv.imshow('Resized',resize)

#Cropped

cropped= img[50:200, 200:400]
cv.imshow('Cropped',cropped)


cv.waitKey(0)