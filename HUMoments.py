import cv2 as cv
img = cv.imread("D:\Documents\IE5740\Labs\Lab4\python code\image1.png")
img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
huMoments=cv.HuMoments(cv.moments(img)).flatten()
print(huMoments)