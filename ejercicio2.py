"""
Ejercicio 2 - Programa con interfaz gráfica usando Tkinter y matplotlib
Crea un programa que genere números aleatorios entre 0 y 1, 
calcule su media, varianza y desviación estándar, y muestre 
los resultados tanto en texto como en gráficos.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import random
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class GeneradorNumerosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Números Aleatorios - Análisis Estadístico")
        self.root.geometry("800x700")
        self.root.configure(bg='lightblue')
        
        # Variables para almacenar los datos
        self.numeros = []
        self.media = 0
        self.varianza = 0
        self.desviacion_estandar = 0
        
        self.crear_widgets()
    
    def crear_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = tk.Label(main_frame, text="Generador de Números Aleatorios", 
                         font=("Arial", 16, "bold"), bg='lightblue')
        titulo.pack(pady=(0, 20))
        
        # Frame para entrada de datos
        entrada_frame = ttk.LabelFrame(main_frame, text="Configuración", padding="10")
        entrada_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Entrada para cantidad de números
        tk.Label(entrada_frame, text="Cantidad de números (mínimo 1000):").pack(anchor=tk.W)
        self.entrada_cantidad = tk.Entry(entrada_frame, font=("Arial", 12))
        self.entrada_cantidad.pack(fill=tk.X, pady=(5, 10))
        self.entrada_cantidad.insert(0, "1000")
        
        # Botón para generar
        self.boton_generar = tk.Button(entrada_frame, text="Generar Números y Análisis", 
                                      command=self.generar_analisis, 
                                      bg='green', fg='white', font=("Arial", 12, "bold"))
        self.boton_generar.pack(fill=tk.X, pady=5)
        
        # Frame para resultados estadísticos
        self.resultados_frame = ttk.LabelFrame(main_frame, text="Resultados Estadísticos", padding="10")
        self.resultados_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Labels para mostrar resultados
        self.label_media = tk.Label(self.resultados_frame, text="Media: -", 
                                   font=("Arial", 12), bg='white')
        self.label_media.pack(fill=tk.X, pady=2)
        
        self.label_varianza = tk.Label(self.resultados_frame, text="Varianza: -", 
                                      font=("Arial", 12), bg='white')
        self.label_varianza.pack(fill=tk.X, pady=2)
        
        self.label_desviacion = tk.Label(self.resultados_frame, text="Desviación Estándar: -", 
                                        font=("Arial", 12), bg='white')
        self.label_desviacion.pack(fill=tk.X, pady=2)
        
        self.label_cantidad = tk.Label(self.resultados_frame, text="Cantidad de números: -", 
                                      font=("Arial", 12), bg='white')
        self.label_cantidad.pack(fill=tk.X, pady=2)
        
        # Frame para gráficos
        self.graficos_frame = ttk.LabelFrame(main_frame, text="Visualización Gráfica", padding="10")
        self.graficos_frame.pack(fill=tk.BOTH, expand=True)
        
    def generar_analisis(self):
        try:
            # Obtener cantidad de números
            n = int(self.entrada_cantidad.get())
            
            if n < 1000:
                messagebox.showerror("Error", "El número debe ser mayor o igual a 1000.")
                return
            
            # Generar números aleatorios entre 0 y 1
            self.numeros = [random.uniform(0, 1) for _ in range(n)]
            
            # Calcular estadísticas
            self.media = sum(self.numeros) / n
            self.varianza = sum((x - self.media) ** 2 for x in self.numeros) / n
            self.desviacion_estandar = self.varianza ** 0.5
            
            # Actualizar labels con resultados
            self.actualizar_resultados(n)
            
            # Crear gráficos
            self.crear_graficos()
            
            messagebox.showinfo("Éxito", "Análisis completado correctamente!")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor, introduce un número válido.")
        except Exception as e:
            messagebox.showerror("Error", f"Ha ocurrido un error: {str(e)}")
    
    def actualizar_resultados(self, n):
        self.label_media.config(text=f"Media: {self.media:.6f}")
        self.label_varianza.config(text=f"Varianza: {self.varianza:.6f}")
        self.label_desviacion.config(text=f"Desviación Estándar: {self.desviacion_estandar:.6f}")
        self.label_cantidad.config(text=f"Cantidad de números: {n:,}")
    
    def crear_graficos(self):
        # Limpiar frame de gráficos anterior
        for widget in self.graficos_frame.winfo_children():
            widget.destroy()
        
        # Crear figura con subplots
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 8))
        fig.suptitle('Análisis Gráfico de Números Aleatorios', fontsize=14, fontweight='bold')
        
        # 1. Histograma de distribución
        ax1.hist(self.numeros, bins=50, alpha=0.7, color='skyblue', edgecolor='black')
        ax1.set_title('Distribución de Números Aleatorios')
        ax1.set_xlabel('Valor')
        ax1.set_ylabel('Frecuencia')
        ax1.axvline(self.media, color='red', linestyle='--', label=f'Media: {self.media:.4f}')
        ax1.legend()
        
        # 2. Gráfico de línea (primeros 100 números)
        muestra = self.numeros[:100]
        ax2.plot(range(len(muestra)), muestra, 'o-', markersize=3, linewidth=1, color='green')
        ax2.set_title('Primeros 100 Números Generados')
        ax2.set_xlabel('Índice')
        ax2.set_ylabel('Valor')
        ax2.axhline(self.media, color='red', linestyle='--', label=f'Media: {self.media:.4f}')
        ax2.legend()
        
        # 3. Box plot
        ax3.boxplot(self.numeros, vert=True, patch_artist=True,
                   boxprops=dict(facecolor='lightcoral', alpha=0.7),
                   medianprops=dict(color='darkred', linewidth=2))
        ax3.set_title('Diagrama de Caja')
        ax3.set_ylabel('Valor')
        ax3.grid(True, alpha=0.3)
        
        # 4. Estadísticas en barras
        estadisticas = ['Media', 'Varianza', 'Desv. Estándar']
        valores = [self.media, self.varianza, self.desviacion_estandar]
        colores = ['gold', 'orange', 'orangered']
        
        barras = ax4.bar(estadisticas, valores, color=colores, alpha=0.7, edgecolor='black')
        ax4.set_title('Estadísticas Calculadas')
        ax4.set_ylabel('Valor')
        
        # Añadir valores encima de las barras
        for i, (barra, valor) in enumerate(zip(barras, valores)):
            ax4.text(barra.get_x() + barra.get_width()/2, barra.get_height() + 0.01,
                    f'{valor:.4f}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        
        # Integrar matplotlib con tkinter
        canvas = FigureCanvasTkAgg(fig, self.graficos_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

def main():
    root = tk.Tk()
    app = GeneradorNumerosApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()