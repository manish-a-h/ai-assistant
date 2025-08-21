from __future__ import annotations

from typing import List, Tuple

import numpy as np
from ultralytics import YOLO

from src.config import YOLO_MODEL_NAME, DETECTION_CONFIDENCE_THRESHOLD


class Detection:
	def __init__(self, label: str, confidence: float, bbox_xyxy: Tuple[int, int, int, int]):
		self.label = label
		self.confidence = confidence
		self.bbox_xyxy = bbox_xyxy  # x1, y1, x2, y2


class YoloV8Detector:
	def __init__(self, model_name: str = YOLO_MODEL_NAME, conf_threshold: float = DETECTION_CONFIDENCE_THRESHOLD):
		self.model = YOLO(model_name)
		self.conf_threshold = conf_threshold

	def infer(self, frame_bgr: np.ndarray) -> List[Detection]:
		results = self.model.predict(source=frame_bgr, verbose=False, conf=self.conf_threshold)[0]
		detections: List[Detection] = []
		if results.boxes is None or len(results.boxes) == 0:
			return detections
		for box in results.boxes:
			x1, y1, x2, y2 = box.xyxy[0].tolist()
			conf = float(box.conf[0])
			cls_idx = int(box.cls[0])
			label = results.names.get(cls_idx, str(cls_idx)).lower()
			detections.append(
				Detection(label=label, confidence=conf, bbox_xyxy=(int(x1), int(y1), int(x2), int(y2)))
			)
		return detections
