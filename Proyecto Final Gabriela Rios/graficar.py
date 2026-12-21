# =====================================================
# PROYECTO FINAL - FUNDAMENTOS DE PYTHON
# Sistema de Productividad de Registros Médicos
# Estudiante: Gabriela Rios
# =====================================================

# MÓDULO 3: GRAFICAR.PY
#
# Este módulo permite generar gráficos para visualizar
# la productividad de los trabajadores de Registros Médicos.
#
# Los gráficos permiten:
# 1. Comparar la producción entre trabajadores.
# 2. Analizar el AHT promedio por Queue.
# 3. Comparar la cantidad de casos por Queue.
#
# Los datos utilizados son ficticios y tienen
# fines educativos.


# =====================================================
# 1. IMPORTAR LIBRERÍAS Y FUNCIONES
# =====================================================

# Matplotlib permite crear gráficos estadísticos.
import matplotlib.pyplot as plt

# Path permite guardar las imágenes dentro de
# la carpeta donde se encuentra el proyecto.
from pathlib import Path

# Importamos la función que carga los datos del Excel.
from datos import obtener_datos

# Importamos las funciones del módulo analisis.py.
# Estas funciones realizan los cálculos estadísticos.
from analisis import (
    calcular_produccion,
    calcular_aht,
    analizar_queues
)


# =====================================================
# 2. DEFINIR VARIABLES GLOBALES
# =====================================================

# Ruta de la carpeta principal del proyecto.
CARPETA_PROYECTO = Path(__file__).resolve().parent

# Colores que utilizaremos en los gráficos.
COLOR_PRODUCCION = "steelblue"

COLOR_AHT = "seagreen"

COLOR_QUEUES = "mediumpurple"

# Tamaño de las figuras.
TAMANO_GRAFICO = (10, 6)


# =====================================================
# 3. GRÁFICO DE PRODUCTIVIDAD POR TRABAJADOR
# =====================================================

def graficar_produccion(datos):

    # Utilizamos la función de analisis.py para
    # obtener la cantidad de casos por trabajador.

    produccion = calcular_produccion(datos)

    # Verificamos que existan datos para graficar.
    if produccion.empty:

        print("No hay datos de producción para graficar.")

        return None

    # Creamos la figura y los ejes del gráfico.
    fig, ax = plt.subplots(figsize=TAMANO_GRAFICO)

    # Generamos un gráfico de barras.
    produccion.plot(
        kind="bar",
        color=COLOR_PRODUCCION,
        ax=ax
    )

    # Agregamos título y etiquetas.
    ax.set_title(
        "Productividad por trabajador",
        fontsize=14
    )

    ax.set_xlabel("Trabajadores")

    ax.set_ylabel("Cantidad de casos procesados")

    # Giramos los nombres para facilitar su lectura.
    plt.setp(
        ax.get_xticklabels(),
        rotation=45,
        ha="right"
    )

    # Agregamos los valores encima de cada barra.
    for barra in ax.patches:

        altura = barra.get_height()

        ax.annotate(
            f"{int(altura)}",
            (
                barra.get_x() + barra.get_width() / 2,
                altura
            ),
            ha="center",
            va="bottom"
        )

    # Ajustamos el diseño para evitar que se
    # corten los nombres y las etiquetas.
    fig.tight_layout()

    # Guardamos el gráfico como imagen PNG.
    ruta = CARPETA_PROYECTO / "grafico_productividad.png"

    fig.savefig(ruta, dpi=300, bbox_inches="tight")

    print("\nGráfico de productividad guardado correctamente.")
    print("Archivo:", ruta)

    # Devolvemos los ejes para poder reutilizarlos.
    return ax


# =====================================================
# 4. GRÁFICO DEL AHT PROMEDIO POR QUEUE
# =====================================================

def graficar_aht_queues(datos):

    # Utilizamos la función de analisis.py para
    # obtener las estadísticas por Queue.

    queues = analizar_queues(datos)

    # Verificamos que existan datos.
    if queues.empty:

        print("No hay datos de AHT para graficar.")

        return None

    # Seleccionamos el AHT promedio de cada Queue.
    aht = queues["AHT_promedio"]

    # Ordenamos los resultados de menor a mayor.
    aht = aht.sort_values()

    # Creamos la figura.
    fig, ax = plt.subplots(figsize=TAMANO_GRAFICO)

    # Generamos un gráfico de barras horizontales.
    aht.plot(
        kind="barh",
        color=COLOR_AHT,
        ax=ax
    )

    # Agregamos título y etiquetas.
    ax.set_title(
        "AHT promedio por Queue",
        fontsize=14
    )

    ax.set_xlabel("Tiempo promedio en minutos")

    ax.set_ylabel("Tipo de Queue")

    # Agregamos los valores de cada barra.
    for barra in ax.patches:

        ancho = barra.get_width()

        ax.annotate(
            f"{ancho:.1f}",
            (
                ancho,
                barra.get_y() + barra.get_height() / 2
            ),
            xytext=(5, 0),
            textcoords="offset points",
            va="center"
        )

    # Dejamos espacio para los valores.
    ax.set_xlim(0, max(aht) * 1.20)

    # Ajustamos el diseño.
    fig.tight_layout()

    # Guardamos el gráfico.
    ruta = CARPETA_PROYECTO / "grafico_aht_queues.png"

    fig.savefig(ruta, dpi=300, bbox_inches="tight")

    print("\nGráfico de AHT guardado correctamente.")
    print("Archivo:", ruta)

    return ax


# =====================================================
# 5. GRÁFICO DE PRODUCCIÓN POR QUEUE
# =====================================================

def graficar_produccion_queues(datos):

    # Obtenemos los indicadores por Queue.
    queues = analizar_queues(datos)

    # Verificamos que existan registros.
    if queues.empty:

        print("No hay datos de Queue para graficar.")

        return None

    # Seleccionamos la cantidad de casos.
    produccion = queues["Total_casos"]

    # Ordenamos los resultados.
    produccion = produccion.sort_values(ascending=False)

    # Creamos la figura.
    fig, ax = plt.subplots(figsize=TAMANO_GRAFICO)

    # Generamos el gráfico de barras.
    produccion.plot(
        kind="bar",
        color=COLOR_QUEUES,
        ax=ax
    )

    # Agregamos título y etiquetas.
    ax.set_title(
        "Cantidad de casos procesados por Queue",
        fontsize=14
    )

    ax.set_xlabel("Tipo de Queue")

    ax.set_ylabel("Cantidad de casos")

    # Ajustamos los nombres de los Queue.
    plt.setp(
        ax.get_xticklabels(),
        rotation=45,
        ha="right"
    )

    # Mostramos los valores sobre las barras.
    for barra in ax.patches:

        altura = barra.get_height()

        ax.annotate(
            f"{int(altura)}",
            (
                barra.get_x() + barra.get_width() / 2,
                altura
            ),
            ha="center",
            va="bottom"
        )

    # Ajustamos el diseño.
    fig.tight_layout()

    # Guardamos la imagen.
    ruta = CARPETA_PROYECTO / "grafico_produccion_queues.png"

    fig.savefig(ruta, dpi=300, bbox_inches="tight")

    print("\nGráfico de producción por Queue guardado.")
    print("Archivo:", ruta)

    return ax


# =====================================================
# 6. FUNCIÓN PARA GENERAR TODOS LOS GRÁFICOS
# =====================================================

def generar_todos_graficos(datos):

    # Creamos una lista con las funciones que
    # generan los gráficos del proyecto.

    funciones = [
        graficar_produccion,
        graficar_aht_queues,
        graficar_produccion_queues
    ]

    # Utilizamos un ciclo para ejecutar cada función.
    for funcion in funciones:

        funcion(datos)

    print("\nTodos los gráficos fueron generados.")

    # Mostramos las figuras en pantalla.
    plt.show()

    # Cerramos las figuras después de mostrarlas.
    plt.close("all")


# =====================================================
# 7. PRUEBA DEL MÓDULO GRAFICAR.PY
# =====================================================

# Esta sección permite probar los gráficos
# individualmente antes de integrarlos en app.py.
#
# Cuando graficar.py sea importado desde app.py,
# esta prueba no se ejecutará automáticamente.

if __name__ == "__main__":

    print("====================================")
    print(" GRÁFICOS DE PRODUCTIVIDAD")
    print(" REGISTROS MÉDICOS")
    print("====================================")

    # Cargamos los datos preparados desde datos.py.
    datos = obtener_datos()

    # Verificamos que existan registros válidos.
    if datos is not None and not datos.empty:

        # Generamos los tres gráficos.
        generar_todos_graficos(datos)

        print("\nPrueba del módulo finalizada correctamente.")

    else:

        print("No se pudieron cargar los datos para graficar.")
