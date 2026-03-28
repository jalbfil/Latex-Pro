# Guía de Gestión de Proyectos LaTeX (Latex_pro)

Esta guía explica cómo utilizar el generador automático `scaffold_paper.py` y cómo trabajar con los proyectos creados para cualquier asignatura.

## 1. Generar un Nuevo Proyecto
Cada vez que tengas un nuevo trabajo o asignatura, puedes crear una estructura limpia:

1.  Abre la terminal en la carpeta `Latex_pro`.
2.  Ejecuta: `python scaffold_paper.py`
3.  Se creará una carpeta llamada `mi_paper_pro` (puedes renombrarla después a `Trabajo_Fisica`, `Paper_Historia`, etc.).

## 2. Estructura del Proyecto
El proyecto generado tiene esta forma ordenada:

*   `main.tex`: **Archivo Maestro**. Aquí cambias el Título, Autor y "llamas" a los capítulos. No escribas el texto largo aquí.
*   `chapters/`: **Carpeta de Contenido**. Aquí están tus capítulos (`.tex`). Edita estos archivos para escribir tu trabajo.
*   `references.bib`: **Bibliografía**. Aquí pegas las citas en formato BibTeX (lo obtienes de Google Scholar o Mendeley).
*   `figures/`: Guarda aquí tus imágenes.
*   `build.py`: **Tu Compilador**. Haz doble clic o ejecútalo por terminal para crear el PDF.

## 3. Flujo de Trabajo (Paso a Paso)

### Paso A: Configuración Inicial
1.  Entra en la carpeta del proyecto.
2.  Abre `main.tex`.
3.  Modifica:
    ```latex
    \title{Título de mi Trabajo}
    \author{Nombre\_1 Apellido\_1}
    ```

### Paso B: Escribir
1.  Abre `chapters/01_intro.tex` (o el que corresponda).
2.  Escribe tu texto.
3.  Para citar algo que pusiste en `references.bib`, usa `\parencite{clave}`.

### Paso C: Compilar (Ver el PDF)
1.  En la terminal, escribe:
    ```bash
    python build.py
    ```
2.  Si todo sale bien, verás `=== COMPILACIÓN EXITOSA ===` y aparecerá `main.pdf`.

### Paso D: Añadir Imágenes
1.  Guarda la imagen (ej. `grafico.png`) en `figures/plots/`.
2.  En tu texto LaTeX usa:
    ```latex
    \begin{figure}[H]
        \centering
        \includegraphics[width=0.8\textwidth]{figures/plots/grafico.png}
        \caption{Descripción del gráfico}
    \end{figure}
    ```

## 4. Preguntas Frecuentes

**¿Cómo cambio el nombre del PDF?**
Por defecto es `main.pdf`. Si quieres cambiarlo, renombra el archivo `main.tex` a `ProyectoFinal.tex` y el script `build.py` lo detectará automáticamente (o puedes editar `build.py` si lo prefieres, pero renombrar el .tex es más fácil).

**¿El PDF no se actualiza o da error de "Acceso denegado"?**
Probablemente tengas el PDF abierto en un visor que lo bloquea (como Adobe). Cierra el PDF y vuelve a compilar.

**¿Necesito instalar Perl o Latexmk?**
No. Este proyecto usa un script de Python propio (`build.py`) que hace todo el trabajo sucio por ti.
