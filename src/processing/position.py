from __future__ import annotations

from typing import Literal, Tuple

from src.config import LEFT_REGION_MAX, RIGHT_REGION_MIN

Region = Literal["left", "center", "right"]


def bbox_center_x(bbox_xyxy: Tuple[int, int, int, int]) -> float:
	x1, _, x2, _ = bbox_xyxy
	return (x1 + x2) / 2.0


def determine_region(bbox_xyxy: Tuple[int, int, int, int], frame_width: int) -> Region:
	x_center = bbox_center_x(bbox_xyxy)
	norm_x = x_center / max(1, frame_width)
	if norm_x < LEFT_REGION_MAX:
		return "left"
	elif norm_x > RIGHT_REGION_MIN:
		return "right"
	return "center"
