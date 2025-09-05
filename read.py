import cv2 as cv

def rescaleFrame(frame,scale=0.75):
    width = int(frame.shape[1]*scale)
    height = int(frame.shape[0]*scale)
    dimensions = (width,height)
    return cv.resize(frame, dimensions, interpolation = cv.INTER_AREA)

def changeRes(width,height):
    capture.set(3,width)
    capture.set(4,height)

#reading an image
# im = cv.imread("media/images/im2.jpg")
# cv.imshow("random image",im)
# cv.waitKey(0)

#reading a video
capture = cv.VideoCapture("media/videos/vid2.mp4")
while(True):
    isTrue,frame = capture.read()
    frame_resized = rescaleFrame(frame, scale = 1)
    # cv.imshow("random video",frame)
    cv.imshow("random video",frame_resized)
    if(cv.waitKey(20) & 0xFF== ord("d")):
        break
capture.release()
cv.destroyAllWindows()
