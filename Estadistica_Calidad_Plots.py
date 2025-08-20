import pandas as pd
import matplotlib.pyplot as plt
import os

# Definir el mapeo de calidad (con orden explícito)
QUALITY_MAP = {
    0: "Enrolamiento",
    1: "Autenticacion",
    2: "Busqueda",
    3: "Minima",
    4: "No_Calidad",
    422: "422"
}

# Definir la ruta donde guardar el gráfico
output_path = r"D:\Calidades_Depositos\Videos_20_08_25\OUTPUT_VentSuc01"

SPLIT_BASE_PATH = output_path.split("\\")
PLOT_NAME = SPLIT_BASE_PATH[-1] + ".png"
output_file = os.path.join(output_path, PLOT_NAME)
read_csv_path = os.path.join(output_path,"image_quality_results.csv")

# Cargar los datos
try:
    df = pd.read_csv(read_csv_path)
except Exception as e:
    print(f"Error al leer el CSV: {e}")
    exit()

# --- Paso 1: Procesamiento robusto de la columna 'Calidad' ---
# Convertir a string y mapear a nombres legibles
df['Calidad'] = df['Calidad'].astype(str).apply(
    lambda x: QUALITY_MAP.get(int(x) if x.isdigit() else x, x)
)

# --- Paso 2: Conteo y ordenamiento seguro ---
# Crear un DataFrame con TODAS las categorías (incluso si count=0)
all_categories = pd.DataFrame({
    'Calidad': list(QUALITY_MAP.values()),
    'Orden': list(QUALITY_MAP.keys())
})

# Hacer merge con los conteos reales
quality_counts = df['Calidad'].value_counts().reset_index()
quality_counts.columns = ['Calidad', 'Cantidad']
quality_counts = all_categories.merge(
    quality_counts,
    on='Calidad',
    how='left'
).fillna(0)  # Rellenar con 0 si no hay registros

# Ordenar por el campo 'Orden'
quality_counts = quality_counts.sort_values('Orden')

# --- Paso 3: Gráfico mejorado ---
plt.figure(figsize=(12, 6))
bars = plt.bar(
    quality_counts['Calidad'],
    quality_counts['Cantidad'],
    color='skyblue',
    edgecolor='black'
)

# Añadir etiquetas y formato
for bar in bars:
    height = bar.get_height()
    if height > 0:  # Solo mostrar etiqueta si hay valores
        plt.text(
            bar.get_x() + bar.get_width()/2.,
            height,
            f'{int(height)}',
            ha='center',
            va='bottom',
            fontweight='bold'
        )

# Personalización del gráfico
plt.title('Distribución de Calidades de Imágenes', pad=20, fontsize=14)
plt.xlabel('Banda de Calidad', labelpad=10)
plt.ylabel('Cantidad de Imágenes', labelpad=10)
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Ajustar márgenes
plt.tight_layout()

# Guardar el gráfico en la ruta especificada
try:
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Gráfico guardado exitosamente en: {output_file}")
except Exception as e:
    print(f"Error al guardar el gráfico: {e}")

# Mostrar el gráfico
plt.show()

# Mostrar tabla de datos
print("\nResumen de calidades:")
print(quality_counts[['Calidad', 'Cantidad']].to_string(index=False))