import re

modelos = ["llama3", "phi4", "mistral"]

for modelo in modelos:
    archivo = f"dataset_{modelo}.csv"
    
    contenido = None
    for enc in ["utf-8-sig", "utf-8", "latin-1", "cp1252"]:
        try:
            with open(archivo, "r", encoding=enc, errors="strict") as f:
                contenido = f.read()
            print(f"{modelo}: leído con {enc}")
            break
        except:
            continue
    
    if contenido is None:
        print(f"{modelo}: no se pudo leer")
        continue
    
    # Limpiar códigos ANSI del terminal de Ollama
    contenido = re.sub(r'\x1B\[[0-9;]*[A-Za-z]', '', contenido)
    contenido = re.sub(r'\x1B\[K', '', contenido)
    contenido = re.sub(r'[\x00-\x08\x0E-\x1F\x7F]', '', contenido)
    contenido = contenido.strip()
    
    # Guardar como UTF-8 sin BOM
    with open(f"dataset_{modelo}_fix.csv", "w", encoding="utf-8", newline="") as f:
        f.write(contenido)
    
    print(f"Guardado: dataset_{modelo}_fix.csv")