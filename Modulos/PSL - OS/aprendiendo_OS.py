import os

# Variables de entorno — así guardas contraseñas y API keys sin hardcodearlas
os.environ.get("DATABASE_URL")  # Lee una variable, None si no existe
os.environ.get("API_KEY", "default")  # Con valor default si no existe

# Saber en qué sistema operativo estás corriendo
os.name  # "nt" = Windows, "posix" = Linux/Mac

# Correr comandos del sistema (lo verás mucho en automatización)
os.system("cls")  # Limpia terminal en Windows
os.system("clear")  # Limpia terminal en Linux/Mac
