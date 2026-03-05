from pathlib import Path

# Leer y escribir sin open()
# pathlib tiene atajos que evitan el with open() para casos simples:

ruta = Path(__file__).parent / "notas.txt"

# Escribir — equivale a open("w")
ruta.write_text("hola mundo", encoding="utf-8")

# Leer — equivale a open("r")
contenido = ruta.read_text(encoding="utf-8")

# Binario (imágenes, PDFs)
ruta.write_bytes(b"\x89PNG...")
datos = ruta.read_bytes()
