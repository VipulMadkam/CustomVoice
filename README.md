# 🎤 CustomVoice

CustomVoice is an offline AI Voice Cloning Engine powered by Qwen3-TTS.

It allows you to clone a speaker's voice from a reference recording and generate new speech while preserving the speaker's identity.

---

## Features

- ✅ Offline voice cloning
- ✅ Qwen3-TTS integration
- ✅ CUDA acceleration
- ✅ Multiple voice profiles
- ✅ WAV audio generation
- ✅ Local inference (No API required)

---

## Current Version

v0.1.0

---

## Tested Environment

GPU: NVIDIA GTX 1650 (4GB)

OS: Windows 11

Python: 3.10

Model:
Qwen3-TTS-12Hz-0.6B-Base

---

## Project Structure

CustomVoice/

├── models/

├── voices/

├── outputs/

├── src/

├── requirements.txt

└── README.md

---

## Installation

Clone the repository

```bash
git clone https://github.com/VipulMadkam/CustomVoice.git
cd CustomVoice
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running

```bash
python src/main.py
```

---

## Roadmap

### v0.1.0

- [x] Model Loader
- [x] CUDA Support
- [x] Voice Profile System
- [x] Voice Cloning
- [x] WAV Output

### v0.2.0

- [ ] Multilingual Voice Generation
- [ ] Better Prompt Handling
- [ ] Voice Management Improvements

### v0.3.0

- [ ] Interactive CLI
- [ ] Voice Library
- [ ] Batch Generation

### v1.0.0

- [ ] Real-time Streaming
- [ ] Plugin System

---

## License
