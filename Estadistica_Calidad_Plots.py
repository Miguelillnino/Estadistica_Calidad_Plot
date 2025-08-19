import pandas as pd
import matplotlib.pyplot as plt

# Definir el mapeo de calidad (con orden explícito)
QUALITY_MAP = {
    0: "Enrolamiento",
    1: "Autenticacion",
    2: "Busqueda",
    3: "Minima",
    4: "No_Calidad",
    422: "422"
}

# Cargar los datos
try:
    df = pd.read_csv(r"D:\Calidades_Depositos\VentSuc10\_out\image_quality_results.csv")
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
plt.show()

# Mostrar tabla de datos
print("\nResumen de calidades:")
print(quality_counts[['Calidad', 'Cantidad']].to_string(index=False))