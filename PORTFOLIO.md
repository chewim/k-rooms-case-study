# Portfolio (ciudad isométrica) · David Chia

Web estática, sin paso de compilación. Se abre con doble clic en `index.html` (funciona en `file://`) o con cualquier servidor estático.

```
davidchia.es/  (solo la parte del portfolio; la web anterior está en CLAUDE.md)
├── index.html          La ciudad isométrica (entrada)
├── pagopero.html       Caso Pagopero
├── pujobaixo.html      Caso Pujo Baixo
├── k-rooms.html        Caso K Rooms
├── sobre-mi.html       Sobre mí
├── en/                 Versión en inglés: las mismas cinco páginas, generadas (no se editan a mano)
├── css/
│   ├── base.css        Tokens (color, tipografía, medidas), reset y piezas comunes:
│   │                   flecha de volver, botonera inferior (.fab), «¿Seguimos hablando?»,
│   │                   pie, visor, etiquetas de rol, botones y rotador de estado
│   ├── caso.css        Páginas de proyecto: cabecera, galería 4:5, filas de texto,
│   │                   imágenes del cuerpo, cifras, SQL, correo, tabla, siguiente proyecto
│   ├── sobre-mi.css    Solo lo propio de «Sobre mí»
│   └── ciudad.css      La ciudad: colores del dibujo, intro, pins, panel de resumen y tarjetas
├── js/
│   ├── comun.js        Todas las páginas: alternativa de imagen, volver, copiar email,
│   │                   ocultar la botonera al llegar al contacto, rotador
│   ├── caso.js         Páginas de proyecto: flechas de la galería y visor de imágenes
│   └── ciudad/         La ciudad, en cuatro scripts que se cargan en este orden:
│       ├── datos.js    Textos de los tres proyectos (si cambia un texto, se cambia aquí)
│       ├── iso.js      Motor isométrico: coordenadas 3D → trazos SVG
│       ├── escena.js   Edificios, personas, coche, calles y animación de entrada
│       └── ui.js       Pins, tarjetas, cámara (zoom), panel de resumen y enlace #proyecto
├── img/                Imágenes por proyecto (avatar.jpg en la raíz)
├── video/              Vídeos de Pagopero (anuncio), K Rooms (flujo de asignación) y Pujo Baixo (cómo funciona)
└── herramientas/       Generador del inglés, traducciones, y generadores de capturas y mockups
                        (originales/ no está en git: el repo es público; vive solo en el Mac de David)
```

## Reglas

- **Una sola fuente por dato.** Los textos de la ciudad viven en `js/ciudad/datos.js`. Los de cada caso, en su HTML.
- **Colores y medidas, solo en `css/base.css`** (tokens con modo oscuro). Cada página fija su acento con `<body class="p-…">`.
- **No se inventan textos**: salen de davidchia.es, de la investigación de Pujobaixo, del caso de K Rooms y de la documentación de Pagopero.
- **Nombres reales anonimizados** en todas las capturas (por ejemplo, «Marta R.» y «Jordi P.»).
- **Los originales** (la captura de la landing de pujobaixo.cat, otras capturas que mandó David y su foto) se guardan en `herramientas/originales/`, para poder regenerar las piezas sin pedirlos otra vez. **Esa carpeta está en `.gitignore`**: el repositorio es público y ahí hay capturas sin anonimizar.

## Inglés (en/)

Las páginas en castellano son la fuente; las de `en/` se generan a partir de ellas.

- **Textos de las páginas:** cada página tiene su tabla en `herramientas/traducciones/<página>.json` («castellano»: «inglés»). Los textos que se repiten en todas (navegación, cierre, pie) están en `comun.json`.
- **Textos de la ciudad** (chips, resumen, interfaz): en `js/ciudad/datos.js`, los dos idiomas juntos con `T("castellano", "inglés")`.
- **Generar:** después de cambiar una página en castellano, se actualiza su tabla y se ejecuta `python3 herramientas/generar-ingles.py`. Avisa de los textos que siguen sin traducir.
- **Rutas:** las páginas de `en/` llevan `<base href="../">`, así que usan los mismos `css/`, `js/`, `img/` y `video/`. Sus enlaces internos van a `en/…`.
- **Lo que no se traduce:**
  - Los textos de los productos (Pagopero en castellano, Pujobaixo y K Rooms en catalán) se mantienen tal cual, con la traducción entre paréntesis cuando hace falta.
- **Origen de los textos en inglés:** los de K Rooms y del CV vienen de davidchia.es/en. El resto (Pagopero, Pujo Baixo, la ciudad) es traducción de Claude a partir del castellano, pendiente de revisión de David.

## Publicar en davidchia.es

Desde 2026-11-25 este repositorio es la única fuente (como Pujobaixo): se edita aquí y GitHub Pages publica la rama `main`. Ya no hay copia aparte ni `publicar.sh`.

1. `git pull` antes de empezar.
2. Editar. Si cambia un texto en castellano: actualizar su tabla y `python3 herramientas/generar-ingles.py`.
3. Si se tocan `css/` o `js/`: `scripts/bump-version.sh` (el móvil no mezcla HTML nuevo con estilos viejos en caché).
4. Probar en local (`python3 -m http.server 8790`), commit.
5. Subir: solo con el visto bueno de David, en ese momento: `git push origin main`.

La medición (`analytics.js`, GoatCounter) ya está en el HTML de las páginas; no hay que añadirla.
