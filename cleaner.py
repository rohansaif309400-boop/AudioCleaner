import noisereduce as nr
import librosa
import soundfile as sf
from pydub import AudioSegment
import os

# File ka naam (yahan check kar lena ki tumhare folder mein jo file hai, wahi naam ho)
input_filename = "input.mp3" 
output_temp = "temp_clean.wav"
final_output = "cleaned_audio.mp3"

# 1. Load Audio
data, rate = librosa.load(input_filename)

# 2. Noise reduction
reduced_noise = nr.reduce_noise(y=data, sr=rate)

# 3. Temp file save karo
sf.write(output_temp, reduced_noise, rate)

# 4. MP3 mein convert karo
audio = AudioSegment.from_wav(output_temp)
audio.export(final_output, format="mp3")

# 5. Temp file delete kar do
os.remove(output_temp)

print("Kaam ho gaya bhai! 'cleaned_audio.mp3' ready hai.")