#!/usr/bin/env python3
"""
S-LCA Timeline Dashboard - Script de inicio
Ejecuta: python RUN_APP.py
"""

import subprocess
import sys
import os

def main():
    print("\n" + "="*60)
    print("S-LCA TIMELINE DASHBOARD")
    print("="*60 + "\n")
    
    # Verificar que estamos en la carpeta correcta
    if not os.path.exists("slca_timeline_app.py"):
        print("ERROR: No encuentro slca_timeline_app.py")
        print("Asegurate de que este script esta en la misma carpeta")
        input("Presiona Enter para salir...")
        return 1
    
    print("Iniciando Streamlit...")
    print("La aplicacion se abrira en tu navegador")
    print("Si no se abre automaticamente, ve a: http://localhost:8501\n")
    
    try:
        # Ejecutar streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run",
            "slca_timeline_app.py",
            "--logger.level=warning"
        ])
    except KeyboardInterrupt:
        print("\n\nAplicacion cerrada")
        return 0
    except Exception as e:
        print(f"\nERROR: {e}")
        input("Presiona Enter para salir...")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
