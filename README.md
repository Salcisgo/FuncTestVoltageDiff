# Análisis de Voltajes de Batería - FuncTestVoltageDiff

Herramienta en Python con interfaz gráfica para analizar y graficar lecturas de voltaje de celdas de batería desde archivos CSV de pruebas EOL (End of Line).

## 📋 Descripción

Esta herramienta incluye tanto un script de línea de comandos como una interfaz gráfica de usuario (GUI) para leer archivos CSV de pruebas de batería y extraer dos tipos de mediciones de voltaje:
- **Integrity Check - Cell Voltage ADBMS**: Mediciones del sistema ADBMS
- **Integrity Check - Cell Voltage BQ - BB00_PGROUP**: Mediciones del sistema BQ

Analiza el segundo grupo de 12 celdas (celdas 13-24) y genera gráficas comparativas con:
- Valores de voltaje ordenados de mayor a menor
- Promedios de cada sistema
- Desviaciones respecto al promedio
- Límites de tolerancia (±0.010V)
- Etiquetas de grupo para cada celda

## 🚀 Características

- ✅ **Interfaz Gráfica Amigable**: GUI intuitiva con tkinter
- ✅ **Entrada de Número de Serie**: Campo para agregar número de serie a las gráficas
- ✅ **Selección Visual de Archivos**: Explorador de archivos integrado
- ✅ **Log de Resultados en Tiempo Real**: Seguimiento del progreso del análisis
- ✅ **Análisis automático de 24 lecturas de voltaje** (dos grupos de 12)
- ✅ **Gráficas con puntos ordenados** de mayor a menor
- ✅ **Líneas de promedio y límites de tolerancia**
- ✅ **Cálculo de desviaciones por celda**
- ✅ **Etiquetas de grupo extraídas automáticamente**
- ✅ **Comparación visual entre sistemas ADBMS y BQ**

## 🛠️ Requisitos del Sistema

### Software necesario:
- **Python 3.7 o superior**
- **Windows** (para acceso a rutas de red UNC)

### Librerías de Python requeridas:
```bash
pip install matplotlib numpy tkinter
```

> **Nota**: `tkinter` viene incluido por defecto en la mayoría de instalaciones de Python en Windows.

## 📦 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/Salcisgo/FuncTestVoltageDiff.git
cd FuncTestVoltageDiff
```

### 2. Instalar dependencias
```bash
pip install matplotlib numpy
```

### 3. Verificar instalación
```bash
python --version
python -c "import matplotlib, numpy, tkinter; print('✅ Todas las librerías están instaladas')"
```

## 📖 Uso

### 🖥️ Interfaz Gráfica (Recomendado):
```bash
python voltage_analyzer_gui.py
```

**Pasos en la GUI:**
1. **Seleccionar Archivo**: Click en "Seleccionar Archivo" para elegir tu CSV
2. **Número de Serie**: Ingresa el número de serie (se extrae automáticamente del nombre del archivo si es posible)
3. **Iniciar Análisis**: Click en "🚀 Iniciar Análisis"
4. **Ver Resultados**: Los resultados se muestran en tiempo real en el panel inferior
5. **Gráfica**: Se abre automáticamente una ventana con la gráfica generada

### 💻 Línea de Comandos (Versión Original):
```bash
python analisis_voltajes.py
```

**Pasos del programa:**
1. Se abrirá un diálogo para seleccionar el archivo CSV
2. Por defecto, se abre en la carpeta: `\\10.134.138.97\bb_eol_logs\EOL-2\8122025`
3. Selecciona tu archivo CSV de pruebas
4. El script procesará automáticamente las lecturas
5. Se mostrará una gráfica con los resultados del análisis

### Formato esperado del CSV:
El archivo debe contener líneas con el formato:
```
Integrity Check - Cell Voltage ADBMS - BB00_PGROUP3V,3.243,timestamp,status
Integrity Check - Cell Voltage BQ - BB00_PGROUP3V,3.241,timestamp,status
```

## 📊 Salida del Programa

### Gráfica generada:
- **Título**: Incluye el número de serie especificado
- **Puntos azules**: Mediciones ADBMS
- **Puntos rojos**: Mediciones BQ
- **Líneas discontinuas**: Promedios de cada sistema
- **Líneas punteadas**: Límites de tolerancia (±0.010V)
- **Etiquetas**: Valor, desviación y grupo de cada celda

### Información en consola:
```
Grupo 2 (celdas 13 a 24):
ADBMS - Promedio: 3.2431 V
BQ - Promedio: 3.2429 V
ADBMS - Desviaciones: [array con desviaciones]
BQ - Desviaciones: [array con desviaciones]
```

## 🔧 Personalización

### Cambiar carpeta por defecto:
Edita la línea 9 en `analisis_voltajes.py`:
```python
default_dir = r'\\tu_ruta_de_red\carpeta'
```

### Modificar límites de tolerancia:
Edita las líneas de límites en la función `analizar_y_graficar_doble`:
```python
plt.plot(range(1,13), [promedio_adbms+0.020]*12, 'b:', label='+0.020V ADBMS')  # Cambiar 0.010 por 0.020
```

### Analizar primer grupo en lugar del segundo:
Cambia las líneas de selección de grupo:
```python
grupo1_adbms = lecturas_adbms[:12]    # Primer grupo (celdas 1-12)
grupo1_bq = lecturas_bq[:12]
```

## 🐛 Solución de Problemas

### Error: "No module named 'matplotlib'"
```bash
pip install matplotlib numpy
```

### Error: "FileNotFoundError: No se seleccionó ningún archivo"
- Asegúrate de seleccionar un archivo CSV válido
- Verifica que tengas acceso a la ruta de red

### Error: "No se encontraron 24 lecturas válidas"
- Verifica que el archivo CSV contenga las líneas esperadas
- Revisa que los valores de voltaje sean numéricos válidos

### Gráfica no se muestra
- Instala matplotlib: `pip install matplotlib`
- En algunos sistemas, prueba: `pip install matplotlib --user`

## 📝 Estructura del Proyecto

```
FuncTestVoltageDiff/
├── voltage_analyzer_gui.py    # Interfaz gráfica (RECOMENDADO)
├── analisis_voltajes.py       # Script de línea de comandos
├── README.md                  # Este archivo
├── requirements.txt           # Dependencias
└── LICENSE                    # Licencia MIT
```

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Por favor:

1. Fork el proyecto
2. Crea tu rama de feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - mira el archivo [LICENSE](LICENSE) para detalles.

## 👥 Autor

- **Salcisgo** - [GitHub](https://github.com/Salcisgo)

## 🆘 Soporte

Si tienes problemas o preguntas:
- Abre un [Issue](https://github.com/Salcisgo/FuncTestVoltageDiff/issues)
- Contacta al autor

---

**⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub!**
