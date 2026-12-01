import json
import numpy as np
from pathlib import Path



matriz = np.array ([
    [2020,2021,2022],
    [5434153,5440148,5542932]
])

ruta_raiz =Path(__file__).parent.parent
carpeta_datos = ruta_raiz / "datos"
carpeta_datos.mkdir(parents=True, exist_ok=True)

ruta_json = carpeta_datos / "datos_json"

with open(ruta_json,"w",encoding="utf-8") as archivo:
    json.dump(matriz.tolist(),archivo, indent =4)
    
    
    

'''import json
import numpy as np
from pathlib import Path

ruta_raiz =Path(__file__).parent.parent
ruta_json = ruta_raiz / "datos_json"


assert ruta_json.exists(), f"No se encontro el archivo en : {ruta_json}"

with open(ruta_json, "r", encoding="utf-8") as archivo:
    datos_leidos =json.load(archivo)
    
matriz_recuperada = np.array(datos_leidos)

print (matriz_recuperada)'''

import csv
import json

datos = []

# Lee el archivo CSV original
with open('datos.csv', mode='r', encoding='utf-8') as archivo_csv:
    lector = csv.DictReader(archivo_csv)
    for fila in lector:
        # Convierte los valores de texto a enteros (int)
        datos.append({
            "Año": int(fila["Año"]),
            "Poblacion": int(fila["Poblacion"])
        })

# Guarda el resultado en un nuevo archivo JSON
with open('datos.json', mode='w', encoding='utf-8') as archivo_json:
    json.dump(datos, archivo_json, indent=4)

