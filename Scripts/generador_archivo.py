import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Configuración de registros
n_ventas = 6000 

# 1. Generar Tabla de PRODUCTOS (Dimensión)
productos = pd.DataFrame({
    'ID_Producto': [f'PROD{i:03}' for i in range(1, 21)],
    'Nombre_Producto': [f'Producto Modelo {chr(65+i)}' for i in range(20)],
    'Categoria': random.choices(['Electrónica', 'Hogar', 'Oficina', 'Deportes'], k=20),
    'Costo_Unitario': [round(random.uniform(10, 500), 2) for _ in range(20)]
})

# 2. Generar Tabla de CLIENTES (Dimensión)
clientes = pd.DataFrame({
    'ID_Cliente': [f'CLI{i:04}' for i in range(1, 101)],
    'Nombre_Cliente': [f'Cliente Anonimo {i}' for i in range(1, 101)],
    'Segmento': random.choices(['Corporativo', 'Consumidor', 'Pequeña Empresa'], k=100),
    'Pais': 'Colombia'
})

# 3. Generar Tabla de VENTAS (Hechos) con Lógica de Negocio Real
fechas = [datetime(2024, 1, 1) + timedelta(days=random.randint(0, 1094)) for _ in range(n_ventas)]

# Creamos una lista para los precios de venta basados en el costo del producto seleccionado
precios_venta = []
ids_productos_ventas = random.choices(productos['ID_Producto'], k=n_ventas)

for pid in ids_productos_ventas:
    # Buscamos el costo de ese producto específico
    costo = productos.loc[productos['ID_Producto'] == pid, 'Costo_Unitario'].values[0]
    # El precio será el costo + un margen de ganancia del 20% al 60%
    precio = costo * random.uniform(1.20, 1.60)
    precios_venta.append(round(precio, 2))

ventas = pd.DataFrame({
    'ID_Venta': range(1, n_ventas + 1),
    'Fecha': fechas,
    'ID_Producto': ids_productos_ventas,
    'ID_Cliente': random.choices(clientes['ID_Cliente'], k=n_ventas),
    'Cantidad': [random.randint(1, 10) for _ in range(n_ventas)],
    'Precio_Venta': precios_venta  # Ahora el precio siempre es mayor al costo
})

# --- INYECTAR "SUCIEDAD" ---
ventas = pd.concat([ventas, ventas.head(15)], ignore_index=True)
for _ in range(40):
    ventas.loc[random.randint(0, n_ventas), 'ID_Producto'] = np.nan
ventas.loc[0, 'Fecha'] = "2024-13-45" 

# 4. Exportar a CSV
ruta = r'C:\Users\dafem\OneDrive\Documentos\Power BI\Demo\\'
productos.to_csv(ruta + 'Dim_Productos.csv', index=False, encoding='utf-8-sig')
clientes.to_csv(ruta + 'Dim_Clientes.csv', index=False, encoding='utf-8-sig')
ventas.to_csv(ruta + 'Hechos_Ventas.csv', index=False, encoding='utf-8-sig')

print("¡Archivos actualizados con márgenes positivos!")