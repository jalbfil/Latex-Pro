import os
import sys

# ==============================================================================
# TEMPLATES & CONTENT
# ==============================================================================

# Using r''' to avoid conflict with """ docstrings in the inner code
BUILD_PY_CONTENT = r'''import subprocess
import os
import sys
import time

def kill_process_by_name(process_name):
    """Kills a process by name to release file locks."""
    if os.name == 'nt':
        try:
            subprocess.run(['taskkill', '/F', '/IM', process_name], 
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass

def run_command(command, description):
    """Runs a shell command and checks for errors."""
    print(f"[{description}] Ejecutando: {' '.join(command)}")
    try:
        # Force UTF-8 encoding for output handling
        result = subprocess.run(
            command, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE,
            text=True, 
            encoding='utf-8',
            errors='replace'
        )
        if result.returncode != 0:
            print(f"Error en {description}:")
            print(result.stdout)
            print(result.stderr)
            return False
        return True
    except PermissionError as e:
        if "WinError 32" in str(e) or "access is denied" in str(e).lower():
            print(f"ERROR DE ACCESO (WinError 32/Permission): El archivo está bloqueado.")
            print("Intentando eliminar procesos zombie de pdflatex...")
            kill_process_by_name("pdflatex.exe")
            # Retry once
            try:
                 subprocess.run(command, check=True)
                 return True
            except:
                print("No se pudo recuperar. Cierre cualquier programa que use los archivos.")
                return False
        print(f"Error inesperado: {e}")
        return False
    except Exception as e:
        print(f"Error fatal en {description}: {e}")
        return False

def build_project(main_file="main"):
    # Ensure no zombies are holding files
    kill_process_by_name("pdflatex.exe")

    # 1. PDFLaTeX (First Pass)
    if not run_command(["pdflatex", "-interaction=nonstopmode", f"{main_file}.tex"], "PDFLaTeX (1/3)"):
        return

    # 2. Biber (Bibliography)
    if not run_command(["biber", main_file], "Biber"):
        print("Advertencia: Biber falló o no encontró citas (esto es normal si no citas nada aun). Continuamos.")

    # 3. PDFLaTeX (Second Pass)
    run_command(["pdflatex", "-interaction=nonstopmode", f"{main_file}.tex"], "PDFLaTeX (2/3)")

    # 4. PDFLaTeX (Final Pass)
    if run_command(["pdflatex", "-interaction=nonstopmode", f"{main_file}.tex"], "PDFLaTeX (3/3)"):
        print("\n=== COMPILACIÓN EXITOSA ===")
        print(f"Generado: {main_file}.pdf")
    else:
        print("\n=== FALLO LA COMPILACIÓN ===")

if __name__ == "__main__":
    build_project()
'''

CLEAN_PY_CONTENT = r'''import os
import glob
import subprocess

def kill_process_by_name(process_name):
    if os.name == 'nt':
        try:
            subprocess.run(['taskkill', '/F', '/IM', process_name], 
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass

def clean_project():
    # Kill potential locking processes
    kill_process_by_name("pdflatex.exe")
    
    extensions = [
        "*.aux", "*.bbl", "*.bcf", "*.blg", "*.log", "*.out", "*.run.xml", 
        "*.toc", "*.lof", "*.lot", "*.synctex.gz", "*.fls", "*.fdb_latexmk"
    ]
    
    print("Limpiando archivos auxiliares...")
    count = 0
    # Walk through all directories
    for root, dirs, files in os.walk("."):
        for ext in extensions:
            for filepath in glob.glob(os.path.join(root, ext)):
                try:
                    os.remove(filepath)
                    print(f"Eliminado: {filepath}")
                    count += 1
                except OSError as e:
                    print(f"No se pudo eliminar {filepath}: {e}")
    
    print(f"\nLimpieza completada. {count} archivos eliminados.")

if __name__ == "__main__":
    clean_project()
'''

MAIN_TEX_CONTENT = r"""\documentclass[10pt, a4paper, oneside]{article}

% --- PAQUETES DE IDIOMA Y CODIFICACIÓN ---
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{csquotes} 
\usepackage[spanish, es-tabla]{babel}

% --- FUENTES Y TIPOGRAFÍA ---
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{booktabs}
\usepackage{mathptmx} % Times compatible replacement
\usepackage[scaled=0.90]{helvet}
\usepackage[scaled=0.85]{beramono}
% \usepackage{microtype} % Desactivado por precaución
\usepackage{setspace}
\setstretch{1.15}

% --- DISEÑO DE PÁGINA ---
\usepackage{geometry}
\geometry{top=2.5cm, bottom=2.5cm, left=2.5cm, right=2.5cm, headheight=25pt, footskip=30pt}
\raggedbottom

% --- COLORES ---
\usepackage{xcolor}
\definecolor{PrimaryBlue}{RGB}{25, 55, 95}
\definecolor{AccentGold}{RGB}{180, 145, 70}
\definecolor{TechBlack}{RGB}{35, 35, 40}
\definecolor{LightBackground}{RGB}{248, 249, 252}
\definecolor{MidGray}{RGB}{120, 125, 135}
\colorlet{SteelBlue}{PrimaryBlue}
\colorlet{LightSteel}{LightBackground}
\colorlet{AlertOrange}{red!70!black}

% --- CABECERAS ---
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\footnotesize\color{MidGray}\textsc{Título del Proyecto}}
\fancyhead[R]{\sffamily\footnotesize\color{MidGray}\thepage}
\fancyfoot[C]{\sffamily\tiny\color{MidGray}\textit{Universidad Internacional de La Rioja (UNIR)}}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{PrimaryBlue!40}\leaders\hrule height \headrulewidth\hfill}}

% --- FORMATO DE TÍTULOS ---
\usepackage{titlesec}
\titleformat{\section}{\sffamily\Large\bfseries\color{PrimaryBlue}}{\colorbox{PrimaryBlue}{\textcolor{white}{\,\thesection\,}}}{0.8em}{}
\titleformat{name=\section, numberless}{\sffamily\Large\bfseries\color{PrimaryBlue}}{}{0em}{}
\titleformat{\subsection}{\sffamily\large\bfseries\color{PrimaryBlue!85}}{\thesubsection}{0.6em}{}

% --- GRÁFICOS Y FIGURAS ---
\usepackage{graphicx}
\usepackage{float}
\usepackage{caption}
\usepackage{subcaption}
\captionsetup{font={small,sf}, labelfont={bf,color=PrimaryBlue}, format=hang}
\captionsetup[figure]{name={Figura}}

% --- DIAGRAMAS (TIKZ) ---
\usepackage{tikz}
\usetikzlibrary{shapes, arrows.meta, positioning, shadows, babel}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}

% --- BIBLIOGRAFÍA ---
\usepackage[backend=biber, style=ieee]{biblatex}
\addbibresource{references.bib}

% --- LISTAS ---
\usepackage{enumitem}
\setlist{nosep, leftmargin=1.5em}
\setlist[itemize,1]{label=\textcolor{PrimaryBlue}{\textbullet}}

% --- HIPERVÍNCULOS ---
\usepackage{hyperref}
\hypersetup{colorlinks=true, linkcolor=TechBlack, citecolor=PrimaryBlue, urlcolor=PrimaryBlue}

% --- Estilos para TikZ (Diagramas de Flujo) ---
\tikzset{
    startstop/.style={rectangle, rounded corners, minimum width=3cm, minimum height=1cm, text centered, draw=black, fill=red!30},
    io/.style={trapezium, trapezium left angle=70, trapezium right angle=110, minimum width=3cm, minimum height=1cm, text centered, draw=black, fill=blue!30},
    process/.style={rectangle, minimum width=3cm, minimum height=1cm, text centered, draw=black, fill=orange!30},
    decision/.style={diamond, minimum width=3cm, minimum height=1cm, text centered, draw=black, fill=green!30},
    arrow/.style={thick,->,>=stealth}
}

\begin{document}

% PORTADA
\begin{titlepage}
    \newgeometry{top=2cm, bottom=2cm, left=2.5cm, right=2.5cm}
    \centering
    {\color{PrimaryBlue}\rule{\textwidth}{2pt}} \vspace{0.3cm}
    {\sffamily\small\color{MidGray}\textsc{Universidad Internacional de La Rioja (UNIR)} \par}
    \vspace{0.5cm}
    {\sffamily\bfseries\color{MidGray} Máster Universitario en Inteligencia Artificial \par}
    \vspace{2.5cm}
    {\sffamily\Large\color{MidGray}\textsc{Trabajo Académico} \par} \vspace{0.8cm}
    {\sffamily\Huge\bfseries\color{PrimaryBlue} Título del Proyecto Profesional \par}
    \vfill
    {\large\bfseries\color{PrimaryBlue} Nombre\_1 Apellido\_1 \par}
    \vspace{0.3cm}
    {\large\bfseries\color{PrimaryBlue} Nombre\_2 Apellido\_2 \par}
    \vspace{1.5cm}
    {\color{PrimaryBlue}\rule{\textwidth}{2pt}}
    \restoregeometry
\end{titlepage}

% ÍNDICE
\newpage
{\sffamily \tableofcontents }
\newpage

% CAPÍTULOS
\input{chapters/00_abstract}
\input{chapters/01_intro}
\input{chapters/02_metodologia}
\input{chapters/03_resultados}
\input{chapters/04_discusion}

% BIBLIOGRAFÍA
\newpage
\printbibliography[heading=bibnumbered, title={Referencias Bibliográficas}]

\end{document}
"""

CHAPTER_00_CONTENT = r"""\section*{Resumen}

Este documento presenta una estructura modular y profesional para la elaboración de artículos académicos y proyectos técnicos. Se utiliza \LaTeX{} con una configuración robusta, priorizando tablas formales (\texttt{booktabs}) y gestión bibliográfica moderna (\texttt{biblatex/biber}).
"""

CHAPTER_01_CONTENT = r"""\section{Introducción}

La introducción establece el contexto del problema. Al usar \LaTeX{}, nos aseguramos de que la presentación sea consistente y de alta calidad. 

Se recomienda escribir cada sección en un archivo separado dentro de la carpeta \texttt{chapters/}. Esto facilita la gestión de versiones y la organización mental del autor.

\subsection{Objetivos}
\begin{itemize}
    \item Generar una estructura de carpetas estándar.
    \item Automatizar la compilación sin depender de Perl.
    \item Proveer ejemplos listos para usar de gráficos y tablas.
\end{itemize}
"""

CHAPTER_02_CONTENT = r"""\section{Metodología}

En esta sección se describe el flujo de trabajo. A continuación, se presenta un diagrama de flujo generado profesionalmente con TikZ, sin necesidad de herramientas externas.

\begin{figure}[H]
\centering
\begin{tikzpicture}[node distance=2cm]

\node (start) [startstop] {Inicio};
\node (in1) [io, below=of start] {Entrada de Datos};
\node (pro1) [process, below=of in1] {Procesamiento};
\node (dec1) [decision, below=of pro1, yshift=-1cm] {¿Es válido?};
\node (pro2a) [process, left=of dec1, xshift=-0.5cm] {Corregir};
\node (pro2b) [process, right=of dec1, xshift=0.5cm] {Analizar};
\node (stop) [startstop, below=of dec1, yshift=-2.5cm] {Fin};

\draw [arrow] (start) -- (in1);
\draw [arrow] (in1) -- (pro1);
\draw [arrow] (pro1) -- (dec1);
\draw [arrow] (dec1) -- node[anchor=east] {No} (pro2a);
\draw [arrow] (dec1) -- node[anchor=south] {Sí} (pro2b);
\draw [arrow] (pro2a) |- (pro1);
\draw [arrow] (pro2b) |- (stop);

\end{tikzpicture}
\caption{Diagrama de flujo del proceso metodológico.}
\label{fig:flujo}
\end{figure}
"""

CHAPTER_03_CONTENT = r"""\section{Resultados}

Los resultados deben presentarse de manera clara. Evite las líneas verticales en las tablas; use el paquete \texttt{booktabs} para un acabado profesional.

\begin{table}[H]
\centering
\caption{Comparación de métricas de rendimiento.}
\label{tab:resultados}
\begin{tabular}{lrrr}
\toprule
 & \multicolumn{3}{c}{Métricas} \\
\cmidrule(r){2-4}
Algoritmo & Tiempo (s) & Memoria (MB) & Precisión (\%) \\
\midrule
Método A & 12.5 & 256 & 95.4 \\
Método B & 8.2  & 512 & 92.1 \\
Método C & 15.0 & 128 & 98.7 \\
\bottomrule
\end{tabular}
\end{table}

Además, aquí se muestra un espacio reservado para una figura externa:

\begin{figure}[H]
\centering
% Descomentar la siguiente línea cuando se tenga la imagen
% \includegraphics[width=0.7\textwidth]{figures/plots/mi_grafico.png}
\fbox{
    \begin{minipage}[c][5cm]{0.7\textwidth}
    \centering
    \textbf{AQUÍ VA SU GRÁFICO (PNG/JPG/PDF)} \\
    Guardar en: \texttt{figures/plots/}
    \end{minipage}
}
\caption{Placeholder para gráfico de resultados.}
\end{figure}
"""

CHAPTER_04_CONTENT = r"""\section{Discusión y Conclusiones}

Como se observó en la Tabla \ref{tab:resultados} y en el diagrama de la Figura \ref{fig:flujo}, la metodología es sólida. 

Es importante citar las fuentes correctamente. Aquí citamos el libro de \LaTeX{} \parencite{latexcompanion}, el artículo fundamental de Einstein \parencite{einstein} y la web de Knuth \parencite{knuthwebsite}.
"""

BIB_CONTENT = r"""@book{latexcompanion,
    author    = {Michel Goossens and Frank Mittelbach and Alexander Samarin},
    title     = {The \LaTeX\ Companion},
    year      = {1993},
    publisher = {Addison-Wesley},
    address   = {Reading, Massachusetts}
}

@article{einstein,
    author = {Albert Einstein},
    title = {Zur Elektrodynamik bewegter K{\"o}rper},
    journal = {Annalen der Physik},
    volume = {322},
    number = {10},
    pages = {891--921},
    year = {1905},
    publisher = {Wiley-VCH},
    doi = {10.1002/andp.19053221004}
}

@online{knuthwebsite,
    author = {Donald Knuth},
    title = {Knuth: Computers and Typesetting},
    year = {2021},
    url = {http://www-cs-faculty.stanford.edu/~uno/abcde.html},
    urldate = {2021-02-12}
}
"""

README_CONTENT = r"""# Guía de Uso del Proyecto LaTeX Modular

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
"""

# ==============================================================================
# LOGIC
# ==============================================================================

def write_file(path, content):
    """Writes content to a file, ensuring UTF-8 and handling directories."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"[OK] Creado: {path}")
    except Exception as e:
        print(f"[ERROR] No se pudo crear {path}: {e}")

def scaffold():
    base_dir = "mi_paper_pro"
    
    if os.path.exists(base_dir):
        print(f"ADVERTENCIA: La carpeta '{base_dir}' ya existe.")
        res = input("¿Desea sobrescribir/mezclar? (s/n): ")
        if res.lower() != 's':
            print("Operación cancelada.")
            return

    print("Iniciando scaffolding del proyecto...")

    # Define file structure mapping
    files = {
        f"{base_dir}/build.py": BUILD_PY_CONTENT,
        f"{base_dir}/clean.py": CLEAN_PY_CONTENT,
        f"{base_dir}/main.tex": MAIN_TEX_CONTENT,
        f"{base_dir}/references.bib": BIB_CONTENT,
        f"{base_dir}/chapters/00_abstract.tex": CHAPTER_00_CONTENT,
        f"{base_dir}/chapters/01_intro.tex": CHAPTER_01_CONTENT,
        f"{base_dir}/chapters/02_metodologia.tex": CHAPTER_02_CONTENT,
        f"{base_dir}/chapters/03_resultados.tex": CHAPTER_03_CONTENT,
        f"{base_dir}/chapters/04_discusion.tex": CHAPTER_04_CONTENT,
        f"{base_dir}/README.md": README_CONTENT,
    }

    # Create empty directories for figures
    empty_dirs = [
        f"{base_dir}/figures/diagramas",
        f"{base_dir}/figures/plots"
    ]

    # Write files
    for path, content in files.items():
        write_file(path, content)

    # Create directories
    for d in empty_dirs:
        os.makedirs(d, exist_ok=True)
        print(f"[OK] Carpeta asegurada: {d}")

    print("\n=== PROYECTO GENERADO EXITOSAMENTE ===")
    print(f"Ubicación: {os.path.abspath(base_dir)}")
    print("Instrucciones:")
    print(f"1. cd {base_dir}")
    print("2. python build.py")

if __name__ == "__main__":
    scaffold()
