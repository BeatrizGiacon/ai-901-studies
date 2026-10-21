import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()
ENDPOINT = "https://meu-recurso-linguagem.cognitiveservices.azure.com/"
API_KEY = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
#endpoint do recurso de analise de linguagem

client = TextAnalyticsClient(
    endpoint=endpoint,
    credential=API_KEY,
)

text = "¡Hola! Me llamo Josefina y vivo en Madrid, España."
Result = client.detect_language(text)[0]
print("Language      : " + result.primary_language.name)
print("ISO code      : " + result.primary_language.iso6391_name)
print("Confidence    : " + result.primary_language.confidence_score)


text2 = "Maria Garcia called from 020 7946 0958 and asked to send documents to 42 Market Road, London, UK, SW1A 1AA."
result2 = client.recognize_pii_entities(text2)[0]
print("Redacted text:", result.redacted_text)
print("\nEntities found:")
for entity in result2.entities
    print(f"  {entity.text} | category={entity.category} | confidence={entity.confidence_score}")
