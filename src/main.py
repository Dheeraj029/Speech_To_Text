import streamlit as st
import os
import azure.cognitiveservices.speech as speechsdk
from stt_engine import STTEngine

# Page Config
st.set_page_config(page_title="Azure STT", page_icon="🎙️", layout="wide")

# Custom Styling
st.markdown("""
    <style>
    .stAlert { border-radius: 10px; }
    .confidence-box { 
        padding: 20px; 
        background-color: #f0f2f6; 
        border-radius: 15px; 
        border-left: 5px solid #ff4b4b;
    }
    </style>
    """, unsafe_allow_html=True)

engine = STTEngine()

# Header
st.title("🎙️ Azure Speech-to-Text")
st.caption("Requirement fulfillment: Multi-modal, Reliable, Validated STT System")

# Sidebar
with st.sidebar:
    st.header("Project Status")
    if engine.key and engine.endpoint:
        st.success("Azure API: Connected")
    else:
        st.error("Azure API: Credentials Missing")
    
    st.divider()
    st.info("""
    **Assignment 2 Goals:**
    1. Audio format handling
    2. API retry logic
    3. Confidence interpretation
    4. Transcript correction
    """)

# UI Tabs
tab1, tab2 = st.tabs(["📁 Audio File Analysis", "🎤 Live Microphone"])

with tab1:
    st.subheader("Process Audio Files")
    file = st.file_uploader("Upload (MP3, M4A, WAV)", type=["mp3", "m4a", "wav", "ogg"])
    
    if file and st.button("Run Analysis", use_container_width=True):
        with st.status("Performing Analysis...") as status:
            st.write("Converting audio format...")
            wav_file = engine.convert_audio(file)
            
            st.write("Transcribing via Azure...")
            audio_config = speechsdk.audio.AudioConfig(filename=wav_file)
            res = engine.transcribe(audio_config)
            
            os.remove(wav_file) # Cleanup
            status.update(label="Analysis Complete!", state="complete")

        if res["success"]:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Confidence Score", f"{round(res['confidence']*100, 2)}%")
                st.progress(res['confidence'])
                st.text_area("Original Transcript", res['text'], height=150)
            with col2:
                st.subheader("Validated Output")
                st.success(res['cleaned'])
                st.caption("Auto-correction: Removed filler words and normalized casing.")
        else:
            st.error(f"Error: {res['error']}")

with tab2:
    st.subheader("Live Recognition")
    st.write("Ensure your microphone is connected and click start.")
    
    if st.button("🎤 Start Listening", use_container_width=True):
        with st.spinner("Listening..."):
            audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)
            res = engine.transcribe(audio_config)
            
            if res["success"]:
                st.divider()
                st.metric("Microphone Confidence", f"{round(res['confidence']*100, 2)}%")
                st.subheader("Final Corrected Text:")
                st.info(res['cleaned'])
            else:
                st.warning("No speech recognized. Check microphone permissions.")

st.divider()
st.caption("Azure Speech-to-Text")