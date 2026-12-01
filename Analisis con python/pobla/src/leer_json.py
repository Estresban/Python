from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json

archivo = Path(__file__).resolve().parent.parent / "datos/poblacion.xlsx"

df = pd.read_excel(archivo, header=None)

matriz = np.array([
    df.iloc[7, 1:26],
    df.iloc[2096, 1:26] 
], dtype=int)

np.set_printoptions(suppress=True, precision=0)
print("MATRIZ DE DATOS")
print(matriz)
print("\nDimensiones:", matriz.shape)

# Ruta de salida y guardado
ruta_json = Path(__file__).resolve().parent.parent / "datos/poblacionCLM2.json"

with open(ruta_json, "w", encoding="utf-8") as f:
    json.dump(matriz.tolist(), f, indent=4)
