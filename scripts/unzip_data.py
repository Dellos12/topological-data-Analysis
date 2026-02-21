
import zipfile
import os

# Caminhos Absolutos
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
ZIP_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'bearing-dataset.zip')
EXTRACT_DIR = os.path.join(BASE_DIR, 'data', 'raw', 'extracted')

def start_extraction():
    if not os.path.exists(ZIP_PATH):
        print(f"❌ Erro: Arquivo ZIP não encontrado em {ZIP_PATH}")
        return

    print(f"📦 Extraindo dataset em: {EXTRACT_DIR}...")
    os.makedirs(EXTRACT_DIR, exist_ok=True)

    with zipfile.ZipFile(ZIP_PATH, 'r') as zip_ref:
        # Extrai tudo para a pasta 'extracted'
        zip_ref.extractall(EXTRACT_DIR)
    
    print("✅ Extração concluída com sucesso!")
    
    # Listar o que foi extraído para conferência
    print("\nConteúdo da pasta 'extracted':")
    print(os.listdir(EXTRACT_DIR))

if __name__ == "__main__":
    start_extraction()
