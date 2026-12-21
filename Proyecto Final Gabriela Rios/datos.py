# =====================================================
# PROYECTO FINAL - FUNDAMENTOS DE PYTHON
# Sistema de Productividad de Registros Médicos
# Estudiante: Gabriela Rios
# =====================================================

# MÓDULO 1: DATOS.PY
# Este módulo permite cargar, validar, limpiar y preparar
# los datos de producción de los trabajadores.
#
# La información proviene de un archivo Excel que contiene
# datos ficticios de los colaboradores de Registros Médicos.


# =====================================================
# 1. IMPORTAR LAS LIBRERÍAS
# =====================================================

# Pandas permite leer y analizar archivos Excel.
import pandas as pd

# Path permite localizar archivos dentro de la carpeta
# del proyecto, independientemente de dónde se ejecute.
from pathlib import Path


# =====================================================
# 2. DEFINIR VARIABLES GLOBALES
# =====================================================

# Nombre del archivo que contiene los datos.
NOMBRE_ARCHIVO = "productividad_registros_medicos_ejemplo.xlsx"

# Ruta de la carpeta donde se encuentra este programa.
CARPETA_PROYECTO = Path(__file__).resolve().parent

# Ruta completa del archivo Excel.
RUTA_ARCHIVO = CARPETA_PROYECTO / NOMBRE_ARCHIVO

# Columnas necesarias para realizar el análisis.
COLUMNAS_REQUERIDAS = [
    "Nombre usuario",
    "Usuario (correo)",
    "Queue",
    "AHT (minutos)",
    "Fecha"
]

# Tipos de Queue utilizados en el departamento.
QUEUES_VALIDOS = [
    "New CMN",
    "CMN NR",
    "PN NR",
    "PN F/U",
    "CMN F/U",
    "urget"
]


# =====================================================
# 3. FUNCIÓN PARA CARGAR LOS DATOS
# =====================================================

def cargar_datos():

    # Esta función lee el archivo Excel utilizando Pandas.
    # Si el archivo no existe, muestra un mensaje de error.

    try:

        datos = pd.read_excel(
            RUTA_ARCHIVO,
            engine="openpyxl"
        )

        print("\nArchivo Excel cargado correctamente.")

        return datos

    except FileNotFoundError:

        print("\nERROR: No se encontró el archivo Excel.")
        print("Verifique que esté dentro de la carpeta del proyecto.")

        return None

    except Exception as error:

        # Controlamos otros errores que puedan ocurrir
        # durante la lectura del archivo.

        print("\nError al cargar los datos:", error)

        return None


# =====================================================
# 4. FUNCIÓN PARA VALIDAR LOS DATOS
# =====================================================

def validar_datos(datos):

    # Verificamos que el archivo contenga información.

    if datos is None:

        print("No hay datos disponibles.")

        return False

    if datos.empty:

        print("El archivo Excel está vacío.")

        return False

    # Revisamos que existan todas las columnas necesarias.

    for columna in COLUMNAS_REQUERIDAS:

        if columna not in datos.columns:

            print("Falta la columna:", columna)

            return False

    print("\nLas columnas del archivo son correctas.")

    return True


# =====================================================
# 5. FUNCIÓN PARA LIMPIAR LOS DATOS
# =====================================================

def limpiar_datos(datos):

    # Creamos una copia para no modificar los datos
    # originales del archivo Excel.

    datos_limpios = datos.copy()

    # Eliminamos registros que no tengan información
    # en las columnas necesarias para el análisis.

    datos_limpios = datos_limpios.dropna(
        subset=COLUMNAS_REQUERIDAS
    )

    # Convertimos el AHT a valores numéricos.
    # Los valores incorrectos se convierten en NaN.

    datos_limpios["AHT (minutos)"] = pd.to_numeric(
        datos_limpios["AHT (minutos)"],
        errors="coerce"
    )

    # Convertimos las fechas al formato de fecha de Pandas.

    datos_limpios["Fecha"] = pd.to_datetime(
        datos_limpios["Fecha"],
        errors="coerce"
    )

    # Eliminamos registros con fechas o AHT incorrectos.

    datos_limpios = datos_limpios.dropna(
        subset=["AHT (minutos)", "Fecha"]
    )

    # Conservamos solamente los AHT mayores que cero.

    datos_limpios = datos_limpios[
        datos_limpios["AHT (minutos)"] > 0
    ]

    # Verificamos que los Queue sean válidos.

    datos_limpios = datos_limpios[
        datos_limpios["Queue"].isin(QUEUES_VALIDOS)
    ]

    # No eliminamos filas repetidas automáticamente,
    # porque un trabajador puede procesar varios casos
    # del mismo Queue durante una misma fecha.

    print("\nLimpieza de datos completada.")

    return datos_limpios


# =====================================================
# 6. FUNCIÓN PARA PREPARAR LOS DATOS
# =====================================================

def preparar_datos(datos):

    # Creamos columnas adicionales para facilitar
    # el análisis de la productividad por períodos.

    datos_preparados = datos.copy()

    # Obtenemos el año de cada registro.

    datos_preparados["Año"] = (
        datos_preparados["Fecha"].dt.year
    )

    # Obtenemos el mes de cada registro.

    datos_preparados["Mes"] = (
        datos_preparados["Fecha"].dt.month
    )

    # Obtenemos el día de cada registro.

    datos_preparados["Día"] = (
        datos_preparados["Fecha"].dt.day
    )

    # Convertimos el AHT de minutos a horas.
    # Esta columna permitirá calcular el tiempo total.

    datos_preparados["AHT (horas)"] = (
        datos_preparados["AHT (minutos)"] / 60
    )

    print("\nDatos preparados correctamente.")

    return datos_preparados


# =====================================================
# 7. FUNCIÓN PRINCIPAL DEL MÓDULO
# =====================================================

def obtener_datos():

    # Esta función conecta los procedimientos anteriores:
    # cargar, validar, limpiar y preparar los datos.

    datos = cargar_datos()

    # Si los datos no son válidos, detenemos el proceso.

    if not validar_datos(datos):

        return None

    # Limpiamos los registros.

    datos = limpiar_datos(datos)

    # Verificamos que todavía existan registros válidos.

    if datos.empty:

        print("No quedaron registros válidos.")

        return None

    # Preparamos los datos para el análisis.

    datos = preparar_datos(datos)

    return datos


# =====================================================
# 8. EJECUTAR PRUEBA DEL MÓDULO
# =====================================================

# Esta sección permite probar datos.py individualmente.
# Cuando el módulo sea importado desde app.py,
# esta prueba no se ejecutará automáticamente.

if __name__ == "__main__":

    print("====================================")
    print(" SISTEMA DE PRODUCTIVIDAD")
    print(" REGISTROS MÉDICOS")
    print("====================================")

    datos = obtener_datos()

    if datos is not None:

        # Mostramos la cantidad total de registros.

        print("\nTotal de registros:", len(datos))

        # Mostramos los primeros cinco registros.

        print("\nPRIMEROS CINCO REGISTROS:")

        print(datos.head())

        # Mostramos los nombres de las columnas.

        print("\nCOLUMNAS DISPONIBLES:")

        print(datos.columns.tolist())

        # Mostramos la cantidad de trabajadores diferentes.

        trabajadores = datos["Usuario (correo)"].nunique()

        print("\nTotal de trabajadores:", trabajadores)

        print("\nPrueba del módulo finalizada correctamente.")