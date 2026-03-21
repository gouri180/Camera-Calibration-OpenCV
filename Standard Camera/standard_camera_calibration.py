import cv2
import numpy as np
import glob

CHECKERBOARD = (4, 6)      # confirmed for your board
SQUARE_SIZE  = 0.025       # metres per square — measure yours

objp = np.zeros((CHECKERBOARD[0] * CHECKERBOARD[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:CHECKERBOARD[0], 0:CHECKERBOARD[1]].T.reshape(-1, 2)
objp *= SQUARE_SIZE

obj_points = []
img_points = []
img_size   = None

images = sorted(glob.glob("calib_images/*.jpg"))
print(f"Found {len(images)} images\n")

for fname in images:
    img  = cv2.imread(fname)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img_size = gray.shape[::-1]

    ret, corners = cv2.findChessboardCorners(gray, CHECKERBOARD, None)

    print(f"{fname}  ->  {'DETECTED' if ret else 'NOT FOUND'}")

    if ret:
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
        corners  = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
        obj_points.append(objp)
        img_points.append(corners)

print(f"\nDetected in {len(obj_points)} / {len(images)} images")

if len(obj_points) < 5:
    print("Need at least 5 good images — recapture")
    exit()

ret, K, D, rvecs, tvecs = cv2.calibrateCamera(
    obj_points, img_points, img_size, None, None
)

print(f"\nRMS error : {ret:.4f} px")
print(f"\nCamera matrix K:\n{K}")
print(f"\nDistortion coefficients (k1,k2,p1,p2,k3):\n{D.ravel()}")

np.savez("standard_calibration.npz", K=K, D=D)
print("\nSaved to standard_calibration.npz")