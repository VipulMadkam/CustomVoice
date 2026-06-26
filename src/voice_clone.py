from config import VOICES_DIR


class VoiceClone:

    SUPPORTED_AUDIO = [
        ".wav",
        ".mp3",
        ".flac",
        ".ogg",
        ".m4a",
    ]

    def __init__(self, voice_name):

        self.voice_name = voice_name
        self.voice_path = VOICES_DIR / voice_name

        self.reference_audio = None
        self.reference_text = None

    def verify(self):

        if not self.voice_path.exists():
            raise FileNotFoundError(
                f"Voice '{self.voice_name}' not found."
            )

        # Find supported audio file
        for ext in self.SUPPORTED_AUDIO:

            candidate = self.voice_path / f"reference{ext}"

            if candidate.exists():

                self.reference_audio = candidate

                break

        if self.reference_audio is None:

            raise FileNotFoundError(
                "No reference audio found.\n"
                "Supported formats: "
                + ", ".join(self.SUPPORTED_AUDIO)
            )

        self.reference_text = self.voice_path / "transcript.txt"

        if not self.reference_text.exists():

            raise FileNotFoundError(
                "transcript.txt not found."
            )

        print(f"✓ Voice '{self.voice_name}' verified")

    def load(self):

        self.verify()

        with open(
            self.reference_text,
            "r",
            encoding="utf-8"
        ) as f:

            transcript = f.read().strip()

        print("\nVoice Information")
        print("----------------------------")
        print("Name :", self.voice_name)
        print("Audio:", self.reference_audio.name)
        print("Text :", transcript)

        return {
            "name": self.voice_name,
            "audio": self.reference_audio,
            "text": transcript,
        }