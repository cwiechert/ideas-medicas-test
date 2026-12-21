"""Arma las figuras del informe a partir de su HTML fuente.

Cada archivo .html de "01 - Informe - figuras" se convierte en un .png del
mismo nombre, con las tipografías de las presentaciones incrustadas. Usa
Microsoft Edge o Google Chrome sin interfaz, igual que armar_presentaciones.py.

Uso, desde la carpeta del proyecto:

    python herramientas/armar_figuras.py

Para cambiar una figura, edite su .html y vuelva a ejecutar este archivo. El
ancho sale de <meta name="ancho" content="..."> en el propio .html; el alto
se mide solo. No edite el .png: se sobrescribe.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from armar_presentaciones import RAIZ, buscar_navegador, fuentes_css  # noqa: E402

FIGURAS = RAIZ / "01 - Informe - figuras"
ESCALA = 2  # píxeles por punto CSS: la imagen se ve nítida en pantallas de alta densidad

# Mide el alto del contenido una vez cargadas las tipografías.
MEDIR = """<script>
document.fonts.ready.then(function () {
  var alto = Math.ceil(document.documentElement.getBoundingClientRect().height);
  document.documentElement.setAttribute("data-alto", alto);
});
</script>"""


def pagina(fuente, medir):
    return "\n".join([
        "<!DOCTYPE html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8">',
        "<style>",
        fuentes_css(),
        "</style>",
        "</head>",
        "<body>",
        fuente,
        MEDIR if medir else "",
        "</body>",
        "</html>",
        "",
    ])


def sin_interfaz(navegador, perfil, *argumentos):
    comando = [
        navegador, "--headless=new", "--disable-gpu", "--no-first-run",
        "--no-default-browser-check", f"--user-data-dir={perfil}",
        "--hide-scrollbars", "--virtual-time-budget=10000", *argumentos,
    ]
    return subprocess.run(comando, check=True, timeout=300, capture_output=True,
                          text=True, encoding="utf-8", errors="replace")


def armar(navegador, html_path):
    fuente = html_path.read_text(encoding="utf-8")
    ancho = re.search(r'<meta name="ancho" content="(\d+)"', fuente)
    if not ancho:
        sys.exit(f'Falta <meta name="ancho" content="..."> en {html_path.name}')
    ancho = int(ancho.group(1))
    png_path = html_path.with_suffix(".png")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        medir = tmp / "medir.html"
        medir.write_text(pagina(fuente, medir=True), encoding="utf-8")
        salida = sin_interfaz(navegador, tmp / "perfil-medir", f"--window-size={ancho},3000",
                              "--dump-dom", medir.as_uri())
        alto = re.search(r'data-alto="(\d+)"', salida.stdout)
        if not alto:
            sys.exit(f"No pude medir el alto de {html_path.name}")
        alto = int(alto.group(1))
        foto = tmp / "foto.html"
        foto.write_text(pagina(fuente, medir=False), encoding="utf-8")
        sin_interfaz(navegador, tmp / "perfil-foto", f"--window-size={ancho},{alto}",
                     f"--force-device-scale-factor={ESCALA}", f"--screenshot={png_path}",
                     foto.as_uri())
    return png_path, ancho, alto


def main():
    navegador = buscar_navegador()
    if not navegador:
        sys.exit("No encontre Edge ni Chrome. Puede indicar la ruta del navegador "
                 "en la variable NAVEGADOR.")
    fuentes = sorted(FIGURAS.glob("*.html"))
    if not fuentes:
        sys.exit(f"No encontre figuras .html en '{FIGURAS.name}'.")
    for html_path in fuentes:
        png_path, ancho, alto = armar(navegador, html_path)
        print(f"PNG ({ancho} x {alto} puntos, escala {ESCALA}): {png_path.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
