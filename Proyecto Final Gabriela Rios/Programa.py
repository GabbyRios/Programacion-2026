# ==========================================
# PROYECTO FINAL
# Sistema de Productividad de Registros Médicos
# Gabriela Rios
# ==========================================

# Importamos las librerías necesarias
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# 1. LEER LOS DATOS DEL EXCEL
# ==========================================

def cargar_datos():

    archivo = Path(__file__).resolve().parent / "productividad_registros_medicos_ejemplo.xlsx"

    try:
        datos = pd.read_excel(archivo, engine="openpyxl")

        print("\nDatos cargados correctamente.")
        print("Total de registros:", len(datos))

        return datos

    except FileNotFoundError:
        print("Error: No se encontró el archivo Excel.")
        return None

    except Exception as error:
        print("Error al cargar los datos:", error)
        return None


# ==========================================
# 2. CONTABILIZAR LOS CASOS POR TRABAJADOR
# ==========================================

def calcular_produccion(datos):

    produccion = datos.groupby("Nombre usuario").size()

    print("\nPRODUCCIÓN POR TRABAJADOR")
    print(produccion)

    return produccion


# ==========================================
# 3. CALCULAR EL AHT PROMEDIO
# ==========================================

def calcular_aht(datos):

    aht = datos.groupby("Nombre usuario")["AHT (minutos)"].mean()

    print("\nAHT PROMEDIO POR TRABAJADOR")
    print(aht.round(2))

    return aht


# ==========================================
# 4. ANALIZAR LA PRODUCCIÓN POR QUEUE
# ==========================================

def analizar_queues(datos):

    queues = datos.groupby("Queue").agg(
        Casos=("Queue", "count"),
        AHT_promedio=("AHT (minutos)", "mean")
    )

    print("\nPRODUCCIÓN POR QUEUE")
    print(queues.round(2))

    return queues


# ==========================================
# 5. CALCULAR ESTADÍSTICAS GENERALES
# ==========================================

def estadisticas_generales(datos):

    total_casos = len(datos)

    produccion = datos.groupby("Nombre usuario").size()

    promedio = produccion.mean()

    mayor = produccion.idxmax()
    menor = produccion.idxmin()

    print("\nESTADÍSTICAS GENERALES")

    print("Total de casos:", total_casos)

    print(
        "Promedio de casos por trabajador:",
        round(promedio, 2)
    )

    print(
        "Mayor producción:",
        mayor,
        "-",
        produccion.max(),
        "casos"
    )

    print(
        "Menor producción:",
        menor,
        "-",
        produccion.min(),
        "casos"
    )

    print(
        "\nNota: La cantidad de casos no refleja por sí sola "
        "la complejidad del trabajo."
    )


# ==========================================
# 6. COMPARAR PRODUCCIÓN ENTRE DOS PERÍODOS
# ==========================================

def comparar_periodos(datos):

    datos = datos.copy()

    datos["Fecha"] = pd.to_datetime(datos["Fecha"])

    print("\nPRIMER PERÍODO")

    inicio1 = input("Fecha inicial (AAAA-MM-DD): ")
    fin1 = input("Fecha final (AAAA-MM-DD): ")

    print("\nSEGUNDO PERÍODO")

    inicio2 = input("Fecha inicial (AAAA-MM-DD): ")
    fin2 = input("Fecha final (AAAA-MM-DD): ")

    try:

        inicio1 = pd.to_datetime(inicio1, format="%Y-%m-%d")
        fin1 = pd.to_datetime(fin1, format="%Y-%m-%d")

        inicio2 = pd.to_datetime(inicio2, format="%Y-%m-%d")
        fin2 = pd.to_datetime(fin2, format="%Y-%m-%d")

        if inicio1 > fin1 or inicio2 > fin2:
            print("Error: Las fechas iniciales deben ser anteriores a las finales.")
            return

        periodo1 = datos[
            (datos["Fecha"] >= inicio1) &
            (datos["Fecha"] <= fin1)
        ]

        periodo2 = datos[
            (datos["Fecha"] >= inicio2) &
            (datos["Fecha"] <= fin2)
        ]

        produccion1 = periodo1.groupby("Nombre usuario").size()

        produccion2 = periodo2.groupby("Nombre usuario").size()

        comparacion = pd.DataFrame({
            "Periodo 1": produccion1,
            "Periodo 2": produccion2
        }).fillna(0).astype(int)

        comparacion["Diferencia"] = (
            comparacion["Periodo 2"] -
            comparacion["Periodo 1"]
        )

        print("\nCOMPARACIÓN DE PRODUCCIÓN")
        print(comparacion)

    except ValueError:
        print("Error: Ingrese las fechas en formato AAAA-MM-DD.")


# ==========================================
# 7. GENERAR GRÁFICOS
# ==========================================

def generar_graficos(datos):

    produccion = datos.groupby("Nombre usuario").size()

    plt.figure(figsize=(10, 6))

    produccion.plot(
        kind="bar",
        color="steelblue"
    )

    plt.title("Productividad por trabajador")
    plt.xlabel("Trabajadores")
    plt.ylabel("Cantidad de casos")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()
    plt.show()


# ==========================================
# 8. GENERAR REPORTE EN EXCEL
# ==========================================

def generar_reporte(datos):

    reporte = datos.groupby("Nombre usuario").agg(
        Total_casos=("Queue", "count"),
        AHT_promedio=("AHT (minutos)", "mean")
    )

    reporte = reporte.round(2)

    archivo_reporte = (
        Path(__file__).resolve().parent /
        "reporte_productividad.xlsx"
    )

    try:

        reporte.to_excel(archivo_reporte)

        print("\nReporte generado correctamente.")
        print("Archivo:", archivo_reporte)

    except PermissionError:
        print("Error: Cierre el reporte en Excel e intente nuevamente.")


# ==========================================
# 9. MENÚ PRINCIPAL
# ==========================================

def menu():

    datos = cargar_datos()

    if datos is None:
        return

    while True:

        print("\n===================================")
        print(" SISTEMA DE PRODUCTIVIDAD")
        print(" REGISTROS MÉDICOS")
        print("===================================")

        print("1. Producción por trabajador")
        print("2. AHT promedio")
        print("3. Producción por Queue")
        print("4. Estadísticas generales")
        print("5. Comparar producción entre períodos")
        print("6. Generar gráficos")
        print("7. Generar reporte Excel")
        print("8. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            calcular_produccion(datos)

        elif opcion == "2":
            calcular_aht(datos)

        elif opcion == "3":
            analizar_queues(datos)

        elif opcion == "4":
            estadisticas_generales(datos)

        elif opcion == "5":
            comparar_periodos(datos)

        elif opcion == "6":
            generar_graficos(datos)

        elif opcion == "7":
            generar_reporte(datos)

        elif opcion == "8":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")


# ==========================================
# 10. EJECUTAR EL PROGRAMA
# ==========================================

if __name__ == "__main__":
    menu()