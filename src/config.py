"""
config.py

Global configuration for the Custom Voice Engine.
"""

from pathlib import Path
import torch

# ============================================================
# PROJECT PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

MODELS_DIR = ROOT_DIR / "models"
VOICES_DIR = ROOT_DIR / "voices"
OUTPUTS_DIR = ROOT_DIR / "outputs"

MODEL_NAME = "Qwen3-TTS-12Hz-0.6B-Base"
MODEL_PATH = MODELS_DIR / MODEL_NAME

# ============================================================
# DEVICE
# ============================================================

DEVICE = "cuda:0" if torch.cuda.is_available() else "cpu"

if DEVICE == "cuda":
    DTYPE = torch.float16
else:
    DTYPE = torch.float32

# ============================================================
# AUDIO
# ============================================================

INPUT_SAMPLE_RATE = 24000
OUTPUT_SAMPLE_RATE = 24000

# ============================================================
# GENERATION DEFAULTS
# ============================================================

DEFAULT_LANGUAGE = "english"

MAX_NEW_TOKENS = 512

TEMPERATURE = 0.7

TOP_P = 0.95

TOP_K = 20

REPETITION_PENALTY = 1.1

DO_SAMPLE = True

# ============================================================
# LOGGING
# ============================================================

PRINT_CONFIGURATION = True