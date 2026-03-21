import cv2
import numpy as np

data    = np.load("standard_calibration.npz")
K, D    = data["K"], data["D"]

img     = cv2.imread("your_image.jpg")
h, w    = img.shape[:2]

new_K, roi = cv2.getOptimalNewCameraMatrix(K, D, (w, h), alpha=1)
map1, map2  = cv2.initUndistortRectifyMap(
                  K, D, None, new_K, (w, h), cv2.CV_16SC2)

undistorted = cv2.remap(img, map1, map2, cv2.INTER_LINEAR)
cv2.imwrite("undistorted.jpg", undistorted)