# Invisibility Cloak using OpenCV

A real-time invisibility cloak effect built using Python and OpenCV. The project uses HSV colour segmentation, morphological image processing and background replacement to make a specific coloured object (red cloak) appear invisible through a webcam.

## Overview

The project recreates the classic invisibility cloak effect using computer vision.

It captures an empty background frame and continuously processes live webcam footage. When the red cloak is detected, the corresponding region is replaced with pixels from the previously captured background, creating the illusion of invisibility.

## Features

- Real-time webcam processing
- HSV-based red colour detection
- Binary mask generation using colour thresholding
- Morphological operations for noise reduction
- Gaussian blurring for smoother mask boundaries
- Alpha blending for background replacement

## Tech Stack

- **Python** – Main programming language
- **OpenCV** – Image processing and webcam access
- **NumPy** – Array operations and pixel manipulation

## Project Structure

```text
invisibility-cloak/
│
├── main.py
├── background.py
├── cloak_detection.py
├── mask_processing.py
├── invisibility.py
│
├── requirements.txt
├── README.md
└── background.jpg
```

## How It Works

The project follows a modular computer vision pipeline.

### 1. Background Capture
- Captures a clean frame from the webcam before the cloak is introduced.
- Stores the frame as a reference background.
- Requires a stationary camera.

### 2. Cloak Detection
- Converts the live webcam frame from BGR to HSV colour space.
- Defines HSV thresholds for detecting red.
- Uses `cv2.inRange()` to generate binary masks.
- Combines two red hue ranges to account for red's position at both ends of the HSV hue spectrum.

### 3. Mask Processing
- Uses morphological opening to remove small white noise.
- Uses morphological closing to fill small black holes.
- Applies Gaussian blur to smooth mask boundaries.
- Uses thresholding to generate a clean binary mask.

### 4. Background Replacement
- Combines the captured background, live webcam frame and processed mask.
- Uses alpha blending to replace detected cloak pixels with the corresponding background pixels.
- Displays the resulting invisibility effect in real time.

## Installation

### Prerequisites

- Python 3.x
- Webcam
- Red-coloured cloth

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/invisibility-cloak.git
cd invisibility-cloak
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python main.py
```

## Usage

1. Position your webcam in a fixed location.
2. Ensure the camera captures the empty background.
3. Allow the program to capture the background frame.
4. Introduce the red cloth into the camera's view.
5. Observe the real-time invisibility effect.
6. Press `Q` to exit.

## Requirements

The project requires the following Python libraries:

```text
opencv-python
numpy
```

## Limitations

- Requires a stationary camera.
- Background must be captured before introducing the cloak.
- Lighting conditions should remain relatively consistent.
- Other objects with similar red colour values may also be detected.
- Detection accuracy depends on HSV thresholds and mask quality.

## Future Improvements

- Adaptive colour thresholding for different lighting conditions.
- Improved edge refinement and blending.
- Support for additional cloak colours.
- More robust segmentation techniques.
- Performance optimisation for real-time processing.

## Learning Outcomes

Through this project, I explored:
- HSV colour spaces and colour segmentation.
- Binary masks and thresholding.
- Morphological image processing.
- Gaussian filtering.
- NumPy broadcasting and alpha blending.
- Real-time image processing using OpenCV.

---

**Built with Python, OpenCV and NumPy.**
