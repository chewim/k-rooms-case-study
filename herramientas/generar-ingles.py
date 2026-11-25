#!/usr/bin/env python3
"""Genera la versión en inglés (en/) a partir de las páginas en castellano.

Las páginas en castellano son la fuente. Cada una tiene su tabla de traducción en
herramientas/traducciones/<página>.json: {"texto en castellano": "texto en inglés"};
los textos comunes a todas (navegación, cierre, pie) están en comun.json.
Si cambias un texto en castellano, añade o corrige su traducción y vuelve a ejecutar:

    python3 herramientas/generar-ingles.py

El script avisa de los textos que siguen sin traducir. La ciudad (textos de los
proyectos y de la interfaz) se traduce en js/ciudad/datos.js, no aquí.
"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TABLAS = RAIZ / "herramientas" / "traducciones"
PAGINAS = ["index.html", "pagopero.html", "pujobaixo.html", "k-rooms.html", "sobre-mi.html"]
# Enlaces externos que tienen versión en inglés
EXTERNOS = {"https://www.davidchia.es/assets/cv-es.pdf": "https://www.davidchia.es/assets/cv-en.pdf",
            "https://www.davidchia.es/k-rooms-completo.html": "https://www.davidchia.es/en/k-rooms-completo.html"}

def segmentos(html):
    """Textos visibles y atributos de texto (alt, aria-label, content, title)."""
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S)
    out = [m.group(1).strip() for m in re.finditer(r">([^<>]+)<", html) if re.search(r"[A-Za-zÁÉÍÓÚáéíóúñ]", m.group(1))]
    out += re.findall(r'(?:alt|aria-label|content|title)="([^"]+)"', html)
    return list(dict.fromkeys(x for x in out if x))

def generar(pagina):
    es = (RAIZ / pagina).read_text()
    tabla = json.loads((TABLAS / "comun.json").read_text())        # textos de todas las páginas
    tabla.update(json.loads((TABLAS / (pagina + ".json")).read_text()))
    en = es.replace('<html lang="es">', '<html lang="en">', 1)
    # Mismos archivos de estilo, código e imágenes: la página en inglés mira a la raíz
    en = en.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">', 1)
    # Enlaces entre páginas: a su versión en inglés
    for p in PAGINAS:
        en = re.sub(r'href="%s(#[^"]*)?"' % re.escape(p), lambda m, p=p: 'href="en/%s%s"' % (p, m.group(1) or ""), en)
    # Anclas internas (#capítulo): con <base href="../"> apuntarían a la portada en castellano;
    # se reescriben a la propia página, y el navegador solo se desplaza (no recarga)
    en = re.sub(r'href="#([^"]+)"', lambda m: 'href="en/%s#%s"' % (pagina, m.group(1)), en)
    # Selector de idioma: ENG activo, ESP enlaza a la misma página en castellano
    en = re.sub(r'<nav class="lang" aria-label="Idioma">.*?</nav>',
                '<nav class="lang" aria-label="Language"><a class="lang__item" href="%s" hreflang="es" lang="es">ESP</a>'
                '<span class="lang__sep" aria-hidden="true">/</span><span class="lang__item is-active" aria-current="true">ENG</span></nav>' % pagina,
                en, flags=re.S)
    for a_, b_ in EXTERNOS.items(): en = en.replace(a_, b_)
    # Textos: de los más largos a los más cortos, para no pisar frases que contienen otras
    for a in sorted(tabla, key=len, reverse=True):
        b = tabla[a]
        en = re.sub(r"(>\s*)" + re.escape(a) + r"(\s*<)", lambda m: m.group(1) + b + m.group(2), en)
        en = en.replace('="%s"' % a, '="%s"' % b)
    (RAIZ / "en").mkdir(exist_ok=True)
    (RAIZ / "en" / pagina).write_text(en)
    faltan = [s for s in segmentos(es) if s not in tabla]
    return faltan

if __name__ == "__main__":
    total = 0
    for p in PAGINAS:
        faltan = generar(p)
        total += len(faltan)
        print(f"en/{p}: {'traducida' if not faltan else str(len(faltan)) + ' textos sin traducir'}")
        for s in faltan: print("   ·", s[:110])
    sys.exit(1 if total else 0)
