import cv2
import numpy as np
import glob

CHECKERBOARD = (5, 8) #Change according to your cheker board
SQUARE_SIZE  = 0.025

calibration_flags = (
    cv2.fisheye.CALIB_RECOMPUTE_EXTRINSIC +
    cv2.fisheye.CALIB_CHECK_COND +
    cv2.fisheye.CALIB_FIX_SKEW
)

objp = np.zeros((CHECKERBOARD[0] * CHECKERBOARD[1], 1, 3), np.float64)
objp[:, 0, :2] = np.mgrid[0:CHECKERBOARD[0], 0:CHECKERBOARD[1]].T.reshape(-1, 2)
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

    ret, corners = cv2.findChessboardCorners(
        gray, CHECKERBOARD,
        cv2.CALIB_CB_ADAPTIVE_THRESH + cv2.CALIB_CB_NORMALIZE_IMAGE
    )

    print(f"{fname}  ->  {'DETECTED' if ret else 'NOT FOUND'}")

    if ret:
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
        corners  = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
        obj_points.append(objp)
        img_points.append(corners)

print(f"\nDetected in {len(obj_points)} / {len(images)} images")

if len(obj_points) < 5:
    print("Need at least 5 good images")
    exit()

K     = np.zeros((3, 3))
D     = np.zeros((4, 1))
rvecs = [np.zeros((1, 1, 3), dtype=np.float64) for _ in obj_points]
tvecs = [np.zeros((1, 1, 3), dtype=np.float64) for _ in obj_points]

rms, K, D, rvecs, tvecs = cv2.fisheye.calibrate(
    obj_points, img_points, img_size,
    K, D, rvecs, tvecs,
    calibration_flags,
    (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 1e-6)
)

print(f"\nRMS error: {rms:.4f} px")
print(f"\nCamera matrix K:\n{K}")
print(f"\nDistortion coefficients (k1,k2,k3,k4):\n{D.ravel()}")

np.savez("fisheye_calibration.npz", K=K, D=D)
print("\nSaved to fisheye_calibration.npz")