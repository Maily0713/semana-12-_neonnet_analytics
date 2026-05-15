from modules.preprocessor import *

# 1. Cargar y Limpiar
df_users = cargar_datos('data/raw/usuarios.csv')
df_posts = cargar_datos('data/raw/publicaciones.csv')

# Aplicar limpieza a usuarios
df_users = manejar_nulos(df_users)
df_users = estandarizar_texto(df_users, 'nombre_usuario')

# Aplicar limpieza a publicaciones
df_posts = manejar_nulos(df_posts)
df_posts = limpiar_moneda_o_simbolos(df_posts, 'donaciones_recibidas')

# 2. Merge (Combinación)
df_final = pd.merge(df_users, df_posts, on='usuario_id', how='inner')

# --- RESPUESTAS A PREGUNTAS ---

# Q1: Análisis de Frecuencia (Usuario con más posts)
top_user = df_final['nombre_usuario'].value_counts().idxmax()
print(f"1. Usuario con más actividad: {top_user}")

# Q2: Agregación (Promedio de donaciones por tipo de cuenta)
metricas = df_final.groupby('tipo_cuenta').agg({'donaciones_recibidas': 'mean'})
print(f"\n2. Promedio de donaciones por rango:\n{metricas}")

# Q3: Filtrado y Conteo (Posts con más de 100 likes)
populares = df_final[df_final['likes'] > 100].shape[0]
print(f"\n3. Cantidad de publicaciones 'Trend' (>100 likes): {populares}")

# Guardar resultado
df_final.to_csv('data/processed/neonnet_limpio.csv', index=False)