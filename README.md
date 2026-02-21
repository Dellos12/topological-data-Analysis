
# TDA-Telemetry: Industrial Geometry Pipeline 🌀🏭

Este projeto implementa uma pipeline de **Análise de Dados Topológicos (TDA)** e **Geometria de Variedades** para detecção de anomalias em telemetria industrial de alta frequência (NASA Bearing Dataset).

## 🚀 Arquitetura do Sistema

O projeto é dividido em duas camadas principais que se comunicam via **Stream Binário** e **OSC**:

1.  **Cérebro (Python):** Processamento de Homologia Persistente (`Giotto-TDA`), Geometria de Riemann (`Geomstats`) e Deep Learning (`MXNet/MKL`).
2.  **Visualizador (C++):** Renderização generativa em tempo real utilizando `openFrameworks` e GPU Shaders.

## 📁 Estrutura do Repositório

- `data/`: Telemetria bruta e processada (HDF5/Binary).
- `scripts/`: Pipeline de Ingestão, TDA e Deep Learning.
- `src/`: Código-fonte C++ para o visualizador openFrameworks.
- `notebooks/`: Prototipagem de variedades geométricas.

## 🛠️ Pipeline de Execução (Sequência de Campo)

1. **Ingestão Otimizada (Stream-Ingestion):**
   ```bash
   python scripts/ingest_to_h5.py
