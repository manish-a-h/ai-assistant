from __future__ import annotations

from typing import Tuple

import cv2

from src.config import FONT_SCALE, FONT_THICKNESS


def draw_bbox_with_label(
	frame_bgr,
	bbox_xyxy: Tuple[int, int, int, int],
	label: str,
	color: Tuple[int, int, int] = (0, 255, 0),
) -> None:
	x1, y1, x2, y2 = bbox_xyxy
	cv2.rectangle(frame_bgr, (x1, y1), (x2, y2), color, 2)
	cv2.putText(frame_bgr, label, (x1, max(0, y1 - 5)), cv2.FONT_HERSHEY_SIMPLEX, FONT_SCALE, color, FONT_THICKNESS, cv2.LINE_AA)
