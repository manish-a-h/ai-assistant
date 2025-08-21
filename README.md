HEAD
# ai-assistant
## AI Navigation and Text-to-Speech Assistive Device

This project uses YOLOv8n object detection, EasyOCR, and a position calculator to continuously monitor a webcam and speak updates only when the scene meaningfully changes. It is designed as an assistive device for visually impaired users.

### Features
- YOLOv8n object detection (Ultralytics)
- EasyOCR text reading at a configurable interval
- Left / Center / Right region calculation for objects and text
- Debounced text-to-speech announcements (Windows-friendly via `pyttsx3`)
- Continuous webcam monitoring with optional on-screen visualization

### Requirements
- Python 3.9+
- Windows recommended (TTS via `pyttsx3`); works on other OS with compatible TTS voices

### Install
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install --upgrade pip wheel setuptools
pip install -r requirements.txt
```

The first run will download the YOLOv8n weights automatically.

### Run
```bash
python -m src.app
```

Press `q` to quit the preview window (if `SHOW_WINDOW` is enabled in `src/config.py`).

### Configuration
Edit `src/config.py` to adjust:
- Camera index
- Confidence thresholds
- OCR interval
- Cooldown between announcements
- Maximum items to speak per region
- Whether to show a window with detections

### Notes
- OCR is run at a lower cadence to save compute.
- Announcements are made only when the summarized scene (objects/text by region) changes and a cooldown has elapsed.
a1ea3bd0 (add files)
