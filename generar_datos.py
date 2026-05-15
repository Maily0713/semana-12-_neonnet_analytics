import pandas as pd
import os

# Crear las carpetas por si acaso
os.makedirs('data/raw', exist_ok=True)

# 1. Datos para usuarios.csv (con nombres sucios y nulos)
users_data = {
    'usuario_id': [1, 2, 3, 4, 5],
    'nombre_usuario': ['  Neon_Samurai ', 'cyber_punk', 'GHOST_shell  ', None, 'cyber_punk'],
    'tipo_cuenta': ['Premium', 'Basica', 'Premium', 'Basica', 'Basica']
}

# 2. Datos para publicaciones.csv (con símbolos y nulos)
posts_data = {
    'usuario_id': [1, 1, 2, 3, 4],
    'likes': [150, 20, 5, 300, None],
    'donaciones_recibidas': ['$100', '$25.50', '$0', '$500', None]
}

# Guardar los archivos
pd.DataFrame(users_data).to_csv('data/raw/usuarios.csv', index=False)
pd.DataFrame(posts_data).to_csv('data/raw/publicaciones.csv', index=False)

print("✅ Archivos 'usuarios.csv' y 'publicaciones.csv' creados con éxito en data/raw/")