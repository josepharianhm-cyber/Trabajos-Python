import collections
import re

ruta = input("Introduce la ruta del archivo de texto (.txt): ")

try:
    with open(ruta, 'r', encoding='utf-8') as f:
        texto = f.read().lower()
        palabras = re.findall(r'\w+', texto)
        total = len(palabras)
        comunes = collections.Counter(palabras).most_common(10)
        
        print(f"\n--- Resultado ---")
        print(f"Total de palabras: {total}")
        print("Las 10 más frecuentes:")
        for palabra, cuenta in comunes:
            print(f"{palabra}: {cuenta} veces")
except FileNotFoundError:
    print("Error: No encontré el archivo. Revisa la ruta.")
