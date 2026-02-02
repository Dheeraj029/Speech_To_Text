#  Speech-to-Text Utility

This project is a high-reliability Speech-to-Text (STT) utility built using **Python**, **Streamlit**, and **Azure Cognitive Services**. It provides a multi-modal interface for transcribing audio from both live microphone input and file uploads.

## 🚀 Requirement Fulfillment

As per the assignment requirements, this utility implements the following:

1.  **Audio File Format Handling**: Integrated `pydub` and `FFmpeg` to support multiple formats (MP3, M4A, WAV, OGG). The system automatically standardizes audio to 16kHz Mono PCM WAV before processing via Azure.
2.  **API Reliability and Retry Logic**: Implemented using the `tenacity` library. The transcription engine includes a retry mechanism that attempts to reconnect 3 times with a fixed delay if a network or API timeout occurs.
3.  **Confidence Score Interpretation**: Configured the Azure Speech SDK to use `Detailed` output format. The application parses the resulting JSON to extract and visualize the transcription confidence as a percentage and progress bar.
4.  **Transcript Validation and Correction**: Includes a post-processing layer that "cleans" the transcript by removing common verbal fillers (um, ah, etc.) and normalizing sentence casing for professional use.

## 🛠️ Project Structure

- `main.py`: The Streamlit user interface and application flow.
- `stt_engine.py`: The core logic engine handling Azure SDK integration, audio conversion, and data parsing.
- `.env`: (Private) Stores Azure `SPEECH_KEY` and `SPEECH_ENDPOINT`.
- `ffmpeg.exe` & `ffprobe.exe`: Portable binaries for audio format processing.

## ⚙️ Setup Instructions

### 1. Environment Variables
Create a `.env` file in the root directory and add your Azure credentials:
```env
SPEECH_KEY=your_azure_key
SPEECH_ENDPOINT=your_azure_endpoint_url
```

### 2. Dependencies
Install the required Python libraries:
```
pip install azure-cognitiveservices-speech streamlit pydub tenacity python-dotenv
```

### 3. FFmpeg Setup
Ensure ```ffmpeg.exe``` and ```ffprobe.exe``` are placed in the root folder. These are required for the pydub library to handle non-WAV formats.

### 🏃 How to Run
Start the application using Streamlit:
```
streamlit run main.py
```

### 🧰 Tech Stack
1. **UI**: Streamlit
2. **Speech Engine**: Azure Cognitive Services (Speech SDK)
3. **Audio Processing**: Pydub / FFmpeg
4. **Resilience**: Tenacity