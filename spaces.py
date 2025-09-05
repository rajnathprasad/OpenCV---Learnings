import cv2 as cv
img = cv.imread("media/images/im2.jpg")


#BGR TO GRAYSCALE
# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# cv.imshow("Grayed",gray)

#BGR TO HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow("HSV",hsv)

#BGR TO L*g*b
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
cv.imshow("LAB",lab)

#BGR TO RGB
rgb =cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow("RGB",rgb)

cv.waitKey(0)