import json

# 1° Tienes esta lista de tareas en tu código:

tareas: list[dict[str, int | str]] = [
    {"id": 1, "titulo": "Aprender json", "completada": False},
    {"id": 2, "titulo": "Hacer ejercicio", "completada": True},
    {"id": 3, "titulo": "Leer 30 minutos", "completada": False},
]

# 2° Guárdalas en un archivo tareas.json

with open("tareas.json", "w", encoding="utf-8") as f:
    json.dump(tareas, f, indent=4, ensure_ascii=False)

# 3° Léelas de vuelta desde el archivo
with open("tareas.json", "r", encoding="utf-8") as f:
    tarea = json.load(f)

# 4° Imprime solo las tareas no completadas

for t in tarea:
    if not t["completada"]:
        print(t["titulo"])
