# Fuentes de los materiales gratis

Jekyll (GitHub Pages) no publica esta carpeta porque empieza con `_`.

Cada material tiene su carpeta `_fuentes/<slug>/` con:
- `plantilla.html`: diseño del PDF (tamaño carta).
- `contenido.js`: textos de las casillas y del ejemplo (si aplica).
- `landing.html`: página de descarga.

Para regenerar el PDF, las vistas previas y la landing en `materiales/<slug>/`:

```
node _fuentes/build.js <slug>
python3 _fuentes/campos_pdf.py <slug>   # agrega los campos rellenables
```

Después, en `index.html` agrega `landing:"materiales/<slug>/"` al material en la lista MATERIALES.
