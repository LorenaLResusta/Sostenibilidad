"""Crea la carpeta web-pesada: una página de ejemplo con todos los defectos que vas a corregir.

Uso:  python3 crea_web.py
No necesita Internet ni instalar nada. Si la carpeta ya existe, no la toca.
"""
import struct
import sys
from pathlib import Path

DESTINO = Path("web-pesada")


def bmp(ruta, ancho, alto, tono):
    """Escribe una imagen BMP sin comprimir (un degradado con franjas)."""
    relleno = b"\0" * (-ancho * 3 % 4)
    tam = (ancho * 3 + len(relleno)) * alto
    with open(ruta, "wb") as f:
        f.write(b"BM" + struct.pack("<IHHI", 54 + tam, 0, 0, 54))
        f.write(struct.pack("<IiiHHIIiiII", 40, ancho, alto, 1, 24, 0, tam, 2835, 2835, 0, 0))
        for y in range(alto):
            fila = bytearray()
            for x in range(ancho):
                v = (x * 255 // ancho + y * 128 // alto + (x // 60 % 2) * 20) % 256
                fila += bytes((v, (v + tono) % 256, 255 - v))
            f.write(fila + relleno)


def main():
    if DESTINO.exists():
        sys.exit(f"Ya existe la carpeta {DESTINO}: bórrala o cámbiale el nombre")
    DESTINO.mkdir()
    bmp(DESTINO / "portada.bmp", 1920, 1080, 40)
    bmp(DESTINO / "logo.bmp", 800, 800, 120)
    js = "".join(f"function utilidad{i}(valor) {{\n    // función que ninguna página usa\n    return valor * {i};\n}}\n\n"
                 for i in range(4000))
    (DESTINO / "biblioteca.js").write_text(js + "document.title = 'Marjal Digital';\n", encoding="utf-8")
    css = "".join(f".caja-{i} {{\n    margin: {i % 40}px;\n    padding: {i % 30}px;\n}}\n\n" for i in range(2500))
    (DESTINO / "estilos.css").write_text("body { font-family: sans-serif; max-width: 60rem; margin: auto; }\n" + css, encoding="utf-8")
    (DESTINO / "index.html").write_text("""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Cargando...</title>
<link rel="stylesheet" href="estilos.css">
<script src="biblioteca.js"></script>
</head>
<body>
<img src="logo.bmp" width="80">
<h1>Marjal Digital</h1>
<img src="portada.bmp" width="640">
<p>Reparamos, mantenemos y programamos para que tus equipos duren más.</p>
</body>
</html>
""", encoding="utf-8")
    print("Creada la carpeta web-pesada. Ábrela con: python3 -m http.server --directory web-pesada")


if __name__ == "__main__":
    main()
