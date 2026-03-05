import json
import os
from pathlib import Path

# 1° Lee una variable de entorno llamada "USUARIO_APP" — si no existe que use "invitado" como default

usuario: str = os.environ.get("USUARIO_APP", "invitado")
print(usuario)

# 2° Crea una carpeta llamada reportes usando pathlib si no existe
# __file__ = ruta de este archivo
# .parent  = carpeta donde está el archivo
BASE = Path(__file__).parent
ruta = BASE / "reportes"
ruta.mkdir(parents=True, exist_ok=True)

# print(Path.cwd())  # Te dice en qué carpeta está parado Python ahora mismo
# print(ruta.absolute())  # Te dice la ruta completa donde intentó crear la carpeta

# 3° Dentro de esa carpeta guarda un archivo reporte.json con el contenido
contenido: dict[str, str | list[str]] = {
    "usuario": usuario,
    "acciones": ["login", "ver_dashboard"],
}

ruta_archivo = ruta / "reporte.json"
with open(ruta_archivo, "w", encoding="utf-8") as f:
    json.dump(contenido, f, indent=4, ensure_ascii=False)
