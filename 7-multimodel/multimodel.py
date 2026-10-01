from openai import OpenAI
from azure.identity import DefaultAzureCredential 
import base64
from azure.identity import get_bearer_token_provider

endpoint = "https://f-ai-901.services.ai.azure.com/openai/v1"
deployment_name = "gpt-5.4"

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