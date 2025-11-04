import cv2
import numpy as np

# Load the image and convert to grayscale
image = np.array([
                  [0,0,0,0,0,0,0,0,0,0],
                  [0,0,0,0,1,1,0,0,0,0],
                  [0,0,0,0,1,1,0,0,0,0],
                  [0,0,0,0,1,1,0,0,0,0],
                  [0,0,0,0,1,1,0,0,0,0],
                  [0,0,0,0,1,1,0,0,0,0],
                  [0,0,0,0,1,1,0,0,0,0],
                  [0,0,1,1,1,1,1,1,0,0],
                  [0,0,1,1,1,1,1,1,0,0],
                  [0,0,0,0,0,0,0,0,0,0],
                  ],
                  dtype=np.uint8)
image= image*255
print(image)
moments=cv2.moments(image)
cx=moments['m10']/moments['m00']
cy=moments['m01']/moments['m00']
print(f"cx={cx}")
print(f"cy={cy}")
hu_moments=cv2.HuMoments(moments).flatten()
for i in range(7):
    print(f"Hu Moment {i+1}: {hu_moments[i]}") 