import os
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()
endpoint = os.getenv("AZURE_contentUnderstanding_ENDPOINT")

credential = DefaultAzureCredential()
client = ContentUnderstandingClient(endpoint=endpoint, credential=credential)

# especifica o tipo de analisador e informa o pdf a ser lido
analyzer_id = "prebuilt-invoice"
inputs = [
    {"url": "https://github.com/Azure-Samples/azure-ai-content-understanding-python/raw/refs/heads/main/data/invoice.pdf"}
]

# começa a anlise com o id e o input; e o poller espera o resultado
poller = client.begin_analyze(analyzer_id=analyzer_id, inputs=inputs) 
result = poller.result() 

#há muitas respostas, dentre elas um markdown e campos estruturados
for content in result.contents:
    print(content.markdown)
    print(content.fields)