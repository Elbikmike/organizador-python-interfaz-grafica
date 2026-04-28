import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime

def organizar_archivos(ruta_descargas):
    mapeo_extensiones = {
        '.pdf': 'Documentos', '.docx': 'Documentos', '.txt': 'Documentos',
        '.jpg': 'Imagenes', '.png': 'Imagenes', '.psd': 'Imagenes', '.webp': 'Imagenes',
        '.mp3': 'Musica', '.mp4': 'Videos',
        '.zip': 'Comprimidos',
        '.lnk': 'Accesos Directos', '.url': 'Accesos Directos'
    }

    try:
        os.chdir(ruta_descargas)
        conteo = 0
        
        for archivo in os.listdir():
            if os.path.isfile(archivo):
                _, extension = os.path.splitext(archivo)
                mtime = os.path.getmtime(archivo)
                fecha = datetime.fromtimestamp(mtime).strftime('%Y-%m')
                
                if extension.lower() in mapeo_extensiones:
                    tipo_archivo = mapeo_extensiones[extension.lower()]
                    carpeta_destino = os.path.join(tipo_archivo, fecha)
                    
                    if not os.path.exists(carpeta_destino):
                        os.makedirs(carpeta_destino)
                    
                    shutil.move(archivo, os.path.join(carpeta_destino, archivo))
                    conteo += 1
        
        messagebox.showinfo("Éxito", f"¡Organización completada!\nArchivos movidos: {conteo}")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error: {e}")

def seleccionar_carpeta():
    ruta = filedialog.askdirectory()
    if ruta:
        lbl_ruta.config(text=f"Carpeta seleccionada: {ruta}")
        btn_ejecutar.config(state="normal")
        global ruta_global
        ruta_global = ruta

# --- Configuración de la Ventana ---
root = tk.Tk()
root.title("Organizador de Archivos Inteligente")
root.geometry("500x250")
root.resizable(False, False)

ruta_global = ""

# Elementos de la interfaz
lbl_instrucciones = tk.Label(root, text="Selecciona la carpeta que deseas organizar:", pady=20)
lbl_instrucciones.pack()

btn_buscar = tk.Button(root, text="Buscar Carpeta", command=seleccionar_carpeta)
btn_buscar.pack()

lbl_ruta = tk.Label(root, text="No se ha seleccionado ninguna carpeta", fg="gray", pady=10)
lbl_ruta.pack()

btn_ejecutar = tk.Button(root, text="¡Organizar Ahora!", state="disabled", 
                         command=lambda: organizar_archivos(ruta_global),
                         bg="#4CAF50", fg="white", padx=20)
btn_ejecutar.pack(pady=20)

root.mainloop()