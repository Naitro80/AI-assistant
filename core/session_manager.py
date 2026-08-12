import os
import tempfile
from enum import Enum, auto

from utils.logger import get_logger

log = get_logger("session")

class State(Enum):
    IDLE = auto()
    LISTENING = auto()
    THINKING = auto()
    SPEAKING = auto()

class SessionManager:

    def __init__(self, recorder, player, stt, ai, tts, system_prompt, max_history_turns=12):
        self.recorder = recorder
        self.player = player
        self.stt = stt
        self.ai = ai
        self.tts = tts
        self.system_prompt = system_prompt
        self.max_history_turns = max_history_turns

        self.state = State.IDLE
        self.history = []
        self._tmpdir = tempfile.mkdtemp(prefix="jarvis_")

    def on_hotkey_down(self):
        if self.state == State.SPEAKING:
            log.info("Interrupted.")
            self.player.stop()
        if self.state in (State.IDLE, State.SPEAKING):
            self.state = State.LISTENING
            self.recorder.start()

    def on_hotkey_up(self):
        if self.state != State.LISTENING:
            return
        wav_path = os.path.join(self._tmpdir, "input.wav")
        self.recorder.stop(wav_path)
        self.state = State.THINKING
        self._process(wav_path)

    def _process(self, wav_path: str):
        try:
            text = self.stt.transcribe(wav_path)
        except Exception as e:
            log.error(f"STT failed: {e}")
            self.state = State.IDLE
            return

        if not text:
            log.info("Heard nothing.")
            self.state = State.IDLE
            return

        log.info(f"You: {text}")
        self.history.append({"role": "user", "content": text})
        self._trim_history()

        try:
            reply = self.ai.reply(self.history, self.system_prompt)
        except Exception as e:
            log.error(f"AI provider failed: {e}")
            self.state = State.IDLE
            return

        log.info(f"Assistant: {reply}")
        self.history.append({"role": "assistant", "content": reply})
        self._trim_history()

        try:
            audio_path = os.path.join(self._tmpdir, "reply.mp3")
            self.tts.synthesize(reply, audio_path)
            self.state = State.SPEAKING
            self.player.play(audio_path, blocking=True)
        except Exception as e:
            log.error(f"TTS/playback failed: {e}")

        if self.state == State.SPEAKING:
            self.state = State.IDLE

    def _trim_history(self):
        max_msgs = self.max_history_turns * 2
        if len(self.history) > max_msgs:
            self.history = self.history[-max_msgs:]
