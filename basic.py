import cv2 as cv
import numpy as np
img=cv.imread("media/images/im2.jpg")

#grayscaling an image
# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# cv.imshow("Gray", gray)

#blurring an image
# blur = cv.GaussianBlur(img,(7,7),cv.BORDER_DEFAULT)
# cv.imshow("Blur",blur)

#edge detection
# edge = cv.Canny(img, 125,175)
# cv.imshow("Edge", edge)

#edge detection less
# blur = cv.GaussianBlur(img,(7,7),cv.BORDER_DEFAULT)
# edge = cv.Canny(blur, 125,175)
# cv.imshow("Edge", edge)

#dilating an image
# edge = cv.Canny(img, 125,175)
# dilated = cv.dilate(edge,(7,7), iterations=3)
# cv.imshow("Dilated",dilated)

#eroding an image
# edge = cv.Canny(img, 125,175)
# dilated = cv.dilate(edge,(7,7), iterations=3)
# eroded = cv.erode(dilated,(3,3), iterations = 1)
# cv.imshow("Eroder",eroded)

#Resizing an image
# resized = cv.resize(img, (500,500), interpolation = cv.INTER_CUBIC)
# cv.imshow("Resized",resized)

#Cropping an image
cropped = img[50:200,200:400]
cv.imshow("Cropped",cropped)

cv.waitKey(0)