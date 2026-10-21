
# 1 - Implementação de chat normal 

### Inicio
- Criar um venv
- `Pip install openia azure credential`

### Autenticação
- Além do DefaultAzureCredential, precisa de um get bearer token, pois para acessar o modelo é necessário configurar essa autenticação

### Client
- usa o endpoint da Azure 
- usa a autenticação

### System Prompt:
- para especificar ao modelo qual comportamento ele deve adotar, qual tom , sua função, e etc. 

### Conversa:
- o papel do individuo + o conteúdo da mensagem 

### Loop:
- adiciono a mensagem do usuário na conversa 
- uso a api do modelo para pegar a resposta do modelo perante a conversa
- e adiciono a resposta do modelo a conversa

---
# 2 - Implementação de chat com agente

### Inicio
- Estar num projeto foundry > Discover > models > escolha um modelo > deploy > definição de instructions > definição de tools > definição de knowledge (files > Save as agent)
    - no YAML fica as definições 
    - Publish > preview web app
    - para continuar no código: selecionar "</> Continue in code"
- biuld agent 
- system prompt
- salvar -> enpoint para usar no código 

### Autenticação
- uso o DefaultAzureCredencial para pegar meu token Azure
- mas não há configuração de token, pois vou bater na porta do projeto Azure 

### Client - PROJETO 
- não vou usar a api do modelo, mas sim um projeto Azure de agente 
- uso do endpoint do projeto
- uso de autenticação (token)

### Client - AGENTE
- para além do projeto, preciso de um client para o modelo, que está dentro do projeto e já não precisa mais de autenticação

`openai_client = project_client.get_openai_client()`

### Conversa:
- estabeleço um id para as mensagens, a cada resposta do modelo, eu mudo o id
- dentro do loop, mando para o modelo a referentecia da ultima mensagem (previous_id), e ele me retorna uma nova refernencia da mensagem atual, que será p previous_id da mensagem seguinte 

---
# 3 - Analise de texto 

### Inicio
- é possivel duas obordagens de implementação aqui:
    - usar um agente genérico e adicionar instrução 
    - ou usar o Azure Language SDK 
        ```code
        client.analyze_sentiment(...)
        client.extract_key_phrases(...)
        client.recognize_entities(...)
        client.detect_language(...)
        ```
### com o Azure Language SDK:
- abrir o portal Azure no resource group e deployar o recurso de Linguagem 
- preparar o .venv
    - usar o requirements.txt já preparado: `python -m pip install -r requirements.txt`
- ou no terminal: `python -m pip install azure-ai-textanalytics azure-identity`
- verificar o IAM do recurso no portal 
- fazer az login
- no terminal: `python -m pip install python-dotenv`

---
# 4 - Speech to text

### Inicio
- é possivel visualizar no playground -> pegar o endpoint de code
- colocar numa variável de ambiente 
- fazer o `pip install azure-cognitiveservices-speech`
- e importar a biblioteca do Azure Cognitive Services Speech

### Client
- usar o endpoint
- e a autenticação em formato de token

### Exemplo de uso
- configurar lingua falada
- habilitar o microfone do computador
- fazer o reconhcedor de audio 
    - qual o microfone
    - client (speech_config e audio_config)
- criar o reconhecedor de audio com os handlers de eventos (recognized e recognizing)
- criar o start e o stop
- evt.result.text -> pega o evento ("reconhecimento"), em formato de texto

---
# 5 - Text to Speech

### Inicio
- pegar o endpoint pelo playground
- fazer o `pip install azure-cognitiveservices-speech`
- e importar a biblioteca do Azure Cognitive Services Speech

### Client
- fazer a configuração com o endpoint e a autenticação em token 

### Uso
- criar um sintetizador pelo recurso
- declarar o texto a ser falado
- pedir ao sintetizador para falar o texto (speak_text_async) e obter o resultado (get)
- verificar o resultado da síntese de fala (result.reason) e tratar possíveis erros

---
# 6 - Speech to speech 
- criação de um agente
- configuração de speech to speech
- uso da api VoiceLive
    - abre canal direto de conversa, ondefaz reconhecimento da fala, processa e faz sintese gerando a resposta em formato de aúdio 


---
# 7 - Multimodel
- no Foundry portal é possivel usar o playground com alguns modelos multimodais disponíveis
- usando a Azure OpenIA Python SDK para analise de imagem:
    - pip install openai
    - você tem o fondry key - modo de autenticação
    - o endpoint do modelo que foi deployado no Foundry portal
    - e o nome do modelo - dado pelo usuário no Foundry portal
    - o client é comporsto pela forma de autenticação e o endpoint 
    - dentro de response: 
        - fica o nome do modelo, com o imput contendo a role e o conteúdo da mensagem 
        - o conteúdo pode ser do tipo "input_text" ou "input_image"


---
# 8 - geração de imagem
- com o modelo deployado no foundry
- o foundry key, endpoint e nome do modelo -> crio o client com a autenticação e o endpoint configurados
- crio um prompt que também pode ser um input do usuário
- e o response é composto pelo nome do modelo, o prompt e a tool principal para tal feito: "image_generation"
- pega o output
- e salva em um arquivo
