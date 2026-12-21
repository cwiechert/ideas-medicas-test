# Herramientas

## armar_presentaciones.py

Arma las presentaciones de los proyectos a partir de sus láminas. Solo usa Python 3, sin paquetes extra.

Uso, desde la carpeta raíz del proyecto:

```
python herramientas/armar_presentaciones.py            # HTML y PDF
python herramientas/armar_presentaciones.py --sin-pdf  # solo HTML
```

Para cada carpeta de `02 - Proyectos` que tenga `laminas/deck.json`, escribe dos archivos junto a la carpeta `laminas`:

- `<proyecto> - presentacion.html`: un solo archivo, que funciona sin internet y trae las tipografías incrustadas. Se abre con doble clic.
- `<proyecto> - presentacion.pdf`: una página por lámina, de 1920 × 1080 píxeles.

Los dos se sobrescriben cada vez que corre el script, así que no se editan a mano.

### Cómo cambiar una presentación

1. Editar la lámina en `laminas/slides/<nombre>.html`. Cada lámina es una etiqueta `<section>`.
2. Para agregar, quitar o reordenar láminas, editar la lista `order` de `laminas/deck.json`. Los estilos están en `laminas/deck.css`.
3. Volver a correr el script y revisar el PDF: si una lámina tiene demasiado texto, se sale de la página.

### Cómo se usa el HTML

- Avanzar: flecha derecha o abajo, espacio, Enter o Av Pág.
- Retroceder: flecha izquierda o arriba, Retroceso o Re Pág.
- Inicio y Fin van a la primera y a la última lámina. F activa o quita la pantalla completa.
- Un clic en el tercio izquierdo retrocede, y en el resto avanza. En pantallas táctiles, deslizar.
- El número de la lámina queda en la dirección, por ejemplo `#5`, y sirve para volver a ella.
- Los enlaces se abren en una pestaña nueva.

### PDF

El script imprime el HTML con Microsoft Edge o Google Chrome, sin abrir ventana. Si no encuentra ninguno, arma solo el HTML. Para usar otro navegador basado en Chromium, poner su ruta en la variable de entorno `NAVEGADOR`.

## armar_figuras.py

Arma las figuras del informe. Convierte cada `.html` de `01 - Informe - figuras` en un `.png` del mismo nombre, con las mismas tipografías y el mismo navegador que las presentaciones.

```
python herramientas/armar_figuras.py
```

El ancho de cada figura sale de `<meta name="ancho" content="...">` en su `.html`, y el alto se mide solo. La imagen sale al doble de resolución, para que se vea nítida. El `.png` se sobrescribe cada vez, así que no se edita a mano.

## tipografias/

Subconjunto latino de Inter y Space Grotesk en formato WOFF2, descargado de Google Fonts. Alcanza para todos los caracteres de las láminas y de las figuras.

Ambas tienen la licencia SIL Open Font License 1.1, que permite usarlas, incrustarlas y redistribuirlas, pero no venderlas solas. Si se comparten los archivos de fuentes, deben ir con su licencia: [Inter-OFL.txt](tipografias/Inter-OFL.txt) y [SpaceGrotesk-OFL.txt](tipografias/SpaceGrotesk-OFL.txt). Ninguna de las dos reserva su nombre, así que el subconjunto puede seguir llamándose igual. Cada HTML generado lleva el aviso de copyright y licencia en un comentario de su CSS.
