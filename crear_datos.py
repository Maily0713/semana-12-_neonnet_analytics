import pandas as pd
import os

# Crear carpetas si no existen
os.makedirs('data/raw', exist_ok=True)

# Crear datos sucios para Usuarios
data_usuarios = {
    'usuario_id': [1, 2, 3, 4, 5],
    'nombre_usuario': [' NEON_SAMURAI', 'cyber_punk ', '  Ghost_Shell', None, 'CYBER_PUNK '],
    'tipo_cuenta': ['Premium', 'Basica', 'Premium', 'Basica', 'Basica']
}
pd.DataFrame(data_usuarios).to_csv('data/raw/usuarios.csv', index=False)

# Crear datos sucios para Publicaciones
data_posts = {
    'usuario_id': [1, 1, 2, 3, 4],
    'likes': [150, 20, None, 300, 10],
    'donaciones_recibidas': ['$100', '$20.5', '$0', None, '$5.10']
}
pd.DataFrame(data_posts).to_csv('data/raw/publicaciones.csv', index=False)

print("✅ Archivos de prueba creados en data/raw/")