import pandas as pd
from datetime import datetime, timedelta

# 1. Configurar los nombres exactos de tus archivos y columnas
ARCHIVO_ORIGEN = "Historico_Transportadoras_6_por_semana.xlsx"
COLUMNA_FECHA = "START TIME"
COLUMNA_TRANSPORTADORA = "TDV"

print(f"Cargando el archivo histórico: {ARCHIVO_ORIGEN}...")
df = pd.read_excel(ARCHIVO_ORIGEN)

print("Procesando y convirtiendo formato de fechas...")
# Forzamos formato mixto y que el día vaya primero para evitar el ValueError de raíz
df['Fecha_Filtro'] = pd.to_datetime(df[COLUMNA_FECHA], dayfirst=True, format='mixed', errors='coerce')

# 2. Calcular el límite de tiempo (últimas 2 semanas desde hoy)
fecha_actual = datetime.now()
fecha_limite = fecha_actual - timedelta(weeks=2)

print(f"Filtrando registros desde el: {fecha_limite.strftime('%Y-%m-%d')}")

# 3. Filtrar el histórico
df_filtrado = df[df['Fecha_Filtro'] >= fecha_limite]

# 4. Obtener la lista única de transportadoras (columna TDV)
transportadoras = df_filtrado[COLUMNA_TRANSPORTADORA].unique()

print(f"Se encontraron {len(transportadoras)} transportadoras en las últimas 2 semanas.")

# 5. Iterar por cada transportadora y exportar su respectivo archivo
for transportadora in transportadoras:
    if pd.isna(transportadora):
        continue
        
    nombre_limpio = str(transportadora).strip().replace("/", "_").replace("\\", "_")
    df_transportadora = df_filtrado[df_filtrado[COLUMNA_TRANSPORTADORA] == transportadora]
    
    # Eliminamos la columna temporal para dejar el archivo original
    df_exportar = df_transportadora.drop(columns=['Fecha_Filtro'])
    
    nombre_archivo = f"Reporte_{nombre_limpio}.xlsx"
    df_exportar.to_excel(nombre_archivo, index=False)
    print(f"✅ Reporte generado: {nombre_archivo} ({len(df_exportar)} filas)")

print("\n¡Proceso completado con éxito!")