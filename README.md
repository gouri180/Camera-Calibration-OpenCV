# Camera Calibration using OpenCV

A Python-based camera calibration pipeline using OpenCV.  
Supports **Fisheye/Wide-angle cameras** and **Standard cameras** .  
Includes image capture, corner detection, calibration, undistortion, and saved calibration results.

---

## What is Camera Calibration?

Camera calibration is the process of estimating a camera's internal parameters so you can:

- Remove lens distortion from images
- Accurately map 3D world points to 2D image coordinates
- Perform 3D reconstruction, AR overlays, stereo vision, and robot perception

Every camera lens introduces some distortion. Calibration measures that distortion mathematically so it can be corrected in software.

### Camera Matrix (K)
```
K = [ fx   0   cx ]
    [  0  fy   cy ]
    [  0   0    1 ]
```

| Parameter | Meaning |
|---|---|
| fx, fy | Focal lengths in pixels |
| cx, cy | Optical centre of the image (principal point) |

### Distortion Coefficients (D)

| Camera Type | Coefficients |
|---|---|
| Standard | k1, k2, p1, p2, k3 — radial + tangential distortion |
| Fisheye | k1, k2, k3, k4 — uses `cv2.fisheye` model |

---

## Project Structure
```
camera-calibration/
│
├── Fisheye Camera/                        # Fisheye camera pipeline
│   ├── calib_images/               # Chessboard images (captured by me — replace with yours)
│   │   ├── image_000.jpg
│   │   ├── image_001.jpg
│   │   └── ...
│   ├── img_capture.py              # Capture images from USB fisheye camera
│   ├── calibration.py              # Run fisheye calibration
│   ├── undistort.py                # Undistort images using saved result
│   └── fisheye_calibration.npz    # Saved calibration result (K and D matrices)
│
├── standard/                       # Standard camera pipeline (coming soon)
│   ├── calib_images/
│   ├── img_capture.py
│   ├── calibration.py
│   ├── undistort.py
│   └── standard_calibration.npz
│
└── README.md
```

> **Note:** The `calib_images/` folders contain images captured by me using my specific camera.  
> If you are using a different camera, **delete these images and capture your own** using `img_capture.py`.  
> Similarly, the `.npz` calibration files are specific to my camera — you must run `calibration.py` to generate your own.

---

## Calibration Results (My Camera)

> These results are from my fisheye USB camera. Your values will differ.

| Parameter | Value |
|---|---|
| Camera type | Fisheye / Wide-angle USB |
| Capture resolution | 1920 × 1080 |
| Chessboard size | 5 × 8 inner corners |
| Images used | 45 / 45 |
| **RMS reprojection error** | **0.3698 px ✅** |
| fx | 545.85 px |
| fy | 545.72 px |
| cx | 642.41 px |
| cy | 499.42 px |
| k1, k2, k3, k4 | 0.0656, -0.0805, 0.0082, 0.2719 |

---

## Requirements
```bash
pip install opencv-python numpy
```

---

## How to Use

### 1. Clone the repo
```bash
git clone https://github.com/your-username/camera-calibration.git
cd camera-calibration
```

---

### 2. Fisheye Camera

#### Step 1 — Capture your own images
```bash
cd fisheye
python img_capture.py
```

- Press **C** to save a frame when the board is detected
- Press **Q** to quit
- Capture **20–45 images** at varied angles
- Images are saved to `fisheye/calib_images/`

> Delete the existing images in `calib_images/` before capturing your own.

#### Step 2 — Run calibration
```bash
python calibration.py
```

- Detects corners in all images
- Prints RMS error and camera matrix
- Saves result to `fisheye_calibration.npz`

> Delete the existing `fisheye_calibration.npz` and generate your own by running this script.

#### Step 3 — Undistort an image
```bash
python undistort.py
```

Loads your saved `.npz` and undistorts any image from the same camera.

---

### 3. Standard Camera *(coming soon)*
```bash
cd standard
python img_capture.py
python calibration.py
python undistort.py
```

---

## Chessboard Tips

- Count **inner corners**, not squares — a 6×9 square board = **(5, 8)** inner corners
- Print and tape flat on a **rigid surface** (hardcover book or cardboard)
- Capture at **varied angles** — tilt left, right, up, down, slight rotation
- Keep the **full board visible** in every image — no edges cut off
- Avoid **motion blur** — hold still at the moment of capture
- For fisheye cameras, keep the board **near the centre** of the frame

---

## Reprojection Error Guide

| RMS Error | Quality |
|---|---|
| < 0.5 px | ✅ Excellent |
| 0.5 – 1.0 px | ✅ Good |
| 1.0 – 1.5 px | ⚠️ Acceptable |
| > 1.5 px | ❌ Poor — recapture images |

---

## Common Errors

**`nimages > 0` assertion failed**  
→ No corners detected. Check `CHECKERBOARD` size or image quality.

**`NameError: name 'gray' is not defined`**  
→ Zero detections. Verify board size and lighting.

**MSMF error on Windows (USB camera)**  
→ Use DirectShow backend:
```python
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
```

**All images NOT FOUND**  
→ Fisheye cameras need these flags:
```python
cv2.CALIB_CB_ADAPTIVE_THRESH + cv2.CALIB_CB_NORMALIZE_IMAGE
```

---

## References

- [OpenCV Fisheye Calibration Docs](https://docs.opencv.org/4.x/db/d58/group__calib3d__fisheye.html)
- [OpenCV Camera Calibration Tutorial](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html)

---

## License

MIT License — free to use and modify.
