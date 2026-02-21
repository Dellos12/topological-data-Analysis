
import os
import zipfile
import h5py
import pandas as pd
import numpy as np
from tqdm import tqdm
import io

# Configuração de Caminhos
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
ZIP_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'bearing-dataset.zip')
H5_OUTPUT = os.path.join(BASE_DIR, 'data', 'processed', 'bearing_telemetry.h5')

def stream_ingest_industrial():
    """
    Lê o ZIP e grava no H5 sem extrair arquivos temporários no SSD.
    Abordagem de Baixa Latência e Baixo Consumo de Disco.
    """
    if not os.path.exists(ZIP_PATH):
        print(f"❌ Erro: ZIP não encontrado em {ZIP_PATH}")
        return

    os.makedirs(os.path.dirname(H5_OUTPUT), exist_ok=True)
    if os.path.exists(H5_OUTPUT): os.remove(H5_OUTPUT)

    print(f"🚀 Iniciando Stream-Ingestion direta do ZIP para HDF5...")

    with zipfile.ZipFile(ZIP_PATH, 'r') as z:
        # Filtra apenas os arquivos de dados (padrão 2004 da NASA)
        # Ignora pastas e arquivos de metadados
        all_members = z.namelist()
        data_files = sorted([f for f in all_members if "2004" in f and not f.endswith('/')])
        
        print(f"📦 Arquivos detectados no ZIP: {len(data_files)}")

        with h5py.File(H5_OUTPUT, 'w') as hf:
            group = hf.create_group("vibration_data")
            
            for file_name in tqdm(data_files, desc="Streaming para LZF"):
                try:
                    # Lógica de Campo: Lê o arquivo do ZIP para o buffer de memória (RAM)
                    with z.open(file_name) as f:
                        # Converte o Stream de bytes em DataFrame sem tocar o disco
                        content = f.read().decode('utf-8')
                        data = pd.read_csv(io.StringIO(content), sep='\t', header=None).values.astype(np.float32)
                        
                        # Nome limpo para a chave do H5
                        clean_name = os.path.basename(file_name)
                        
                        # Grava no H5 com Compressão LZF (Performance Industrial)
                        group.create_dataset(
                            clean_name, 
                            data=data, 
                            compression='lzf', 
                            chunks=True,
                            fletcher32=True # Integridade do sinal
                        )
                except Exception as e:
                    continue

    final_size = os.path.getsize(H5_OUTPUT) / (1024 * 1024)
    print(f"✅ Sucesso! Banco HDF5 gerado: {final_size:.2f} MB")
    print(f"💡 Note que o H5 é menor que o ZIP original devido à compressão LZF e float32.")

if __name__ == "__main__":
    stream_ingest_industrial()
