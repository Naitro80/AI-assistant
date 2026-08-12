from core.config_loader import Config
from core.audio_recorder import AudioRecorder
from core.audio_player import AudioPlayer
from core.hotkey_listener import HotkeyListener
from core.session_manager import SessionManager
from providers.ai.claude_provider import ClaudeProvider
from providers.ai.openai_provider import OpenAIProvider
from providers.stt.whisper_provider import WhisperAPIProvider
from providers.tts.openai_tts_provider import OpenAITTSProvider
from providers.tts.system_tts_provider import SystemTTSProvider
from utils.logger import get_logger

log = get_logger("main")

def build_ai_provider(config: Config):
    provider = config.get("ai.provider", "claude")
    model = config.get("ai.model")
    if provider == "claude":
        return ClaudeProvider(model=model)
    if provider == "openai":
        return OpenAIProvider(model=model)
    raise ValueError(f"Unknown AI provider: {provider}")

def build_tts_provider(config: Config):
    provider = config.get("tts.provider", "openai")
    if provider == "openai":
        return OpenAITTSProvider(voice=config.get("tts.voice", "alloy"))
    if provider == "system":
        return SystemTTSProvider(rate=config.get("tts.rate", 190))
    raise ValueError(f"Unknown TTS provider: {provider}")

def main():
    config = Config("config.yaml", ".env")

    recorder = AudioRecorder(
        sample_rate=config.get("audio.sample_rate", 16000),
        device=config.get("audio.input_device"),
    )
    player = AudioPlayer(device=config.get("audio.output_device"))
    stt = WhisperAPIProvider()
    ai = build_ai_provider(config)
    tts = build_tts_provider(config)

    session = SessionManager(
        recorder=recorder,
        player=player,
        stt=stt,
        ai=ai,
        tts=tts,
        system_prompt=config.get("ai.system_prompt", ""),
        max_history_turns=config.get("session.max_history_turns", 12),
    )

    hotkey = HotkeyListener(
        hotkey=config.get("hotkey", "right ctrl"),
        on_press=session.on_hotkey_down,
        on_release=session.on_hotkey_up,
    )

    log.info("Jarvis Assistant running. Hold the hotkey to talk, Ctrl+C to quit.")
    try:
        hotkey.start()
    except KeyboardInterrupt:
        log.info("Shutting down.")

if __name__ == "__main__":
    main()
