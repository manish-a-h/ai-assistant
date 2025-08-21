from __future__ import annotations

import time
from collections import defaultdict
from typing import Dict, List

import cv2
import numpy as np

from src.config import (
	CAMERA_INDEX,
	FRAME_WIDTH,
	FRAME_HEIGHT,
	SHOW_WINDOW,
	WINDOW_NAME,
	DRAW_OVERLAY,
	SPEAK_TEXT_RESULTS,
	OCR_ENABLED,
	OCR_INTERVAL_SECONDS,
)
from src.vision.detector import YoloV8Detector
from src.vision.ocr import EasyOcrReader
from src.processing.position import determine_region
from src.processing.scenario import summarize_scene, ScenarioGate
from src.speech.tts import Speaker
from src.utils.draw import draw_bbox_with_label


def formulate_announcement(summary) -> str:
	parts: List[str] = []
	for region in ("left", "center", "right"):
		objs = summary[region].objects
		txts = summary[region].texts
		region_parts: List[str] = []
		if objs:
			region_parts.append(
				(" ".join(objs))
			)
		if txts and SPEAK_TEXT_RESULTS:
			region_parts.append("text: " + "; ".join(txts))
		if region_parts:
			parts.append(f"{region}: " + ", ".join(region_parts))
	return ". ".join(parts)


def main() -> None:
	cap = cv2.VideoCapture(CAMERA_INDEX)
	if FRAME_WIDTH is not None:
		cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
	if FRAME_HEIGHT is not None:
		cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

	detector = YoloV8Detector()
	ocr_reader = EasyOcrReader() if OCR_ENABLED else None
	speaker = Speaker()
	scenario_gate = ScenarioGate()

	last_ocr_time = 0.0

	while True:
		ret, frame = cap.read()
		if not ret:
			break
		frame_height, frame_width = frame.shape[:2]

		# Detection
		detections = detector.infer(frame)
		region_to_objects: Dict[str, List[str]] = defaultdict(list)
		for det in detections:
			region = determine_region(det.bbox_xyxy, frame_width)
			region_to_objects[region].append(det.label)
			if DRAW_OVERLAY:
				draw_bbox_with_label(frame, det.bbox_xyxy, f"{det.label} {det.confidence:.2f}")

		# OCR occasionally
		region_to_texts: Dict[str, List[str]] = defaultdict(list)
		now = time.time()
		if OCR_ENABLED and ocr_reader is not None and (now - last_ocr_time) >= OCR_INTERVAL_SECONDS:
			last_ocr_time = now
			ocr_boxes = ocr_reader.read(frame)
			for tb in ocr_boxes:
				region = determine_region(tb.bbox_xyxy, frame_width)
				region_to_texts[region].append(tb.text)
				if DRAW_OVERLAY:
					draw_bbox_with_label(frame, tb.bbox_xyxy, tb.text, color=(255, 128, 0))

		# Summarize and gate announcements
		summary = summarize_scene(region_to_objects, region_to_texts)
		if scenario_gate.should_announce(summary):
			announcement = formulate_announcement(summary)
			if announcement:
				speaker.speak(announcement)

		if SHOW_WINDOW:
			cv2.imshow(WINDOW_NAME, frame)
			if cv2.waitKey(1) & 0xFF == ord('q'):
				break

	cap.release()
	cv2.destroyAllWindows()


if __name__ == "__main__":
	main()
