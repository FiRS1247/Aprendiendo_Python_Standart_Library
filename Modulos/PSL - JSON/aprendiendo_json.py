import json

# Dict de Python → string JSON (para enviar por red o guardar en archivo)
datos: dict[str, str | int | list[str]] = {
    "nombre": "Fernando",
    "edad": 22,
    "skills": ["python", "git"],
}

# dump  → escribe en archivo       (dump = volcar)
# dumps → convierte a string       (dumps = dump string)
# load  → lee de archivo           (load = cargar)
# loads → convierte desde string   (loads = load string)

# A string
texto: str = json.dumps(datos)
print(texto)
# '{"nombre": "Fernando", "edad": 23, "skills": ["python", "git"]}'

# Con formato legible
texto: str = json.dumps(datos, indent=4, ensure_ascii=False)

# De string a dict
recuperado = json.loads(texto)
print(recuperado["nombre"])  # Fernando

# A archivo
with open("datos.json", "w", encoding="utf-8") as f:
    json.dump(datos, f, indent=4, ensure_ascii=False)

# De archivo a dict
with open("datos.json", "r", encoding="utf-8") as f:
    recuperado = json.load(f)
