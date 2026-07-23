# mic_tts.py – Simple microphone (speech‑to‑text) and text‑to‑speech helper for macOS
"""
Utility script providing two convenient functions:

* ``listen()`` – Captures audio from the default microphone and returns a
  transcription string using the ``speech_recognition`` library with the
  built‑in Google Web Speech API (no API key required for modest usage).
* ``speak(text)`` – Sends ``text`` to the macOS ``say`` command for audible
  playback.

Both functions raise informative exceptions on failure so callers can handle
errors gracefully.

The script is deliberately lightweight – it only depends on the
``speech_recognition`` package (which in turn requires ``pyaudio``).  On macOS
these packages are typically installable via ``pip install SpeechRecognition
pyaudio``.  ``pyaudio`` may need the portaudio development headers; on macOS
you can obtain them via ``brew install portaudio`` before installing the
package.

Example usage::

    from mic_tts import listen, speak

    # Capture speech and print it
    try:
        transcript = listen()
        print("You said:", transcript)
    except Exception as e:
        print("Speech recognition failed:", e)

    # Speak a response
    speak("Hello, this is Alpha speaking.")

The helper functions are suitable for quick prototyping or for integration
into the Alpha‑ECR MCP demo – e.g., you could expose them as additional MCP
tools.
"""

import subprocess
import sys
from typing import Optional

def _import_speech_recognition():
    try:
        import speech_recognition as sr  # type: ignore
        return sr
    except ImportError as exc:
        raise RuntimeError(
            "The 'speech_recognition' package is required for microphone input. "
            "Install it with: pip install SpeechRecognition pyaudio"
        ) from exc

def listen(timeout: Optional[int] = None, phrase_time_limit: Optional[int] = None) -> str:
    """Capture audio from the default microphone and return the recognized text.

    Parameters
    ----------
    timeout: int, optional
        Maximum number of seconds to wait for a phrase to start. ``None``
        waits indefinitely.
    phrase_time_limit: int, optional
        Maximum duration of a spoken phrase. ``None`` allows the recognizer to
        decide when the phrase ends.

    Returns
    -------
    str
        The transcribed utterance.

    Raises
    ------
    RuntimeError
        If the ``speech_recognition`` package is not installed or the microphone
        cannot be accessed.
    sr.RequestError
        If the external Google Web Speech service is unreachable.
    sr.UnknownValueError
        If the speech was unintelligible.
    """
    sr = _import_speech_recognition()
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
    return recognizer.recognize_google(audio)

def speak(text: str, voice: Optional[str] = None, rate: Optional[int] = None) -> None:
    """Speak ``text`` aloud using the macOS ``say`` command.

    Parameters
    ----------
    text: str
        The text to be spoken.
    voice: str, optional
        Name of the voice to use (see ``say -v ?`` for a list). If ``None`` the
        system default voice is used.
    rate: int, optional
        Speech rate in words‑per‑minute. ``None`` leaves the default rate.
    """
    if not text:
        return
    cmd = ["say"]
    if voice:
        cmd.extend(["-v", voice])
    if rate:
        cmd.extend(["-r", str(rate)])
    cmd.append(text)
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    try:
        print("Listening… (speak something)\n")
        phrase = listen()
        print(f"You said: {phrase}\n")
        print("Speaking the phrase back…")
        speak(phrase)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
