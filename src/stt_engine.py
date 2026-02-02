import os
import json
import azure.cognitiveservices.speech as speechsdk
from pydub import AudioSegment
from tenacity import retry, stop_after_attempt, wait_fixed
from dotenv import load_dotenv

load_dotenv()

# Setup absolute paths for FFmpeg files in the current directory
current_dir = os.path.dirname(os.path.abspath(__file__))
ffmpeg_path = os.path.join(current_dir, "ffmpeg.exe")
ffprobe_path = os.path.join(current_dir, "ffprobe.exe")

AudioSegment.converter = ffmpeg_path
AudioSegment.ffprobe = ffprobe_path

class STTEngine:
    def __init__(self):
        self.key = os.getenv("SPEECH_KEY")
        self.endpoint = os.getenv("SPEECH_ENDPOINT")

    def get_speech_config(self):
        """Initializes Azure config with Detailed output for confidence scores."""
        config = speechsdk.SpeechConfig(subscription=self.key, endpoint=self.endpoint)
        config.output_format = speechsdk.OutputFormat.Detailed
        return config

    def convert_audio(self, uploaded_file):
        """Requirement: Audio file format handling."""
        audio = AudioSegment.from_file(uploaded_file)
        # Standardize for Azure: 16kHz, Mono, PCM
        audio = audio.set_frame_rate(16000).set_channels(1)
        temp_path = "temp_processing.wav"
        audio.export(temp_path, format="wav")
        return temp_path

    @retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
    def transcribe(self, audio_config):
        """Requirement: API reliability and retry logic."""
        speech_config = self.get_speech_config()
        recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)
        
        # Execute transcription
        result = recognizer.recognize_once_async().get()
        return self._parse_azure_result(result)

    def _parse_azure_result(self, result):
        """Requirement: Confidence score interpretation & Validation."""
        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            # Parse the detailed JSON string from Azure
            raw_json = json.loads(result.json)
            
            # Confidence is nested inside 'NBest' list
            confidence = 0.0
            if "NBest" in raw_json and len(raw_json["NBest"]) > 0:
                confidence = raw_json["NBest"][0].get("Confidence", 0.0)
            
            return {
                "success": True,
                "text": result.text,
                "confidence": confidence,
                "cleaned": self.apply_correction(result.text)
            }
        else:
            return {"success": False, "error": str(result.reason)}

    def apply_correction(self, text):
        """Requirement: Transcript validation and correction."""
        if not text: return ""
        fillers = [" um ", " uh ", " ah ", " like ", " you know "]
        text = text.lower()
        for f in fillers:
            text = text.replace(f, " ")
        return " ".join(text.split()).capitalize()