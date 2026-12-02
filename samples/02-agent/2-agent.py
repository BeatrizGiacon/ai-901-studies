# Before running the sample:
#    pip install azure-ai-projects>=2.1.0

import os
from pathlib import Path
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient # para criar um client para o projeto

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
endpoint = os.environ["AZURE_PROJECT_ENDPOINT"]
my_agent = os.environ["AZURE_AGENT_NAME"]

#um client que aponta para o projeto em si, não o agente diretamente -> é para acessar recursos do projeto
project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

#busca o agente no serviço: valida que ele existe e retorna os metadados (nome, versao, modelo, instrucoes)
#se o nome estiver errado, o erro aparece aqui, e nao la no meio do chat
agent = project_client.agents.get(agent_name=my_agent)
print(f"Agente recuperado: {agent.name} (versao {agent.version})")

#para acessar o agente em si, usa o project para isso, e configura automaticamente a credencial
#por eu estar usando o projects, eu não precso do token manual para o openia
openai_client = project_client.get_openai_client()

print("Chat iniciado")
print("Digite 'sair' para encerrar\n")

previous_id = None

while True:
    user_input = input("Você: ")
    if user_input.lower() == "sair":
        break

    #ao inves do input e o modelo, aqui é o input + a referencia ao agente
    #o previous id serve para a zure ver a referencia e criar memoria do chat
    response = openai_client.responses.create(
        input=[{"role": "user", "content": user_input}],
        extra_body={"agent_reference": {"name": agent.name, "version": agent.version, "type": "agent_reference"}},
        previous_response_id=previous_id
    )
    previous_id = response.id

    print(f"Response output: {response.output_text}")

