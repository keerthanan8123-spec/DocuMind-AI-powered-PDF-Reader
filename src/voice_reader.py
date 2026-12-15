from gtts import gTTS
import os
import tempfile


def generate_voice(text, language="en"):
    """
    Generate speech from text.
    Supported languages: English (en), Kannada (kn).
    """

    if not text or not text.strip():
        raise ValueError("No text available for voice reading.")

    try:
        tts = gTTS(
            text=text,
            lang=language,
            slow=False
        )

        audio_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp3"
        )

        audio_path = audio_file.name
        audio_file.close()

        tts.save(audio_path)

        return audio_path

    except Exception as e:
        raise RuntimeError(f"Voice generation failed: {e}")