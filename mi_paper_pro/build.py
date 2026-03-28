import subprocess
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
