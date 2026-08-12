# Jarvis Assistant

so basically this is a voice assistant kinda like jarvis from iron man lol. you hold a hotkey, talk to it, let go, and it answers you back with a voice. no chat window popping up or anything, it just runs in the background while you do whatever (gaming, coding, whatever).

still an MVP so its pretty basic rn but it works.

## what it actually does

- you hold down a key (Right Ctrl by default)
- it listens to your mic
- you let go of the key
- it turns your speech into text (whisper)
- sends the text to claude (the AI)
- claude answers
- it turns that answer into speech and plays it back to you
- if you press the key again while its still talking it shuts up and listens to you again (interrupt)

thats basically it for now

## how to run it

1. install python (3.11+ ish)
2. clone this repo or download it
3. make a venv if you want (not required but good practice)
```
python -m venv venv
venv\Scripts\activate
```
4. install stuff
```
pip install -r requirements.txt
```
5. copy `.env.example` to `.env`
```
copy .env.example .env
```
6. open `.env` and put your api keys in there
```
ANTHROPIC_API_KEY=your key here
OPENAI_API_KEY=your key here
```
you need an anthropic key (for claude) and an openai key (used for the speech to text + voice output). get them from:
- https://console.anthropic.com/settings/keys
- https://platform.openai.com/api-keys

this DOES cost a bit of money since its api usage, but its pretty cheap for casual use (like under a couple bucks a month unless you spam it all day)

7. run it
```
python main.py
```
8. hold Right Ctrl, say something, let go, wait for it to answer

## config

everything is in `config.yaml`, you can change:
- the hotkey
- which AI (claude or openai)
- which voice / tts provider (openai voices or your windows built in voice if you dont wanna pay for tts)
- the personality/system prompt

## project structure

```
main.py              -> starts everything
core/                 -> the actual logic (recording, playing audio, hotkey, session state)
providers/ai/         -> claude / openai, swap between them easy
providers/stt/        -> speech to text (whisper)
providers/tts/        -> text to speech (openai or system voice)
```

made it this way so if i wanna add gemini or a local model later i just add a new file instead of rewriting everything

## stuff thats not done yet / coming later

- tray icon so it doesnt just run in a terminal window
- letting it actually control your pc (open apps, search stuff, etc) with a confirm step for dangerous stuff
- wake word instead of hotkey
- remembering stuff between sessions, not just during the current run
- offline speech to text so nothing has to hit an api

## notes

- mic only turns on while you're holding the hotkey, its not always listening
- never share your `.env` file or push it to github, it has your api keys in it (already in .gitignore)
