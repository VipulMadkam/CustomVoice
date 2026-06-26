import soundfile as sf

from config import (
    OUTPUTS_DIR,
    DEFAULT_LANGUAGE,
    TEMPERATURE,
    TOP_P,
    TOP_K,
    MAX_NEW_TOKENS,
    REPETITION_PENALTY,
    DO_SAMPLE,
)


class Inference:

    def __init__(self, model):

        self.model = model

    def generate(self, voice_profile, text):

        print("\nCreating voice prompt...\n")

        prompt = self.model.create_voice_clone_prompt(

            ref_audio=str(voice_profile["audio"]),

            ref_text=voice_profile["text"],

            x_vector_only_mode=False,

        )

        print("✓ Prompt Created")

        print("\nGenerating Speech...\n")

        wavs, sample_rate = self.model.generate_voice_clone(

            text=text,

            language=DEFAULT_LANGUAGE,

            voice_clone_prompt=prompt,

            do_sample=DO_SAMPLE,

            temperature=TEMPERATURE,

            top_p=TOP_P,

            top_k=TOP_K,

            repetition_penalty=REPETITION_PENALTY,

            max_new_tokens=MAX_NEW_TOKENS,

        )

        output = OUTPUTS_DIR / "output.wav"

        sf.write(

            output,

            wavs[0],

            sample_rate

        )

        print()

        print("===================================")

        print("✓ Generation Complete")

        print("===================================")

        print("Saved :", output)

        print("Sample Rate :", sample_rate)

        print("Samples :", len(wavs[0]))

        return output