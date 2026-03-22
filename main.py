from pathlib import Path
from groq import Groq
import pdfplumber

client = Groq()

# Função responsável por chamar a IA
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
    return chat.choices[0].message.content


# Função para ler TXT,
def ler_txt(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            print("Arquivo lido (UTF-8)!")
            return file.read()
    except UnicodeDecodeError:
        with open(file_path, "r", encoding="latin-1") as file:
            print("Arquivo lido (latin-1)!")
            return file.read()


#  Função para ler PDF
def ler_pdf(file_path):
    texto = ""

    try:
        with pdfplumber.open(file_path) as pdf:
            for pagina in pdf.pages:
                conteudo = pagina.extract_text()
                if conteudo:
                    texto += conteudo.strip() + "\n"

        print("PDF lido com sucesso!")
        return texto

    except Exception as e:
        print(f"Erro ao ler PDF: {e}")
        return None


# Loop principal
while True:
    print("""
======================================================
                 ASSITENTE RESUMIDOR!
======================================================
* Atenção o assistente aceita apenas arquivos .TXT e .PDF!
        """)

    file_path = Path(input("Digite o caminho do arquivo: "))

    if file_path.suffix.lower() not in [".pdf", ".txt"]:
        print("O arquivo não é suportado!")
        continue

    # Escolhe automaticamente como ler.
    try:
        if file_path.suffix.lower() == ".txt":
            conteudo = ler_txt(file_path)

        elif file_path.suffix.lower() == ".pdf":
            conteudo = ler_pdf(file_path)

        if not conteudo:
            print("Não foi possível extrair conteúdo do arquivo.")
            continue

    except FileNotFoundError:
        print("Arquivo não encontrado!")
        continue
    except Exception as e:
        print(f"Ocorreu erro: {e}")
        continue

    # Envia para IA.
    conteudoResumido = resume_arquivo(conteudo)

    # Salva o resumo.
    nomeDoArquivo = input("Como deseja nomear o arquivo do resumo?: ") + ".txt"

    with open(nomeDoArquivo, "w", encoding="utf-8") as file:
        file.write(conteudoResumido)
        print("O arquivo resumido foi salvo com sucesso!")

    while True:
        resposta = input("Deseja continuar? (s/n): ").lower()

        if resposta == "s":
            break
        elif resposta == "n":
            print("Encerrando...")
            exit()
        else:
            print("Digite apenas 's' ou 'n'.")