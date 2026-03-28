# Guía de Uso del Proyecto LaTeX Modular

Este proyecto ha sido generado automáticamente para facilitar la escritura de papers y trabajos académicos.

## 🚀 Inicio Rápido -> Compilar
Ejecuta:
```bash
python build.py
```
Se generará `main.pdf`.

## 📝 Personalización

### 1. Título y Autor
Edita `main.tex`:
```latex
\title{Título del Proyecto}
\author{Tu Nombre}
```

### 2. Contenido
Edita los archivos en `chapters/`.
- `01_intro.tex`, `02_metodologia.tex`, etc.
- No escribas todo en `main.tex`.

### 3. Bibliografía
Edita `references.bib` y añade entradas BibTeX.

### 4. Imágenes
Guarda imágenes en `figures/plots/` e insértalas usando el código de ejemplo en `chapters/03_resultados.tex`.

## 🛠 Solución de Problemas
- **File locked / Error 32**: Cierra el visor de PDF (Adobe, etc.) antes de compilar.
- **Caracteres raros**: Usa codificación UTF-8 siempre.
