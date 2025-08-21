from __future__ import annotations

from typing import List, Tuple

import numpy as np
import easyocr
import torch

from src.config import OCR_LANGUAGES, OCR_MIN_CONFIDENCE


class OcrTextBox:
	def __init__(self, text: str, confidence: float, bbox_xyxy: Tuple[int, int, int, int]):
		self.text = text
		self.confidence = confidence
		self.bbox_xyxy = bbox_xyxy


class EasyOcrReader:
	def __init__(self, languages: Tuple[str, ...] = OCR_LANGUAGES):
		use_gpu = bool(torch.cuda.is_available())
		self.reader = easyocr.Reader(list(languages), gpu=use_gpu)

	def read(self, frame_bgr: np.ndarray) -> List[OcrTextBox]:
		# EasyOCR expects RGB
		frame_rgb = frame_bgr[:, :, ::-1]
		results = self.reader.readtext(frame_rgb)
		boxes: List[OcrTextBox] = []
		for bbox, text, conf in results:
			# bbox is a list of 4 points; convert to xyxy
			x_coords = [pt[0] for pt in bbox]
			y_coords = [pt[1] for pt in bbox]
			x1, x2 = int(min(x_coords)), int(max(x_coords))
			y1, y2 = int(min(y_coords)), int(max(y_coords))
			if conf is None:
				continue
			if conf < OCR_MIN_CONFIDENCE:
				continue
			text_norm = text.strip()
			if not text_norm:
				continue
			boxes.append(OcrTextBox(text=text_norm, confidence=float(conf), bbox_xyxy=(x1, y1, x2, y2)))
		return boxes
