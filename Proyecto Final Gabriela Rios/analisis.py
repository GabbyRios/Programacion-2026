# =====================================================
# PROYECTO FINAL - FUNDAMENTOS DE PYTHON
# Sistema de Productividad de Registros Médicos
# Estudiante: Gabriela Rios
# =====================================================

# MÓDULO 2: ANALISIS.PY
#
# Este módulo permite analizar la información de
# producción de los trabajadores de Registros Médicos.
#
# Se calculan indicadores estadísticos como:
# - Cantidad de casos procesados por trabajador.
# - AHT promedio por trabajador.
# - Cantidad de casos por Queue.
# - Mayor y menor producción.
# - Promedio general de productividad.
# - Comparación de producción entre períodos.
#
# Los datos utilizados son ficticios y tienen
# fines educativos.


# =====================================================
# 1. IMPORTAR LIBRERÍAS Y FUNCIONES
# =====================================================

# Importamos Pandas para agrupar, filtrar y analizar datos.
import pandas as pd

# Importamos la función obtener_datos desde datos.py.
# Esta función permite cargar, validar y preparar el Excel.
from datos import obtener_datos


# =====================================================
# 2. CALCULAR LA PRODUCCIÓN POR TRABAJADOR
# =====================================================

def calcular_produccion(datos):

    # Agrupamos los registros por trabajador.
    # Cada fila del Excel representa un caso procesado.

    produccion = datos.groupby(
        "Nombre usuario"
    ).size()

    # Ordenamos los resultados de mayor a menor.
    produccion = produccion.sort_values(ascending=False)

    # Devolvemos los resultados.
    return produccion


# =====================================================
# 3. CALCULAR EL AHT PROMEDIO POR TRABAJADOR
# =====================================================

def calcular_aht(datos):

    # Agrupamos los registros por trabajador.
    # Calculamos el tiempo promedio utilizado
    # para procesar cada caso.

    aht = datos.groupby(
        "Nombre usuario"
    )["AHT (minutos)"].mean()

    # Redondeamos los resultados a dos decimales.
    aht = aht.round(2)

    return aht


# =====================================================
# 4. ANALIZAR LA PRODUCCIÓN POR QUEUE
# =====================================================

def analizar_queues(datos):

    # Agrupamos los registros según el tipo de Queue.
    #
    # Calculamos tres indicadores:
    # 1. Cantidad total de casos.
    # 2. AHT promedio en minutos.
    # 3. Tiempo total utilizado en minutos.

    queues = datos.groupby("Queue").agg(

        Total_casos=("Queue", "count"),

        AHT_promedio=("AHT (minutos)", "mean"),

        Tiempo_total=("AHT (minutos)", "sum")

    )

    # Redondeamos los resultados a dos decimales.
    queues = queues.round(2)

    return queues


# =====================================================
# 5. CALCULAR ESTADÍSTICAS GENERALES
# =====================================================

def estadisticas_generales(datos):

    # Calculamos la cantidad total de casos procesados.
    total_casos = len(datos)

    # Contamos la cantidad de trabajadores diferentes.
    total_trabajadores = datos[
        "Usuario (correo)"
    ].nunique()

    # Obtenemos la producción individual.
    produccion = calcular_produccion(datos)

    # Calculamos el promedio de casos por trabajador.
    promedio_produccion = produccion.mean()

    # Identificamos al trabajador con mayor producción.
    mayor_produccion = produccion.idxmax()

    # Identificamos al trabajador con menor producción.
    menor_produccion = produccion.idxmin()

    # Calculamos el AHT promedio general.
    aht_general = datos["AHT (minutos)"].mean()

    # Guardamos los indicadores en un diccionario.
    # Esto facilita utilizar los resultados en app.py.

    estadisticas = {

        "Total de casos": total_casos,

        "Total de trabajadores": total_trabajadores,

        "Promedio de casos": round(promedio_produccion, 2),

        "Mayor producción": mayor_produccion,

        "Casos mayor producción": int(produccion.max()),

        "Menor producción": menor_produccion,

        "Casos menor producción": int(produccion.min()),

        "AHT promedio general": round(aht_general, 2)

    }

    return estadisticas


# =====================================================
# 6. FILTRAR LA PRODUCCIÓN POR TRABAJADOR
# =====================================================

def filtrar_trabajador(datos, trabajador):

    # Convertimos los nombres a minúsculas para
    # facilitar la búsqueda sin importar mayúsculas.

    resultado = datos[
        datos["Nombre usuario"].str.lower()
        == trabajador.lower()
    ]

    return resultado


# =====================================================
# 7. FILTRAR LA PRODUCCIÓN POR QUEUE
# =====================================================

def filtrar_queue(datos, queue):

    # Seleccionamos únicamente los casos
    # correspondientes al Queue indicado.

    resultado = datos[
        datos["Queue"].str.lower() == queue.lower()
    ]

    return resultado


# =====================================================
# 8. FILTRAR LA PRODUCCIÓN POR FECHAS
# =====================================================

def filtrar_fechas(datos, fecha_inicio, fecha_fin):

    # Convertimos las fechas recibidas a formato datetime.
    # Si una fecha es incorrecta, devolvemos una tabla vacía.

    try:

        inicio = pd.to_datetime(
            fecha_inicio,
            format="%Y-%m-%d"
        )

        fin = pd.to_datetime(
            fecha_fin,
            format="%Y-%m-%d"
        )

    except (ValueError, TypeError):

        print("Error: Formato de fecha incorrecto.")
        print("Utilice el formato AAAA-MM-DD.")

        return pd.DataFrame()

    # Validamos que la fecha inicial no sea posterior
    # a la fecha final.

    if inicio > fin:

        print("Error: La fecha inicial es mayor que la final.")

        return pd.DataFrame()

    # Seleccionamos los registros dentro del período.

    resultado = datos[
        (datos["Fecha"] >= inicio) &
        (datos["Fecha"] <= fin)
    ]

    return resultado


# =====================================================
# 9. COMPARAR PRODUCCIÓN ENTRE DOS PERÍODOS
# =====================================================

def comparar_periodos(datos, inicio1, fin1, inicio2, fin2):

    # Obtenemos los registros de cada período.
    periodo1 = filtrar_fechas(datos, inicio1, fin1)

    periodo2 = filtrar_fechas(datos, inicio2, fin2)

    # Si alguna fecha es inválida, detenemos el análisis.
    if periodo1.empty and periodo2.empty:

        print("No hay registros para comparar.")

        return pd.DataFrame()

    # Contabilizamos los casos de cada trabajador
    # durante el primer período.

    produccion1 = periodo1.groupby(
        "Nombre usuario"
    ).size()

    # Contabilizamos los casos del segundo período.

    produccion2 = periodo2.groupby(
        "Nombre usuario"
    ).size()

    # Creamos una tabla con los resultados.

    comparacion = pd.DataFrame({

        "Periodo 1": produccion1,

        "Periodo 2": produccion2

    })

    # Reemplazamos los valores faltantes por cero.
    comparacion = comparacion.fillna(0).astype(int)

    # Calculamos la diferencia de producción.
    comparacion["Diferencia"] = (
        comparacion["Periodo 2"] -
        comparacion["Periodo 1"]
    )

    return comparacion


# =====================================================
# 10. CALCULAR PRODUCTIVIDAD MENSUAL
# =====================================================

def productividad_mensual(datos):

    # Agrupamos los registros por trabajador,
    # año y mes para analizar la producción mensual.

    mensual = datos.groupby(
        ["Nombre usuario", "Año", "Mes"]
    ).size()

    # Convertimos los resultados en una tabla.
    mensual = mensual.reset_index(
        name="Total_casos"
    )

    return mensual


# =====================================================
# 11. PRUEBA DEL MÓDULO ANALISIS.PY
# =====================================================

# Esta sección permite ejecutar y comprobar
# individualmente las funciones del módulo.
#
# Cuando analisis.py sea importado desde app.py,
# estas pruebas no se ejecutarán automáticamente.

if __name__ == "__main__":

    print("====================================")
    print(" ANÁLISIS DE PRODUCTIVIDAD")
    print(" REGISTROS MÉDICOS")
    print("====================================")

    # Cargamos los datos desde datos.py.
    datos = obtener_datos()

    # Verificamos que los datos se hayan cargado.
    if datos is not None and not datos.empty:

        # Mostramos la producción individual.
        print("\nPRODUCCIÓN POR TRABAJADOR:")
        print(calcular_produccion(datos))

        # Mostramos el AHT promedio por trabajador.
        print("\nAHT PROMEDIO POR TRABAJADOR:")
        print(calcular_aht(datos))

        # Mostramos el análisis por Queue.
        print("\nPRODUCCIÓN POR QUEUE:")
        print(analizar_queues(datos))

        # Mostramos las estadísticas generales.
        print("\nESTADÍSTICAS GENERALES:")

        estadisticas = estadisticas_generales(datos)

        # Utilizamos un ciclo para recorrer el diccionario.
        for indicador, valor in estadisticas.items():

            print(indicador, ":", valor)

        # Mostramos la productividad mensual.
        print("\nPRODUCTIVIDAD MENSUAL:")
        print(productividad_mensual(datos))

        # Realizamos una prueba de comparación de fechas.
        print("\nCOMPARACIÓN ENTRE DOS PERÍODOS:")

        comparacion = comparar_periodos(
            datos,
            "2026-12-01",
            "2026-12-10",
            "2026-12-11",
            "2026-12-20"
        )

        print(comparacion)

        print("\nAnálisis finalizado correctamente.")

    else:

        print("No se pudieron cargar los datos para el análisis.")