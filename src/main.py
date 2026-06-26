import torch
from config import DEVICE
from model_loader import ModelLoader
from voice_clone import VoiceClone
from inference import Inference


def banner():

    print("=" * 45)

    print("        CUSTOM VOICE ENGINE")

    print("=" * 45)


def gpu_info():

    print()

    print("Device :", DEVICE)

    if torch.cuda.is_available():

        print(

            "GPU :",

            torch.cuda.get_device_name(0)

        )

        total = (

            torch.cuda.get_device_properties(0).total_memory

            / 1024 ** 3

        )

        print(f"VRAM : {total:.2f} GB")

    else:

        print("Running on CPU")


def main():

    banner()

    gpu_info()

    loader = ModelLoader()

    loader.load()

    print()

    voice = VoiceClone("shivani")

    profile = voice.load()



    engine = Inference(loader.model)

    engine.generate(

        profile,

        "Hello Luffy. This is the first sentence generated completely outside of ComfyUI."

)

    print()

    print("Voice profile loaded.")

    input("\nPress ENTER to unload model...")

    loader.unload()


if __name__ == "__main__":

    main()