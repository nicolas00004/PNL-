import pandas as pd
import re

# 1. Cargar los datos (asumiendo que descargaste 'train.csv' de Kaggle)
# Enlace de la competición: https://www.kaggle.com/competitions/pln-uja-practica-final [cite: 41]
df = pd.read_csv('train.csv')

def limpieza_basica(texto):
    # Eliminar URLs
    texto = re.sub(r'http\S+', '[URL]', texto)
    # Eliminar menciones de usuario
    texto = re.sub(r'@\w+', '[USER]', texto)
    # Convertir a minúsculas
    texto = texto.lower()
    return texto

# Aplicar limpieza
df['content_clean'] = df['content'].apply(limpieza_basica)

# Ver distribución de clases (P, N, NEU, NONE)
print(df['label'].value_counts())