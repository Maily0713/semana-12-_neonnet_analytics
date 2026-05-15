import pandas as pd

def cargar_datos(ruta):
    """Criterio: Una función para cargar datos."""
    return pd.read_csv(ruta)

def manejar_nulos(df, estrategia='eliminar'):
    """Criterio: Una función para manejar valores nulos."""
    if estrategia == 'eliminar':
        return df.dropna()
    return df.fillna("Sin Datos")

def estandarizar_texto(df, columna):
    """Criterio: Estandarizar texto, minúsculas y quitar espacios."""
    df[columna] = df[columna].str.strip().str.lower()
    return df

def limpiar_moneda_o_simbolos(df, columna):
    """Criterio: Limpieza específica (quitar símbolos de moneda o IDs)."""
    # Ejemplo: quitar el símbolo '$' de una columna de 'monedas_virtuales'
    if columna in df.columns:
        df[columna] = df[columna].replace({r'\$': '', ',': ''}, regex=True).astype(float)
    return df