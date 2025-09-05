import cv2 as cv
import numpy as np


def translate(img,x,y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)
    # -x = left
    # -y = up
    # x = right
    # y = down

def rotate(img, angle, rotPoint = None):
    (height,width) = img.shape[:2]
    if rotPoint is None:
        rotPoint = (width//2,height//2)
    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimensions = (width,height)
    return cv.warpAffine(img, rotMat, dimensions)


img = cv.imread("media/images/im2.jpg")

# translated = translate(img,100,100)
# cv.imshow("Translated",translated)

# rotated = rotate(img, 45)
# cv.imshow("Rotated",rotated)

# resized = cv.resize(img,(500,500),interpolation = cv.INTER_CUBIC)
# cv.imshow("Resized",resized)

# flipped = cv.flip(img,0)
# cv.imshow("Flipper",flipped)

# cropped = img[200:400,300:400]
# cv.imshow("Cropped",cropped)

cv.waitKey(0)