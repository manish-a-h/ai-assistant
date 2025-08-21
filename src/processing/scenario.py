from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional

from src.config import ANNOUNCEMENT_COOLDOWN_SECONDS, MAX_ITEMS_PER_REGION_SPOKEN, IGNORED_LABELS


@dataclass
class RegionSummary:
	objects: List[str]
	texts: List[str]


def summarize_scene(
	region_to_objects: Dict[str, List[str]],
	region_to_texts: Dict[str, List[str]],
) -> Dict[str, RegionSummary]:
	# Keep only first N per region to avoid overly long announcements
	summary: Dict[str, RegionSummary] = {}
	for region in ("left", "center", "right"):
		objects = [o for o in region_to_objects.get(region, []) if o not in IGNORED_LABELS]
		texts = region_to_texts.get(region, [])
		summary[region] = RegionSummary(
			objects=objects[:MAX_ITEMS_PER_REGION_SPOKEN],
			texts=texts[:MAX_ITEMS_PER_REGION_SPOKEN],
		)
	return summary


def serialize_summary(summary: Dict[str, RegionSummary]) -> str:
	parts: List[str] = []
	for region in ("left", "center", "right"):
		region_items: List[str] = []
		objs = summary[region].objects
		txts = summary[region].texts
		if objs:
			region_items.append("objs:" + ",".join(objs))
		if txts:
			region_items.append("txt:" + ",".join(txts))
		section = f"{region}=[{';'.join(region_items)}]" if region_items else f"{region}=[]"
		parts.append(section)
	return " | ".join(parts)


class ScenarioGate:
	def __init__(self, cooldown_seconds: float = ANNOUNCEMENT_COOLDOWN_SECONDS):
		self.cooldown_seconds = cooldown_seconds
		self._last_summary_key: Optional[str] = None
		self._last_announce_ts: float = 0.0

	def should_announce(self, summary: Dict[str, RegionSummary]) -> bool:
		key = serialize_summary(summary)
		now = time.time()
		if self._last_summary_key != key and (now - self._last_announce_ts) >= self.cooldown_seconds:
			self._last_summary_key = key
			self._last_announce_ts = now
			return True
		return False

	def force_reset(self) -> None:
		self._last_summary_key = None
		self._last_announce_ts = 0.0
