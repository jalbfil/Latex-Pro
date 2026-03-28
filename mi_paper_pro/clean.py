import os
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
