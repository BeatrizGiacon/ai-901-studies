import os
from pathlib import Path
import azure.cognitiveservices.speech as speechsdk
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
endpoint = os.environ["AZURE_textSpeech_ENDPOINT"]

credential = DefaultAzureCredential()

#configuração de serviço com o endpoint do recurso e a autenticação (token)
speech_config = speechsdk.SpeechConfig(
    endpoint=endpoint,
    token_credential=DefaultAzureCredential()
)

#sintetizador de fala
speech_synthesizer = speechsdk.SpeechSynthesizer(
    speech_config=speech_config
)

text = "Olá! Estou estudando inteligência artificial no Azure."

#pede ao recurso para sintetizar por speak_text_async
#obtém o resultado da síntese de fala com get
result = speech_synthesizer.speak_text_async(text).get()

if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
    print("Síntese concluída.")

elif result.reason == speechsdk.ResultReason.Canceled:
    cancellation = result.cancellation_details
    print(f"Síntese cancelada: {cancellation.reason}")
    print(f"Detalhes: {cancellation.error_details}")