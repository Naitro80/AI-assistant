import keyboard

from utils.logger import get_logger

log = get_logger("hotkey_listener")

class HotkeyListener:

    def __init__(self, hotkey: str, on_press, on_release):
        self.hotkey = hotkey
        self.on_press = on_press
        self.on_release = on_release
        self._down = False

    def _handle_event(self, event):
        if event.event_type == keyboard.KEY_DOWN and not self._down:
            self._down = True
            self.on_press()
        elif event.event_type == keyboard.KEY_UP and self._down:
            self._down = False
            self.on_release()

    def start(self):
        log.info(f"Global hotkey armed: '{self.hotkey}' (hold to talk)")
        keyboard.hook_key(self.hotkey, self._handle_event)
        keyboard.wait()
