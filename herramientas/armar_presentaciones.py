"""Arma las presentaciones locales a partir de las láminas de cada proyecto.

Para cada carpeta en "02 - Proyectos" que tenga laminas/deck.json, genera:

- "<carpeta> - presentacion.html": un solo archivo, sin conexión a internet,
  con las fuentes incrustadas. Se abre con doble clic en el navegador.
- "<carpeta> - presentacion.pdf": una página por lámina, si encuentra
  Microsoft Edge o Google Chrome.

Uso, desde la carpeta del proyecto:

    python herramientas/armar_presentaciones.py            # HTML y PDF
    python herramientas/armar_presentaciones.py --sin-pdf  # solo HTML

Para cambiar una presentación, edite laminas/slides/*.html (el orden está en
laminas/deck.json y los estilos en laminas/deck.css) y vuelva a ejecutar este
archivo. No edite el HTML generado: se sobrescribe.
"""
import base64
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PROYECTOS = RAIZ / "02 - Proyectos"
TIPOGRAFIAS = Path(__file__).resolve().parent / "tipografias"

# Subconjunto latino de Google Fonts: cubre todo el español.
LATIN = ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
         "U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, "
         "U+2212, U+2215, U+FEFF, U+FFFD")
FUENTES = [
    ("Space Grotesk", "SpaceGrotesk-latin.woff2", "300 700"),
    ("Inter", "Inter-latin.woff2", "400 600"),
]

VISOR_CSS = """
html,body{margin:0;padding:0;background:#0b1115;}
body{overflow:hidden;}
.deck{position:fixed;inset:0;}
.deck>section{position:absolute;top:0;left:0;width:1920px;height:1080px;overflow:hidden;transform-origin:0 0;display:none;}
.deck>section.activa{display:flex;}
.contador{position:fixed;right:18px;bottom:14px;font:15px/1 Inter,Arial,sans-serif;color:#C9D6D3;background:rgba(20,35,43,.75);padding:7px 11px;border-radius:6px;opacity:0;transition:opacity .25s;pointer-events:none;}
.contador.visible{opacity:1;}
@media print{
  @page{size:1920px 1080px;margin:0;}
  html,body{background:none;overflow:visible;}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact;}
  .deck{position:static;}
  .deck>section{position:relative;display:flex !important;transform:none !important;}
  .deck>section:not(:last-child){break-after:page;}
  .contador{display:none;}
}
"""

VISOR_JS = """
(function(){
  var laminas=[].slice.call(document.querySelectorAll('.deck>section'));
  var contador=document.querySelector('.contador');
  var actual=0, ocultar=null;
  function ajustar(){
    var k=Math.min(innerWidth/1920, innerHeight/1080);
    var x=(innerWidth-1920*k)/2, y=(innerHeight-1080*k)/2;
    laminas.forEach(function(l){l.style.transform='translate('+x+'px,'+y+'px) scale('+k+')';});
  }
  function avisar(){
    contador.classList.add('visible');
    clearTimeout(ocultar);
    ocultar=setTimeout(function(){contador.classList.remove('visible');},1800);
  }
  function mostrar(n){
    actual=Math.max(0,Math.min(laminas.length-1,n));
    laminas.forEach(function(l,i){l.classList.toggle('activa',i===actual);});
    contador.textContent=(actual+1)+' / '+laminas.length+'   ·   ← →  cambiar   ·   F  pantalla completa';
    history.replaceState(null,'','#'+(actual+1));
    avisar();
  }
  document.querySelectorAll('a[href^="http"]').forEach(function(a){a.target='_blank';a.rel='noopener';});
  addEventListener('resize',ajustar);
  addEventListener('mousemove',avisar);
  addEventListener('keydown',function(e){
    var k=e.key;
    if(k==='ArrowRight'||k==='ArrowDown'||k==='PageDown'||k===' '||k==='Enter'){mostrar(actual+1);e.preventDefault();}
    else if(k==='ArrowLeft'||k==='ArrowUp'||k==='PageUp'||k==='Backspace'){mostrar(actual-1);e.preventDefault();}
    else if(k==='Home'){mostrar(0);}
    else if(k==='End'){mostrar(laminas.length-1);}
    else if(k==='f'||k==='F'){
      if(!document.fullscreenElement){document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen();}
      else{document.exitFullscreen();}
    }
  });
  document.addEventListener('click',function(e){
    if(e.target.closest('a'))return;
    mostrar(e.clientX<innerWidth/3?actual-1:actual+1);
  });
  var inicioX=null;
  addEventListener('touchstart',function(e){inicioX=e.touches[0].clientX;},{passive:true});
  addEventListener('touchend',function(e){
    if(inicioX===null)return;
    var d=e.changedTouches[0].clientX-inicioX;
    if(Math.abs(d)>40){mostrar(d<0?actual+1:actual-1);}
    inicioX=null;
  });
  var h=parseInt(location.hash.slice(1),10);
  ajustar();
  mostrar(isNaN(h)?0:h-1);
})();
"""


AVISO_FUENTES = (
    "/* Tipografias incrustadas (subconjunto latino), con licencia SIL Open Font License 1.1: "
    "https://scripts.sil.org/OFL. "
    "Inter: Copyright 2020 The Inter Project Authors (https://github.com/rsms/inter). "
    "Space Grotesk: Copyright 2020 The Space Grotesk Project Authors "
    "(https://github.com/floriankarsten/space-grotesk). "
    "Texto completo en herramientas/tipografias. */"
)


def fuentes_css():
    reglas = [AVISO_FUENTES]
    for familia, archivo, peso in FUENTES:
        datos = base64.b64encode((TIPOGRAFIAS / archivo).read_bytes()).decode("ascii")
        reglas.append(
            "@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:swap;"
            "src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s;}"
            % (familia, peso, datos, LATIN))
    return "\n".join(reglas)


def armar_html(carpeta):
    laminas = carpeta / "laminas"
    deck = json.loads((laminas / "deck.json").read_text(encoding="utf-8"))
    estilos = (laminas / "deck.css").read_text(encoding="utf-8")
    secciones = []
    for nombre in deck["order"]:
        secciones.append((laminas / "slides" / f"{nombre}.html").read_text(encoding="utf-8").strip())
    titulo = html.escape(deck.get("title", carpeta.name))
    pagina = "\n".join([
        "<!DOCTYPE html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{titulo}</title>",
        "<!-- Generado por herramientas/armar_presentaciones.py a partir de laminas/. "
        "No editar a mano: se sobrescribe. -->",
        "<style>",
        fuentes_css(),
        estilos,
        VISOR_CSS,
        "</style>",
        "</head>",
        "<body>",
        '<main class="deck">',
        "\n".join(secciones),
        "</main>",
        '<div class="contador" aria-hidden="true"></div>',
        "<script>" + VISOR_JS + "</script>",
        "</body>",
        "</html>",
        "",
    ])
    destino = carpeta / f"{carpeta.name} - presentacion.html"
    destino.write_text(pagina, encoding="utf-8", newline="\n")
    return destino, len(secciones)


def buscar_navegador():
    candidatos = [
        os.environ.get("NAVEGADOR"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for c in candidatos:
        if c and os.path.isfile(c):
            return c
    for nombre in ("msedge", "google-chrome", "chromium", "chromium-browser", "chrome"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    return None


def imprimir_pdf(navegador, html_path):
    pdf_path = html_path.with_suffix(".pdf")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        comando = [
            navegador, "--headless=new", "--disable-gpu", "--no-first-run",
            "--no-default-browser-check", f"--user-data-dir={perfil}",
            "--no-pdf-header-footer", "--print-to-pdf-no-header",
            "--virtual-time-budget=10000", f"--print-to-pdf={pdf_path}",
            html_path.as_uri(),
        ]
        subprocess.run(comando, check=True, timeout=300, capture_output=True)
    return pdf_path


def main():
    sin_pdf = "--sin-pdf" in sys.argv[1:]
    navegador = None if sin_pdf else buscar_navegador()
    if not sin_pdf and not navegador:
        print("No encontre Edge ni Chrome: armo solo el HTML. "
              "Puede indicar la ruta del navegador en la variable NAVEGADOR.")
    carpetas = sorted(p.parent.parent for p in PROYECTOS.glob("*/laminas/deck.json"))
    if not carpetas:
        sys.exit("No encontre laminas/deck.json dentro de '02 - Proyectos'.")
    for carpeta in carpetas:
        html_path, n = armar_html(carpeta)
        print(f"HTML ({n} laminas): {html_path.relative_to(RAIZ)}")
        if navegador:
            pdf_path = imprimir_pdf(navegador, html_path)
            print(f"PDF: {pdf_path.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
