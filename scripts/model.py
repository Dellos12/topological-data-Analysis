
import torch
import torch.nn as nn
import h5py
import numpy as np

class TDA_DeepModel(nn.Module):
    def __init__(self):
        super().__init__()
        # Entrada: Sinais de vibração (CNN) + Entropia TDA (MLP)
        self.cnn = nn.Sequential(
            nn.Conv1d(1, 16, kernel_size=64, stride=16),
            nn.ReLU(),
            nn.Flatten()
        )
        self.topo_mlp = nn.Sequential(
            nn.Linear(2, 16), # H0 e H1
            nn.ReLU()
        )
        self.head = nn.Linear(16 + 256, 1) # Predição de Anomalia

    def forward(self, x_signal, x_topo):
        feat_sig = self.cnn(x_signal)
        feat_topo = self.topo_mlp(x_topo)
        return torch.sigmoid(self.head(torch.cat((feat_sig, feat_topo), dim=1)))

# O treino consumirá do H5 e do tda_pipeline simultaneamente
