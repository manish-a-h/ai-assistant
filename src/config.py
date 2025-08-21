from __future__ import annotations

from typing import Optional, Tuple

# Camera / Display
CAMERA_INDEX: int = 0
FRAME_WIDTH: Optional[int] = None  # e.g., 1280
FRAME_HEIGHT: Optional[int] = None  # e.g., 720
SHOW_WINDOW: bool = True
WINDOW_NAME: str = "AI Assistive Device"

# Detection
YOLO_MODEL_NAME: str = "yolov8n.pt"
DETECTION_CONFIDENCE_THRESHOLD: float = 0.35

# OCR
OCR_ENABLED: bool = True
OCR_LANGUAGES: Tuple[str, ...] = ("en",)
OCR_MIN_CONFIDENCE: float = 0.5
OCR_INTERVAL_SECONDS: float = 3.0

# Position regions
# Objects and text are bucketed by the x-center of their bounding box into L/C/R thirds
LEFT_REGION_MAX: float = 1.0 / 3.0
RIGHT_REGION_MIN: float = 2.0 / 3.0

# Speech / gating
ANNOUNCEMENT_COOLDOWN_SECONDS: float = 5.0
MAX_ITEMS_PER_REGION_SPOKEN: int = 3
SPEAK_TEXT_RESULTS: bool = True

# Misc
DRAW_OVERLAY: bool = True
FONT_SCALE: float = 0.6
FONT_THICKNESS: int = 2

# Labels to ignore from speech (lowercase)
IGNORED_LABELS: set[str] = {
	# Add labels to ignore here, e.g. "cell phone"
}
