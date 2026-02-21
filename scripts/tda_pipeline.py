
import h5py
import numpy as np
import os
from gtda.time_series import TakensEmbedding
from gtda.homology import VietorisRipsPersistence
from gtda.diagrams import PersistenceEntropy
from telemetry_bridge import TelemetryBridge

class TDAPipeline:
    def __init__(self, h5_path):
        self.h5_path = h5_path
        self.embedder = TakensEmbedding(dimension=3, time_delay=10, stride=1)
        self.homology = VietorisRipsPersistence(homology_dimensions=[0, 1], n_jobs=-1)
        self.entropy = PersistenceEntropy()
        self.bridge = TelemetryBridge()

    def run_step(self, key, out_bin):
        with h5py.File(self.h5_path, 'r') as hf:
            signal = hf['vibration_data'][key][:, 0]
        
        # 1. Takens (Nuvem de Pontos)
        points = self.embedder.fit_transform(signal[None, :])
        # 2. Topologia (Entropia)
        diags = self.homology.fit_transform(points)
        h0, h1 = self.entropy.fit_transform(diags)

        # 3. Export Binário (Rápido para C++)
        with open(out_bin, "wb") as f:
            f.write(points.astype(np.float32).tobytes())
        
        # 4. Telemetria OSC
        self.bridge.send_metrics(h0, h1)
        self.bridge.trigger_sync(key)
        return h0, h1

if __name__ == "__main__":
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
    BASE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
    
    H5_FILE = os.path.join(BASE_DIR, 'data', 'processed', 'bearing_telemetry.h5')
    OUT_BIN = os.path.join(BASE_DIR, 'data', 'processed', 'of_stream.bin')
    
    print(f"🔎 Verificando banco HDF5 em: {H5_FILE}")
    
    if os.path.exists(H5_FILE):
        try:
            pipe = TDAPipeline(H5_FILE)
            
            with h5py.File(H5_FILE, 'r') as hf:
                all_keys = sorted(list(hf['vibration_data'].keys()))
                if not all_keys:
                    print("❌ Erro: O grupo 'vibration_data' esta vazio.")
                    exit()
                first_key = all_keys[0]
            
            print(f"📊 processando TDA para o frame: {first_key}")
            
            points, topo_feat = pipe.run_step(first_key, OUT_BIN)
            
            print(f"✅ Sucesso! Entropia Topológica (H0, H1): {topo_feat}")
            print(f"💾 Binário de visualização gerado em: {OUT_CSV if 'OUT_CSV' in locals() else OUT_BIN}")

        except Exception as e:
            print(f"💥 Erro durante a execução: {e}")
            import traceback
            traceback.print_exc()
    else:
        print(f"❌ Erro: Arquivo {H5_FILE} não encontrado.")
    