import cv2 as cv

img=cv.imread('Photos/group 1.jpg')
cv.imshow('Lady',img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('Gray',gray)

haar_casecade=cv.CascadeClassifier('haar_face.xml')
face_dec=haar_casecade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=1)

print(f'{len(face_dec)} faces detected')

for (x,y,w,h) in face_dec:
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),thickness=2)

cv.imshow('Detected faces',img)    

cv.waitKey(0)