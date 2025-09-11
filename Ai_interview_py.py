import streamlit as st
import speech_recognition as sr
from gtts import gTTS
import os
from pydub import AudioSegment
from pydub.playback import play
import base64

# Mengonfigurasi halaman Streamlit
st.set_page_config(page_title="Myanmar AI Demo", layout="centered")

# Fungsi untuk mengonversi teks ke suara
def text_to_speech_myanmar(text):
    """Mengubah teks berbahasa Myanmar menjadi file audio dan mengembalikan path-nya."""
    tts = gTTS(text=text, lang='my')
    tts.save("myanmar_audio.mp3")
    return "myanmar_audio.mp3"

# Fungsi untuk mengenali ucapan
def speech_to_text_myanmar():
    """Merekam dan mengenali ucapan berbahasa Myanmar dari mikrofon."""
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            st.info("Silakan berbicara dalam bahasa Myanmar sekarang...")
            recognizer.adjust_for_ambient_noise(source)
            audio_data = recognizer.listen(source, timeout=5)
        
        st.success("Merekam selesai. Sedang memproses...")
        
        # Menggunakan Google Web Speech API dengan kode bahasa Myanmar
        text = recognizer.recognize_google(audio_data, language="my-MM")
        return text
    except sr.UnknownValueError:
        st.error("Maaf, ucapan tidak dapat dikenali.")
        return ""
    except sr.WaitTimeoutError:
        st.warning("Timeout. Tidak ada ucapan yang terdeteksi.")
        return ""
    except sr.RequestError as e:
        st.error(f"Terjadi kesalahan pada Google Web Speech API; {e}")
        return ""
    except Exception as e:
        st.error(f"Terjadi kesalahan: {e}")
        return ""

# Tampilan Streamlit
st.title("🇲🇲 Demo AI Bahasa Myanmar")
st.markdown("---")

## Bagian 1: Text-to-Speech (Teks ke Suara)
st.header("Teks ke Suara (Text-to-Speech)")
st.write("Masukkan teks berbahasa Myanmar di bawah ini untuk mengubahnya menjadi suara.")

# Input teks dari pengguna
user_text = st.text_area("Masukkan teks:", value="မင်္ဂလာပါ", height=100)

# Tombol untuk mengonversi teks
if st.button("Ubah Teks Menjadi Suara"):
    if user_text:
        audio_file = text_to_speech_myanmar(user_text)
        
        # Menampilkan audio player
        audio_bytes = open(audio_file, "rb").read()
        st.audio(audio_bytes, format="audio/mp3")
        
        # Membuat tombol download
        st.download_button(
            label="Unduh Audio",
            data=audio_bytes,
            file_name="myanmar_audio.mp3",
            mime="audio/mp3"
        )
        os.remove(audio_file)
    else:
        st.warning("Harap masukkan teks terlebih dahulu.")

st.markdown("---")

## Bagian 2: Speech Recognition (Pengenalan Ucapan)
st.header("Pengenalan Ucapan (Speech Recognition)")
st.write("Tekan tombol di bawah ini dan berbicara dalam bahasa Myanmar.")

# Tombol untuk memulai rekaman
if st.button("Mulai Merekam"):
    with st.spinner("Merekam..."):
        # Panggil fungsi speech-to-text
        recognized_text = speech_to_text_myanmar()
        if recognized_text:
            st.success("Teks yang Dikenali:")
            st.code(recognized_text)