import gc
import time
from pathlib import Path

import torch
from qwen_tts import Qwen3TTSModel

from config import (
    MODEL_PATH,
    DEVICE,
)


class ModelLoader:
    """
    Handles loading and unloading of the Qwen3-TTS model.
    """

    def __init__(self):

        self.model = None

    # ==========================================================
    # Verify model files
    # ==========================================================

    def verify(self):

        print("\nChecking model...\n")

        required = [
            "config.json",
            "generation_config.json",
            "model.safetensors",
        ]

        missing = []

        for file in required:

            file_path = MODEL_PATH / file

            if not file_path.exists():
                missing.append(file)

        if missing:

            raise FileNotFoundError(
                "\nMissing model files:\n"
                + "\n".join(missing)
            )

        print("✓ Model verified")

    # ==========================================================
    # Load Model
    # ==========================================================

    def load(self):

        self.verify()

        print("\nLoading Qwen3-TTS...\n")

        start_time = time.time()

        kwargs = {
            "trust_remote_code": True
        }

        if DEVICE.startswith("cuda"):

            kwargs.update(
                {
                    "device_map": DEVICE,
                    "dtype": torch.float32,
                    "attn_implementation": "eager",
                }
            )

        self.model = Qwen3TTSModel.from_pretrained(
            str(MODEL_PATH),
            **kwargs
        )

        elapsed = time.time() - start_time

        print("\n===================================")
        print("✓ MODEL LOADED")
        print("===================================")
        print(f"Load Time : {elapsed:.2f} sec")

        if torch.cuda.is_available():

            total = (
                torch.cuda.get_device_properties(0).total_memory
                / 1024 ** 3
            )

            allocated = (
                torch.cuda.memory_allocated(0)
                / 1024 ** 3
            )

            reserved = (
                torch.cuda.memory_reserved(0)
                / 1024 ** 3
            )

            print(f"GPU        : {torch.cuda.get_device_name(0)}")
            print(f"VRAM Total : {total:.2f} GB")
            print(f"Allocated  : {allocated:.2f} GB")
            print(f"Reserved   : {reserved:.2f} GB")

        return self.model

    # ==========================================================
    # Unload Model
    # ==========================================================

    def unload(self):

        print("\nUnloading model...")

        self.model = None

        gc.collect()

        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        print("✓ GPU memory released")