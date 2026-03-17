# BlinkMonitor 👁️

A 100% local, AI-powered CLI tool that monitors your blinking habits and sends auditory reminders to help reduce eye strain (Computer Vision Syndrome).

## Features
- **Real-time Blink Tracking:** Uses MediaPipe Face Mesh to detect blinks via Eye Aspect Ratio (EAR).
- **Auditory Reminders:** A "beep" alert triggers if you haven't blinked for a set period (default 10s).
- **Session Summaries:** Provides Total Blinks, Session Time, and Blinks Per Minute (BPM).
- **Privacy First:** All AI processing happens locally on your machine. No camera data is saved or transmitted.
- **Cross-Platform:** Works on Windows, macOS, and Linux.
- **CLI Dashboard:** Real-time stats directly in your terminal.

## Installation

### 1. Clone or Download
Ensure you have all the project files in a directory.

### 2. Install Dependencies

#### Using uv (Recommended)
```bash
uv venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

uv pip install -r requirements.txt
```

#### Using pip
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

## Usage

### Using uv
```bash
uv run app.py
```

### Using Python directly
```bash
python app.py
```

1.  **Calibration:** Look at the camera naturally for about 5 seconds. The app will establish your "open eye" baseline.
2.  **Monitoring:** The session starts automatically for 60 seconds.
3.  **Reminders:** If you stare at the screen for more than 10 seconds without blinking, you will hear a beep.
4.  **Quit:** Press `q` while focused on the camera preview window or `Ctrl+C` in the terminal.

## Configuration
You can adjust the following variables at the top of the `main()` function in `app.py`:
- `SESSION_DURATION`: Length of the monitoring session (seconds).
- `NO_BLINK_THRESHOLD`: Time allowed between blinks before a reminder (seconds).
- `BLINK_RATIO_THRESHOLD`: Sensitivity of blink detection (default 0.75).

## How it Works
The app calculates the **Eye Aspect Ratio (EAR)**:
- When eyes are open, the EAR is relatively constant.
- When a blink occurs, the EAR drops rapidly toward zero.
- The app compares your current EAR against your calibrated baseline to count blinks accurately regardless of eye shape or distance from the camera.

## Requirements
- Python 3.9+
- Webcam
- Speakers/Headphones (for reminders)
