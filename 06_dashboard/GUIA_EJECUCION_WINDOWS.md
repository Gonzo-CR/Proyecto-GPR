# Ejecutar la demo en Windows

1. Abre PowerShell en la **raíz** de Proyecto-GPR, la carpeta que contiene `requirements.txt`.
2. Crea el entorno local con Python 3.11 o 3.12. Si tienes el lanzador de Windows, puedes usar `py -3.11 -m venv .venv`; si no, usa el ejecutable de Python instalado:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. Lanza Streamlit desde esa misma carpeta. No es necesario activar el entorno ni cambiar la política de PowerShell:

   ```powershell
   .\.venv\Scripts\python.exe -m streamlit run 06_dashboard/app.py --server.address 127.0.0.1
   ```

4. Abre <http://127.0.0.1:8501>. Mantén la terminal abierta durante la demo. `Ctrl+C` detiene el servidor.

Si el puerto está ocupado, usa `--server.port 8502` al final del comando y abre <http://127.0.0.1:8502>. Si no se cargan datos, comprueba que tienes la rama del dashboard y los CSV de `03_datos_procesados/integracion/`. No es necesario regenerar las tablas maestras ni tener el Excel adjunto para ejecutar la app. Después de instalar dependencias, no se requiere conexión externa para los gráficos; los enlaces de fuentes sí abren el portal oficial.

Antes de clase, abre Inicio y comprueba que aparecen las vistas Energía UPV y Campus. El menú de cada gráfico incluye pantalla completa. El comando local solo escucha en este equipo.
