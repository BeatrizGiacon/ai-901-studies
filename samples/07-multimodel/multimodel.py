import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential 
import base64
from azure.identity import get_bearer_token_provider

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://ai.azure.com/.default"
)

client = OpenAI(
    base_url=endpoint,
    api_key=token_provider
)

image_path = "./" + input("Enter the image file name: ")
with open(image_path, "rb") as f:
    image = base64.b64encode(f.read()).decode("utf-8")

prompt_text = input("Enter the prompt text: ")


response = client.responses.create(
    model=deployment_name,  # your deployment name 
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": prompt_text},
                {"type": "input_image", "image_url": "data:image/png;base64," + image}
            ],
        }
    ],
)

print(response.output[0].content[0].text)