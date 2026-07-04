import streamlit as st
import noisereduce as nr
import librosa
import soundfile as sf
from pydub import AudioSegment
import os

st.title("Audio Noise Remover")
uploaded_file = st.file_uploader("Audio file upload karo", type=['mp3', 'wav'])

if uploaded_file is not None:
    # File save karo
    with open("temp.mp3", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # Process karo
    data, rate = librosa.load("temp.mp3")
    reduced_noise = nr.reduce_noise(y=data, sr=rate)
    sf.write("cleaned.wav", reduced_noise, rate)
    
    # MP3 mein convert karo
    audio = AudioSegment.from_wav("cleaned.wav")
    audio.export("final.mp3", format="mp3")
    
    # Download button
    with open("final.mp3", "rb") as file:
        st.download_button("Cleaned Audio Download Karo", file, "cleaned_audio.mp3")