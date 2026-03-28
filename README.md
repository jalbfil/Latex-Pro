# 📄 Ecosistema LaTeX para Trabajos Académicos

Este repositorio contiene herramientas y plantillas optimizadas para la creación de papers, trabajos de máster y proyectos técnicos utilizando **LaTeX**. Está diseñado para ofrecer una estética premium, modularidad y facilidad de compilación.

## 📂 Estructura del Repositorio

El repositorio se divide en dos secciones principales:

### 1. 🎓 Ejemplo de Plantilla de LaTeX
Ubicación: `Ejemplo de plantilla de latex/`

Un proyecto completo y funcional sobre el "Análisis del CrossFit en España". Sirve como referencia para ver cómo organizar:
- **Portadas profesionales** con colores institucionales.
- **División por capítulos** (`\input{chapters/...}`).
- **Bibliografía** gestionada con `biblatex` e `ieee`.
- **Figuras y Tablas** con formato académico.

### 2. ⚡ LaTeX Pro (Generador de Proyectos)
Ubicación: `Latex_pro/`

Un sistema avanzado para iniciar proyectos nuevos desde cero rápidamente.
- **`scaffold_paper.py`**: Script de Python que genera automáticamente una estructura de carpetas limpia y profesional (`mi_paper_pro`).
- **`build.py`**: Compilador inteligente incluido en cada proyecto generado. Se encarga de ejecutar PDFLaTeX y Biber las veces necesarias, manejando bloqueos de archivos (WinError 32).
- **Formatos preconfigurados**: Incluye estilos para diagramas de flujo (TikZ), tablas profesionales (`booktabs`) y bibliografía.

---

## 🚀 Guía de Inicio Rápido

### Para crear un nuevo trabajo:
1. Navega a la carpeta `Latex_pro`.
2. Ejecuta el generador:
   ```bash
   python scaffold_paper.py
   ```
3. Entra en la nueva carpeta `mi_paper_pro`.
4. Edita `main.tex` para poner el título y tus datos (sustituyendo los placeholders `Nombre_1 Apellido_1`).
5. Escribe tu contenido en los archivos de la carpeta `chapters/`.
6. Compila el PDF ejecutando:
   ```bash
   python build.py
   ```

---

## 🛠 Requisitos y Recomendaciones

- **Distribución LaTeX**: Se recomienda [TeX Live](https://www.tug.org/texlive/) o [MiKTeX](https://miktex.org/).
- **Python 3.x**: Necesario para ejecutar los scripts de automatización (`scaffold` y `build`).
- **Editor**: Recomendamos [VS Code](https://code.visualstudio.com/) con la extensión [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop).

---

## 🎨 Características de Diseño
- **Paleta de Colores**: Basada en azules corporativos y dorados de acento (`PrimaryBlue`, `AccentGold`).
- **Tipografía**: Combinación de `mathptmx` (Times), `helvet` (Sans) y `beramono` (Monospace).
- **Modularidad**: Estructura pensada para trabajos largos donde cada sección está aislada, facilitando la colaboración y el orden.

---
> [!TIP]
> **Consejo para Compilación en Windows**: Si recibes un error de "Acceso denegado" al compilar, asegúrate de cerrar el archivo PDF en lectores como Adobe Acrobat antes de ejecutar `build.py`. El script intentará liberar el bloqueo automáticamente, pero el cierre manual es más seguro.
