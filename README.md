# Assitente-Resumidor

## Objetivo
Além de exercitar conhecimentos em python e IA básico. O projeto busca trazer uma ferramenta responsável por resumir textos, facilitando o entendimento de arquivos longos.

## Funcionalidades

- Leitura de arquivos `.txt` e `.pdf`
- Geração de resumo do conteúdo utilizando IA
- Conversão do resumo em um arquivo `.txt` nomeado pelo usuário

## Tecnologia utilizadas
- Python 3.14.2
- groq (API da IA)
- pdfplumber

## Como executar

Antes de tudo, entre no site oficial do [groq](groq.com), crie uma conta, gere uma chave API e a coloque nas variáveis do ambiente do seu sitema. O programa busca automaticamente pela chave API nas variáveis definidas do ambiente, então não é necessário expor sua chave.

1. Clone o repositório
    ```
    git clone https://github.com/ViictorLuis/Assitente-Resumidor
    ```

2. Acesse a pasta
    ```
    cd Assistente-Resumidor
    ```

3. Crie um ambiente virtual
    ```
    python -m venv venv
    ```

- Windows
    ```
    venv\Scripts\Activate
    ```

4. Instale as dependências
    ```
    pip install -r requirements.txt
    ```

5. Execute o projeto
    ```
    python main.py
    ```