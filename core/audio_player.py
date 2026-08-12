import threading

import numpy as np
import sounddevice as sd
import soundfile as sf

from utils.logger import get_logger

log = get_logger("audio_player")

class AudioPlayer:

    def __init__(self, device=None):
        self.device = None if device in (None, "default") else device
        self._thread = None
        self._stop_event = threading.Event()

    def play(self, path: str, blocking: bool = False):
        self._stop_event.clear()

        def _run():
            data, sr = sf.read(path, dtype="float32")
            sd.play(data, sr, device=self.device)

            while sd.get_stream().active:
                if self._stop_event.is_set():
                    sd.stop()
                    break
                sd.sleep(50)

        self._thread = threading.Thread(target=_run, daemon=True)
        self._thread.start()
        if blocking:
            self._thread.join()

    def stop(self):
        self._stop_event.set()
        sd.stop()
        if self._thread:
            self._thread.join(timeout=1)

    def is_playing(self) -> bool:
        return self._thread is not None and self._thread.is_alive()
