from __future__ import annotations

import threading
import queue
from typing import Optional

import pyttsx3


class Speaker:
	def __init__(self, rate: int = 180, volume: float = 1.0, voice_id: Optional[str] = None):
		self._engine = pyttsx3.init()
		self._engine.setProperty('rate', rate)
		self._engine.setProperty('volume', volume)
		if voice_id is not None:
			self._engine.setProperty('voice', voice_id)
		self._queue = queue.Queue()
		self._thread = threading.Thread(target=self._run_loop, daemon=True)
		self._thread.start()

	def _run_loop(self) -> None:
		while True:
			text = self._queue.get()
			if text is None:  # type: ignore
				break
			self._engine.say(text)
			self._engine.runAndWait()

	def speak(self, text: str) -> None:
		if not text:
			return
		self._queue.put(text)

	def stop(self) -> None:
		self._queue.put(None)  # type: ignore
		self._thread.join(timeout=2)
