import tkinter as tk
from tkinter import messagebox
import subprocess
import os

# Ruta del script
SCRIPT_PATH = "c:\\Users\\DavidR\\Desktop\\PROYECTO JAVA ESTRUCTURA\\read2\\abre_20_pestanas.py"

def ejecutar_votador():
    """Ejecuta el script de 25 pestañas"""
    try:
        messagebox.showinfo("Iniciando", "Se abrirán 25 pestañas de votación.\n\n¡Presiona OK para continuar!")
        
        # Ejecutar el script en background
        subprocess.Popen(["python", SCRIPT_PATH])
        
        messagebox.showinfo("Éxito", "¡25 pestañas abiertas!\n\nVota en cada una y cierra cuando termines.")
        
    except Exception as e:
        messagebox.showerror("Error", f"Error al ejecutar: {e}")

def main():
    # Crear ventana
    ventana = tk.Tk()
    ventana.title("Votador La Granja VIP")
    ventana.geometry("400x300")
    ventana.resizable(False, False)
    
    # Color de fondo
    ventana.config(bg="#2c3e50")
    
    # Título
    titulo = tk.Label(ventana, text="🗳️ VOTADOR LA GRANJA VIP", 
                     font=("Arial", 18, "bold"), 
                     bg="#2c3e50", fg="#ecf0f1")
    titulo.pack(pady=20)
    
    # Descripción
    desc = tk.Label(ventana, 
                   text="Abre 25 pestañas de votación automáticamente.\n\n" + 
                        "Vota manualmente en cada una.\n\n" +
                        "Cierra todas cuando termines.",
                   font=("Arial", 11), 
                   bg="#2c3e50", fg="#bdc3c7",
                   justify=tk.CENTER)
    desc.pack(pady=20)
    
    # Botón grande
    boton = tk.Button(ventana, 
                     text="▶ ABRIR 25 PESTAÑAS",
                     command=ejecutar_votador,
                     font=("Arial", 14, "bold"),
                     bg="#e74c3c",
                     fg="white",
                     padx=20,
                     pady=15,
                     relief=tk.RAISED,
                     cursor="hand2",
                     activebackground="#c0392b",
                     activeforeground="white")
    boton.pack(pady=30)
    
    # Footer
    footer = tk.Label(ventana, 
                     text="© 2025 - Script de Votación",
                     font=("Arial", 8), 
                     bg="#2c3e50", fg="#7f8c8d")
    footer.pack(side=tk.BOTTOM, pady=10)
    
    # Centrar ventana en pantalla
    ventana.update_idletasks()
    ancho = ventana.winfo_width()
    alto = ventana.winfo_height()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
    
    # Ejecutar
    ventana.mainloop()

if __name__ == "__main__":
    main()
