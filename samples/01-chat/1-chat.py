import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential # para saber como estou autenticada no ambiente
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
# o client recebe como autenticação, uma resposta de uma função que obtem tokens do M Entra (token provider)
# uma outra opção para o uso de autenticaçao, seria uma api key, mas ela não é a mais segura nas melhores práticas
# o client faz uma requisição para a api do modelo da openIA, e para isso, utiliza o endpoint (url) e uma forma de autenticação

system_prompt = """
Você é um assistente especialista em Azure AI Foundry.
Responda de forma didática e detalhada.
"""
#aqui eu defino o prompt do sistema, como o modelo deve se comportar

conversation = [
    {
        "role": "system",
        "content": system_prompt
    }
]
#aqui eu inicio a conversa com o lado do modelo enfatizando seu papel

print("Chat iniciado")
print("Digite 'sair' para encerrar\n")

while True:
    user_input = input("Você: ")
    if user_input.lower() == "sair":
        break

    conversation.append(
        {
            "role": "user",
            "content": user_input
        }  
    )
    #aqui eu adiono na conversa a parte da mensagem do usuário e seu papel

    response = client.responses.create(
        model=deployment_name,
        input=conversation
    )

    assistant_response = response.output_text
    conversation.append(
        {
            "role": "assistant",
            "content": assistant_response
        }
    )
    #aqui eu adiciono a resposta do modelo baseado no que o usuário tinha enviado

    
    #usa uma rota da api para fazer uma requisição e enviar uma entrada (que seria o input) e obter uma resposta do modelo indicado
    #a resposta é em json extenso e você pode printar apenas o texto de saida 
    print("Chat:", assistant_response)