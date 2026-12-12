import re
from pathlib import Path

# Ajustá esta ruta si tus archivos están en otro lado
LOCALES_DIR = Path("src/linecast/locales")  # o donde estén

# El texto provisorio (en inglés) para la nueva clave
PROVISIONAL = "toggle dew point"

for path in LOCALES_DIR.glob("*"):
    if not path.is_file():
        continue

    text = path.read_text(encoding="utf-8")

    # Busca la línea de help_quit y captura su indentación
    match = re.search(r'^(\s*)"help_quit":\s*".*?",?\s*$', text, re.MULTILINE)
    if not match:
        print(f"⚠️  No encontré help_quit en {path.name}")
        continue

    indent = match.group(1)
    # Construye la nueva línea con la misma indentación
    new_line = f'{indent}"help_dew": "{PROVISIONAL}",\n'

    # Inserta la nueva línea justo después de help_quit
    end = match.end()
    new_text = text[:end] + "\n" + new_line.rstrip("\n") + text[end:]

    # Solo escribe si la clave no existía ya
    if '"help_dew"' not in text:
        path.write_text(new_text, encoding="utf-8")
        print(f"✅ {path.name}: agregado")
    else:
        print(f"⏭️  {path.name}: ya tenía la clave")
