import soundfile as sf
import librosa
import numpy as np


def load_audio(path, sr=24000):

    audio, sample_rate = librosa.load(path, sr=sr, mono=True)

    return audio.astype(np.float32), sample_rate


def save_audio(path, audio, sr):

    sf.write(path, audio, sr)