
import os
from TTS.api import TTS

# Get device
device = "cpu"

# Init TTS
tts = TTS("tts_models/multilingual/multi-dataset/your_tts", gpu=False)

# Run TTS
# ❗ Since this model is multi-lingual, we must set the target speaker_wav and language
# Text to speech list of amplitude values as output
text = input("Please enter the text you want to convert to speech: ")

# define the output path
output_path = os.path.join("voice_file", "output", "output.wav")

tts.tts_to_file(text=text, file_path=output_path, speaker_wav=os.path.join("voice_file", "audio_8JcB2Qo1lYLgjZBP29qJ.wav"), language="en")

print(f"Speech saved to {output_path}")
