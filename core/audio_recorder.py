import queue
import wave

import numpy as np
import sounddevice as sd

from utils.logger import get_logger

log = get_logger("audio_recorder")

class AudioRecorder:

    def __init__(self, sample_rate: int = 16000, device=None):
        self.sample_rate = sample_rate
        self.device = None if device in (None, "default") else device
        self._q: "queue.Queue[np.ndarray]" = queue.Queue()
        self._stream = None
        self._recording = False

    def _callback(self, indata, frames, time_info, status):
        if status:
            log.warning(str(status))
        if self._recording:
            self._q.put(indata.copy())

    def start(self):
        self._q = queue.Queue()
        self._recording = True
        self._stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="int16",
            device=self.device,
            callback=self._callback,
        )
        self._stream.start()
        log.info("🎙️  Listening...")

    def stop(self, out_path: str = "last_input.wav") -> str:
        self._recording = False
        if self._stream:
            self._stream.stop()
            self._stream.close()
            self._stream = None

        frames = []
        while not self._q.empty():
            frames.append(self._q.get())

        if not frames:
            log.warning("No audio captured.")
            audio = np.zeros((1,), dtype="int16")
        else:
            audio = np.concatenate(frames, axis=0)

        with wave.open(out_path, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(self.sample_rate)
            wf.writeframes(audio.tobytes())

        log.info("Stopped listening.")
        return out_path
