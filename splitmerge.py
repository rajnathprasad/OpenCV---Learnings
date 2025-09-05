import cv2 as cv
import numpy as np

img = cv.imread("media/images/im2.jpg")
cv.imshow("Original Image", img)

blank = np.zeros(img.shape[:2],dtype="uint8")

b,g,r = cv.split(img)

blue = cv.merge([b,blank, blank])
green = cv.merge([blank, g, blank])
red = cv.merge([blank, blank, r])

cv.imshow("Blue",blue)
cv.imshow("green",green)
cv.imshow("red",red)

# cv.imshow("Blue",b)
# cv.imshow("Green",g)
# cv.imshow("Red",r)

# merged = cv.merge([b,g,r])
# cv.imshow("Merged Image",merged)

cv.waitKey(0)