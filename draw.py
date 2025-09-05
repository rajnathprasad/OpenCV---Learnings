import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3), dtype="uint8")
# cv.imshow("Blank",blank)
# im = cv.imread("media/images/im2.jpg")
# cv.imshow("random image",im)

#1. colour the image
# blank[225:275,225:275] = 0,0,255
# cv.imshow("Red",blank)

#2. Draw a rectangle
# cv.rectangle(blank,(0,0),(250,500),(0,255,0), thickness = 2)
# cv.imshow("random image",blank)

#3. Draw a cricle
# cv.circle(blank, (blank.shape[1]//2,blank.shape[0]//2),40, (0,0,255), thickness = 3)
# cv.imshow("circle",blank)

#4. Draw a line
# cv.line(blank,(0,0), (blank.shape[1]//2,blank.shape[0]//2), (0,0,255), thickness = 3)
# cv.imshow("line",blank)

#5. Write Text
cv.putText(blank,"Hello",(210,255),cv.FONT_HERSHEY_SCRIPT_COMPLEX,1.0,(255,255,255),2)
cv.imshow("text",blank)



cv.waitKey(0)