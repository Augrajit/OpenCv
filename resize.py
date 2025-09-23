import cv2 as cv 

img=cv.imread('Photos/cat.jpg')
# cv.imshow('Cat',img)

def rescaleFrame(frame, scale=0.75):#.75 is a default value
     #works for recorded and live videos and photos
    width= int(frame.shape[1]* scale) #0 means height, 1 means width and 2 means color channel
    height= int(frame.shape[0]*scale)

    dimensions= (width,height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)


def changeRes(width, height):
    #Only for live videos
    capture.set(3,width)
    capture.set(4,height)


img_resized=rescaleFrame(img,scale=.2)
cv.imshow('cat resized',img_resized)
capture=cv.VideoCapture('videos/video.mp4',)

while True:
    isTrue,frame=capture.read()

    frame_resized=rescaleFrame(frame,scale=.2)

    #cv.imshow('video',frame)
    #cv.imshow('Video resized',frame_resized)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break
capture.release
cv.destroyAllWindows()