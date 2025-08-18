import os
import matplotlib.pyplot as plt
import numpy as np
import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.figure

class VoltageAnalyzerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador de Voltajes de Batería")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Variables
        self.csv_file = None
        self.serial_number = ""
        
        # Crear interfaz
        self.create_widgets()
        
    def create_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        title_label = ttk.Label(main_frame, text="Analizador de Voltajes de Batería", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Frame para selección de archivo
        file_frame = ttk.LabelFrame(main_frame, text="Archivo CSV", padding="10")
        file_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.file_label = ttk.Label(file_frame, text="Ningún archivo seleccionado")
        self.file_label.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        select_button = ttk.Button(file_frame, text="Seleccionar Archivo", 
                                  command=self.select_file)
        select_button.grid(row=0, column=1)
        
        # Frame para número de serie
        serial_frame = ttk.LabelFrame(main_frame, text="Número de Serie", padding="10")
        serial_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(serial_frame, text="Número de Serie:").grid(row=0, column=0, sticky=tk.W)
        self.serial_entry = ttk.Entry(serial_frame, width=30)
        self.serial_entry.grid(row=0, column=1, padx=(10, 0), sticky=(tk.W, tk.E))
        
        # Botón de análisis
        analyze_button = ttk.Button(main_frame, text="🚀 Iniciar Análisis", 
                                   command=self.run_analysis, style="Accent.TButton")
        analyze_button.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Frame para resultados
        results_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        results_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Text widget para mostrar resultados
        self.results_text = tk.Text(results_frame, height=8, width=70)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar para el text widget
        scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=self.results_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.results_text.configure(yscrollcommand=scrollbar.set)
        
        # Configurar grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)
        file_frame.columnconfigure(0, weight=1)
        serial_frame.columnconfigure(1, weight=1)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
    def select_file(self):
        default_dir = r'\\10.134.138.97\bb_eol_logs\EOL-2\8122025'
        self.csv_file = filedialog.askopenfilename(
            title="Selecciona el archivo CSV a analizar",
            filetypes=[("Archivos CSV", "*.csv")],
            initialdir=default_dir
        )
        
        if self.csv_file:
            filename = os.path.basename(self.csv_file)
            self.file_label.config(text=f"Archivo: {filename}")
            # Extraer número de serie del nombre del archivo si es posible
            serial_match = re.search(r'CMX(\w+)', filename)
            if serial_match:
                self.serial_entry.delete(0, tk.END)
                self.serial_entry.insert(0, f"CMX{serial_match.group(1)}")
            # Ejecutar análisis automáticamente
            self.run_analysis()
        else:
            self.file_label.config(text="Ningún archivo seleccionado")
    
    def log_message(self, message):
        self.results_text.insert(tk.END, message + "\n")
        self.results_text.see(tk.END)
        self.root.update()
    
    def run_analysis(self):
        if not self.csv_file:
            messagebox.showerror("Error", "Por favor selecciona un archivo CSV.")
            return
        
        self.serial_number = self.serial_entry.get().strip()
        if not self.serial_number:
            self.serial_number = "Sin número de serie"
        
        # Limpiar resultados anteriores
        self.results_text.delete(1.0, tk.END)
        
        try:
            self.log_message("🔍 Iniciando análisis...")
            self.log_message(f"📁 Archivo: {os.path.basename(self.csv_file)}")
            self.log_message(f"🏷️  Número de serie: {self.serial_number}")
            self.log_message("📖 Leyendo archivo CSV...")
            
            # Leer líneas y extraer lecturas y etiquetas de ambos tipos
            lecturas_adbms = []
            etiquetas_adbms = []
            lecturas_bq = []
            etiquetas_bq = []
            
            with open(self.csv_file, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    if line.startswith('Integrity Check - Cell Voltage ADBMS'):
                        partes = line.strip().split(',')
                        if len(partes) > 1:
                            try:
                                valor = float(partes[1])
                                lecturas_adbms.append(valor)
                                # Extraer número de grupo
                                match = re.search(r'PGROUP(\d+)', line)
                                if match:
                                    etiqueta = f'Group {match.group(1)}'
                                else:
                                    etiqueta = ''
                                etiquetas_adbms.append(etiqueta)
                            except ValueError:
                                continue
                    elif line.startswith('Integrity Check - Cell Voltage BQ - BB00_PGROUP'):
                        partes = line.strip().split(',')
                        if len(partes) > 1:
                            try:
                                valor = float(partes[1])
                                lecturas_bq.append(valor)
                                # Extraer número de grupo
                                match = re.search(r'PGROUP(\d+)', line)
                                if match:
                                    etiqueta = f'Group {match.group(1)}'
                                else:
                                    etiqueta = ''
                                etiquetas_bq.append(etiqueta)
                            except ValueError:
                                continue
                    if len(lecturas_adbms) >= 24 and len(lecturas_bq) >= 24:
                        break
            
            self.log_message(f"✅ Lecturas ADBMS encontradas: {len(lecturas_adbms)}")
            self.log_message(f"✅ Lecturas BQ encontradas: {len(lecturas_bq)}")
            
            if len(lecturas_adbms) < 24:
                raise ValueError('No se encontraron 24 lecturas válidas de ADBMS.')
            if len(lecturas_bq) < 24:
                raise ValueError('No se encontraron 24 lecturas válidas de BQ.')
            
            # Tomar solo el segundo grupo de 12 para cada tipo (celdas 13 a 24)
            grupo2_adbms = lecturas_adbms[12:24]
            grupo2_bq = lecturas_bq[12:24]
            etiquetas2_adbms = etiquetas_adbms[12:24]
            etiquetas2_bq = etiquetas_bq[12:24]
            
            self.log_message("📊 Generando gráfica...")
            
            # Generar y mostrar gráfica
            self.analizar_y_graficar_doble(grupo2_adbms, grupo2_bq, etiquetas2_adbms, etiquetas2_bq)
            
            self.log_message("🎉 ¡Análisis completado exitosamente!")
            
        except Exception as e:
            self.log_message(f"❌ Error: {str(e)}")
            messagebox.showerror("Error", f"Error durante el análisis:\n{str(e)}")
    
    def analizar_y_graficar_doble(self, grupo_adbms, grupo_bq, etiquetas_adbms, etiquetas_bq):
        datos_adbms = np.array(grupo_adbms)
        datos_bq = np.array(grupo_bq)
        promedio_adbms = np.mean(datos_adbms)
        promedio_bq = np.mean(datos_bq)
        minimo = min(np.min(datos_adbms), np.min(datos_bq))
        maximo = max(np.max(datos_adbms), np.max(datos_bq))
        desv_adbms = datos_adbms - promedio_adbms
        desv_bq = datos_bq - promedio_bq
        orden_adbms = np.argsort(-datos_adbms)
        orden_bq = np.argsort(-datos_bq)
        datos_adbms_ord = datos_adbms[orden_adbms]
        desv_adbms_ord = desv_adbms[orden_adbms]
        etiquetas_adbms_ord = np.array(etiquetas_adbms)[orden_adbms]
        datos_bq_ord = datos_bq[orden_bq]
        desv_bq_ord = desv_bq[orden_bq]
        etiquetas_bq_ord = np.array(etiquetas_bq)[orden_bq]
        
        plt.figure(figsize=(12,8))
        plt.scatter(range(1,13), datos_adbms_ord, label='ADBMS (V)', color='blue', s=60)
        plt.scatter(range(1,13), datos_bq_ord, label='BQ (V)', color='red', s=60)
        plt.plot(range(1,13), [promedio_adbms]*12, 'b--', label=f'Promedio ADBMS: {promedio_adbms:.3f} V')
        plt.plot(range(1,13), [promedio_adbms+0.010]*12, 'b:', label='+0.010V ADBMS')
        plt.plot(range(1,13), [promedio_adbms-0.010]*12, 'b:', label='-0.010V ADBMS')
        plt.plot(range(1,13), [promedio_bq]*12, color='red', linestyle='dashed', label=f'Promedio BQ: {promedio_bq:.3f} V')
        plt.plot(range(1,13), [promedio_bq+0.010]*12, color='red', linestyle=':', label='+0.010V BQ')
        plt.plot(range(1,13), [promedio_bq-0.010]*12, color='red', linestyle=':', label='-0.010V BQ')
        
        for i, (y, d, et) in enumerate(zip(datos_adbms_ord, desv_adbms_ord, etiquetas_adbms_ord)):
            plt.text(i+1, y, f"{y:.3f}\nΔ{d:+.3f}\n{et}", ha='center', va='bottom', fontsize=8, color='blue')
        for i, (y, d, et) in enumerate(zip(datos_bq_ord, desv_bq_ord, etiquetas_bq_ord)):
            plt.text(i+1, y, f"{y:.3f}\nΔ{d:+.3f}\n{et}", ha='center', va='top', fontsize=8, color='red')
        
        plt.title(f'Grupo 2: Integrity Check - Cell Voltage (ADBMS y BQ)\nNúmero de Serie: {self.serial_number}', 
                 fontsize=14, fontweight='bold')
        plt.xlabel('Celda (orden mayor a menor)')
        plt.ylabel('Voltaje (V)')
        plt.ylim(minimo-0.01, maximo+0.01)
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
        
        # Log de resultados
        self.log_message(f"📈 ADBMS - Promedio: {promedio_adbms:.4f} V")
        self.log_message(f"📈 BQ - Promedio: {promedio_bq:.4f} V")
        self.log_message(f"📊 Diferencia entre promedios: {abs(promedio_adbms - promedio_bq):.4f} V")

def main():
    root = tk.Tk()
    app = VoltageAnalyzerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
