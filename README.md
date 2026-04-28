# 📊 Sales Performance & Margin Analysis Dashboard

## 🎯 Objetivo del Proyecto
Este dashboard fue diseñado para proporcionar una visión integral del rendimiento de ventas y rentabilidad. Permite a los gerentes de ventas identificar rápidamente los productos estrella, monitorear la salud financiera a través del margen de contribución y analizar tendencias temporales mediante un flujo de datos profesional.

## 🛠️ Stack Tecnológico
- **Power BI**: Visualización de datos y modelado.
- **DAX**: Creación de medidas complejas e Inteligencia de Tiempo.
- **Python (Pandas/Numpy)**: Generación y limpieza de datos sintéticos.
- **Power Query**: Transformación de datos (ETL) y diseño parametrizado.

## 🏗️ Arquitectura de Datos (Modelo de Estrella)
El proyecto utiliza un modelo de estrella para optimizar el rendimiento de las consultas y facilitar la escalabilidad:
- **Hechos (Fact Table)**: `Hechos_Ventas` (Transacciones de venta).
- **Dimensiones (Dim Tables)**: `Dim_Productos`, `Dim_Clientes`, `Dim_Calendario`.



## 📈 Funcionalidades Clave
- **Análisis de Margen**: Cálculo dinámico del % de margen bruto utilizando funciones iterativas como `SUMX` y navegación entre tablas con `RELATED`.
- **Top N Analysis**: Visualización automatizada de los 5 productos con mayor facturación mediante filtros de nivel visual.
- **Time Intelligence**: Filtros dinámicos y medidas comparativas para análisis de tendencias temporales.
- **Diseño Parametrizado**: Uso de parámetros de Power Query para facilitar la migración de rutas de archivos entre diferentes entornos.

## 🚀 Pasos Detallados para la Ejecución

Para visualizar y trabajar con este proyecto en tu entorno local, sigue estas instrucciones:

### 1. Clonar el repositorio
Descarga los archivos a tu máquina local:
```bash
git clone [https://github.com/TU_USUARIO/NOMBRE_REPOSITORIO.git](https://github.com/TU_USUARIO/NOMBRE_REPOSITORIO.git)


**Estructura de carpetas**

Para que el reporte funcione correctamente, asegúrate de mantener la siguiente estructura:

/Data: Carpeta con los archivos CSV fuente.

/Scripts: Código fuente en Python para la generación de datos.

Raíz: Archivo .pbix de Power BI.

**Configuración del Parámetro de Ruta** (Obligatorio)

Debido a que las fuentes de datos son locales, debes actualizar el parámetro de ruta en Power BI para que el modelo encuentre los archivos:

Abrir el reporte: Ejecuta el archivo .pbix en Power BI Desktop.

Acceder a Parámetros: En la pestaña Inicio, despliega el menú de Transformar datos y selecciona Editar parámetros.

Actualizar Ruta:

Copia la ruta absoluta de la carpeta /Data en tu ordenador (ejemplo: C:\Usuarios\Nombre\Documentos\Proyecto\Data\).

Nota importante: Asegúrate de incluir la barra invertida \ al final de la ruta.

Pega la ruta en el campo de valor del parámetro y pulsa Aceptar.

Aplicar Cambios: Haz clic en el botón Aplicar cambios que aparecerá en la franja amarilla superior para refrescar los datos.

**Desarrollado por:**

David Fernando Monsalve | power Bi Developer | Data Engineer | RPA Developer