# tss.py
from TTS.api import TTS

text = "Captain, I am here in a calm, natural voice. We go steady and respectful."
ref = "voice_ref.wav"   # your reference WAV; 16kHz mono is best

tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=False, gpu=False)
tts.tts_to_file(text=text, speaker_wav=ref, language="en", file_path="sherin_voice.wav")
print("Done -> sherin_voice.wav")
