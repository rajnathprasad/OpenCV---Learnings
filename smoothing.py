import cv2 as cv
img = cv.imread("media/images/im2.jpg")
cv.imshow("Original",img)

#Averaging
# average = cv.blur(img,(3,3))
# cv.imshow("Average",average)

#Gaussian
# gauss = cv.GaussianBlur(img,(3,3),0)
# cv.imshow("Gaussian",gauss)

#Median
# median = cv.medianBlur(img,3)
# cv.imshow("Median", median)

#bilateral
bilateral = cv.bilateralFilter(img, 5, 15, 15 )
cv.imshow("Bilateral",bilateral)

cv.waitKey(0)