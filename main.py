from pathlib import Path
from groq import Groq

client = Groq() # Puxa automáticamente a API_KEY nas variáveis de ambiente do sistema.

# Função responsável por chamar a IA, dar um prompt com o conteudo do arquivo e retornar a resposta gereda pela IA.
def resume_arquivo(arquivoRecebido):
    chat = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "Você é um assistente responsável por resumir o conteúdo dentro de arquivos de texto."
            },
            {
                "role": "user",
                "content": f"Resuma o seguinte conteúdo: {arquivoRecebido}"
            }
        ],
        model="llama-3.3-70b-versatile"
    )
    resposta_resumo = chat.choices[0].message.content
    return resposta_resumo

# Bloco de repetição de leitura de arquivos e responsável por mandar o conteúdo para a IA resumnir.
while True:
    print("""
======================================================
                 ASSITENTE RESUMIDOR!
======================================================
* Atenção o assitente aceita apenas arquivos .TXT e .PDF!
        """)

    file_path = Path(input("Digite o caminho do arquivo: "))

    # Bloco de verificação do tipo de arquivo dado pelo usuário.
    if file_path.suffix.lower() not in [".pdf", ".txt"]:
        print("O arquivo não é um arquivo de texto!")
        continue
    else:
        print("O arquivo enviado é um arquivo de texto!")

    # Bloco de leitura do arquivo.
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            conteudo = file.read()
            print("Arquivo lido!")
    except UnicodeDecodeError:
        with open(file_path, "r", encoding="latin-1") as file:
            conteudo = file.read()
            print("Arquivoi lido!")
    except FileNotFoundError:
        print("Arquivo não encontado!")
        continue
    except Exception as e:
        print(f"Ocorreu erro {e}")
        continue

    conteudoResumido = resume_arquivo(conteudo) # O conteúdo retorna como parâmetro da função e a IA resume.

    # A partir desse bloco, o conteúdo já foi resumido e o usuário deve nomear o arquivo.
    nomeDoArquivo = input("Como deseja nomear o arquivo do resumo?: ") + ".txt"

    with open(nomeDoArquivo, "w", encoding="utf-8") as file:
        file.write(conteudoResumido)
        print("O arquivo resumido foi salvo com sucesso!")

    while True:
        resposta = input("Deseja continuar? (s/n): ").lower()

        if resposta == "s":
            break  # Sai desse loop e volta pro programa principal.
        elif resposta == "n":
            print("Encerrando...")
            exit()  # Encerra o programa inteiro.
        else:
            print("Digite apenas 's' ou 'n'.")