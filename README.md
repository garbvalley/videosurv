# Video Surveillance System

A Python-based motion detection and recording system using OpenCV for real-time video surveillance.

## Features

- **Real-time Motion Detection**: Uses background subtraction algorithm (MOG2) to detect moving objects
- **Automatic Recording**: Starts recording when motion is detected and continues for a configurable duration
- **Timestamp Overlay**: Displays current date and time on the live video feed
- **File Management**: Automatically organizes recordings in a dedicated folder with timestamped filenames
- **Noise Filtering**: Implements morphological operations to reduce false positives
- **Configurable Settings**: Adjustable motion sensitivity, recording duration, and frame rate

## Project Structure

```
videosurv/
├── mian.py          # Main surveillance application
├── deleteold.py     # Utility to clean up old recordings
├── recording/       # Directory for motion-triggered video recordings
├── vidsurv/         # Python virtual environment
├── .gitignore       # Git ignore configuration
└── README.md        # This file
```

## Requirements

- Python 3.10+
- OpenCV (cv2)
- Webcam or USB camera

## Setup

1. **Clone or download this repository**

2. **Activate the virtual environment**:
   ```bash
   source vidsurv/bin/activate
   ```

3. **Install dependencies** (if not already installed):
   ```bash
   pip install opencv-python
   ```

## Usage

### Running the Surveillance System

```bash
python mian.py
```

The system will:
- Open your default camera (webcam)
- Display a live video feed with timestamp overlay
- Automatically detect motion and start recording
- Save recordings to the `recording/` folder with format: `motion_YYYYMMDD_HHMMSS.mp4`

### Controls

- Press `q` in the video window to exit the application

### Configuration

You can modify these settings in `mian.py`:

- `min_contour_area`: Minimum size of moving object to trigger recording (default: 500)
- `recording_duration`: How long to record after motion stops (default: 10 seconds)
- `fps`: Frame rate for recorded videos (default: 20.0)

### Cleaning Old Recordings

Use the cleanup utility to remove old recordings:

```bash
python deleteold.py
```

This will delete recordings older than 1 day (configurable in the script).

## File Naming Convention

Recorded videos are automatically named with the following format:
`motion_YYYYMMDD_HHMMSS.mp4`

Example: `motion_20240617_162318.mp4`

## Notes

- The system creates the `recording/` directory automatically if it doesn't exist
- Motion detection sensitivity can be adjusted by modifying the `min_contour_area` parameter
- The background subtractor needs a few seconds to initialize properly after starting
- Ensure proper lighting for optimal motion detection performance

## Troubleshooting

- **Camera not found**: Make sure your camera is connected and not being used by another application
- **Poor motion detection**: Adjust the `min_contour_area` value or lighting conditions
- **High false positives**: Increase the `min_contour_area` value or improve lighting stability