<p align="center">
  <img src="data/assets/logo.png" alt="VisionTrack AI Logo" width="260" />
</p># VisionTrack AI

Real-time object detection and tracking system built with **Python**, **OpenCV**, and **Ultralytics YOLOv8**.

## Overview

**VisionTrack AI** reads frames from a video file or live webcam feed, detects objects with bounding boxes and confidence scores, and assigns persistent tracking IDs so moving objects stay tracked across frames in real time.

## Features

- Real-time multi-object detection using pre-trained **YOLOv8** (`yolov8n.pt`)
- Persistent tracking IDs across consecutive frames (`persist=True`)
- Supports both local video files (`.mp4`, `.avi`) and live webcam input
- Live annotated output in an OpenCV display window

## Tech Stack

- **Language:** Python
- **Video Processing & Display:** OpenCV (`opencv-python`)
- **Detection & Tracking:** Ultralytics YOLOv8 (built-in ByteTrack / BoT-SORT)

## Project Structure

```text
VisionTrack-AI/
├── data/              # Input test videos (e.g., sample.mp4)
├── outputs/           # Optional processed videos or recordings
├── main.py            # Main detection and tracking script
├── requirements.txt   # Required Python packages
├── .gitignore         # Excludes cache, model weights, and media files
└── README.md          # Project documentation
```

## Setup & Installation

1. Clone the repository:

```bash
git clone [https://github.com/](https://github.com/)<eshajameellag550-lag>/VisionTrack-AI.git
cd VisionTrack-AI
```

2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

1. Place a test video inside the `data/` folder (for example, `data/sample.mp4`).
2. Update the `source` variable in `main.py`:
   - Video file: `source = "data/sample.mp4"`
   - Webcam: `source = 0`
3. Run the script:

```bash
python main.py
```

4. Press **`q`** to close the OpenCV display window.

## Notes

- Pre-trained model weights (`yolov8n.pt`) download automatically on the first run and are excluded from version control via `.gitignore`.
- Media files in `data/` and `outputs/` are ignored by default to keep the repository lightweight.

## Author

**Esha Jameel**