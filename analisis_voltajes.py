
import os
import matplotlib.pyplot as plt
import numpy as np
import re
import tkinter as tk
from tkinter import filedialog


# Selección de archivo CSV mediante File Explorer
default_dir = r'\\10.134.138.97\bb_eol_logs\EOL-2\8122025'
root = tk.Tk()
root.withdraw()  # Oculta la ventana principal
csv_file = filedialog.askopenfilename(
    title="Selecciona el archivo CSV a analizar",
    filetypes=[("Archivos CSV", "*.csv")],
    initialdir=default_dir
)
if not csv_file:
    raise FileNotFoundError('No se seleccionó ningún archivo CSV.')



# Leer líneas y extraer lecturas y etiquetas de ambos tipos
lecturas_adbms = []
etiquetas_adbms = []
lecturas_bq = []
etiquetas_bq = []
with open(csv_file, 'r', encoding='utf-8') as f:
    for line in f:
        if line.startswith('Integrity Check - Cell Voltage ADBMS'):
            partes = line.strip().split(',')
            if len(partes) > 1:
                try:
                    valor = float(partes[1])
                    lecturas_adbms.append(valor)
                    # Extraer número de grupo, por ejemplo: ...PGROUP3V -> Group 3
                    import re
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
                    # Extraer número de grupo, por ejemplo: ...PGROUP3V -> Group 3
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

if len(lecturas_adbms) < 24:
    raise ValueError('No se encontraron 24 lecturas válidas de ADBMS.')
if len(lecturas_bq) < 24:
    raise ValueError('No se encontraron 24 lecturas válidas de BQ.')


# Tomar solo el segundo grupo de 12 para cada tipo (celdas 13 a 24)
grupo2_adbms = lecturas_adbms[12:24]
grupo2_bq = lecturas_bq[12:24]
etiquetas2_adbms = etiquetas_adbms[12:24]
etiquetas2_bq = etiquetas_bq[12:24]



def analizar_y_graficar_doble(grupo_adbms, grupo_bq, etiquetas_adbms, etiquetas_bq, titulo):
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
    plt.figure(figsize=(10,6))
    plt.scatter(range(1,13), datos_adbms_ord, label='ADBMS (V)', color='blue')
    plt.scatter(range(1,13), datos_bq_ord, label='BQ (V)', color='red')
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
    plt.title(titulo)
    plt.xlabel('Celda (orden mayor a menor)')
    plt.ylabel('Voltaje (V)')
    plt.ylim(minimo-0.01, maximo+0.01)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    print(f"ADBMS - Promedio: {promedio_adbms:.4f} V\nBQ - Promedio: {promedio_bq:.4f} V")
    print(f"ADBMS - Desviaciones: {desv_adbms}")
    print(f"BQ - Desviaciones: {desv_bq}")



print('Grupo 2 (celdas 13 a 24):')
analizar_y_graficar_doble(grupo2_adbms, grupo2_bq, etiquetas2_adbms, etiquetas2_bq, 'Grupo 2: Integrity Check - Cell Voltage (ADBMS y BQ)')
