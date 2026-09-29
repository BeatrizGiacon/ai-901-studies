import os
import azure.cognitiveservices.speech as speechsdk
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()
endpoint = os.getenv("AZURE_speechText_ENDPOINT")

credential = DefaultAzureCredential()

speech_config = speechsdk.SpeechConfig(
    endpoint=endpoint,
    token_credential=credential,
)
#speech só aceita token 

#avisa que vai ser em portugues, não é necessário
speech_config.speech_recognition_language = "pt-BR"

#habilita o microfone
audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)

#reconhcedor de audio
speech_recognizer = speechsdk.SpeechRecognizer(
    speech_config=speech_config,
    audio_config=audio_config,
)

# Event handlers: recebe o evento em objeto e decide o que fazer
def recognized_handler(evt):
    print(f"Recognized: {evt.result.text}")

def recognizing_handler(evt):
    print(f"Recognizing: {evt.result.text}")

# quando evento X acontecer, chame o handler correspondente
speech_recognizer.recognized.connect(recognized_handler)
speech_recognizer.recognizing.connect(recognizing_handler)

# Start continuous recognition
speech_recognizer.start_continuous_recognition()
print("Say something...")

# Keep the program running
input("Press Enter to stop...")
speech_recognizer.stop_continuous_recognition()