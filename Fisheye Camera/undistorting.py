import cv2
import numpy as np

# Load saved calibration
data = np.load("fisheye_calibration.npz")
K = data["K"]
D = data["D"]

img = cv2.imread(r"E:\IHUB\Ai_ML\Code\Computer Vision\Code\Camera Calibration\calib_images\Wide Camera\image_029.jpg")
h, w = img.shape[:2]

# Build undistortion maps (do this once, reuse for all images)
new_K = cv2.fisheye.estimateNewCameraMatrixForUndistortRectify(
    K, D, (w, h), np.eye(3), balance=0.5)  # balance: 0=crop, 1=keep all

map1, map2 = cv2.fisheye.initUndistortRectifyMap(
    K, D, np.eye(3), new_K, (w, h), cv2.CV_16SC2)

undistorted = cv2.remap(img, map1, map2,
    cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)

cv2.imwrite("undistorted_29.jpg", undistorted)