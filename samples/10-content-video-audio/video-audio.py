import os
from pathlib import Path
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
endpoint = os.environ["AZURE_contentUnderstanding_ENDPOINT"]
media_url = os.environ["AZURE_CONTENT_MEDIA_URL"]

credential = DefaultAzureCredential()
client = ContentUnderstandingClient(endpoint=endpoint, credential=credential)


# prebuilt-audioSearch / prebuilt-videoSearch
analyzer_id = "prebuilt-audioSearch"

# Provide an input audio or video file accessible to the service.
inputs = [
    {"url": media_url}
]

# Start analysis (asynchronous long-running operation)
poller = client.begin_analyze(analyzer_id=analyzer_id, inputs=inputs)

# Wait for completion (SDK polls under the hood)
result = poller.result()

# Inspect the structured output (JSON-like objects)
for content in result.contents:
    # Some analyzers may return a transcript and/or extracted fields depending on the analyzer and schema
    print("=== MARKDOWN / TRANSCRIPT (if provided) ===")
    print(getattr(content, "markdown", None))

    print("\n=== EXTRACTED FIELDS ===")
    print(getattr(content, "fields", None))