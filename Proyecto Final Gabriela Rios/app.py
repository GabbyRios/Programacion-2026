# =====================================================
# PROYECTO FINAL - FUNDAMENTOS DE PYTHON
# Sistema de Productividad de Registros Médicos
# Estudiante: Gabriela Rios
# =====================================================

# MÓDULO 4: APP.PY
#
# Este es el programa principal del proyecto.
#
# Su función es conectar los módulos:
# datos.py, analisis.py y graficar.py.
#
# El programa permite:
# 1. Consultar la producción por trabajador.
# 2. Calcular el AHT promedio.
# 3. Analizar los casos por Queue.
# 4. Consultar estadísticas generales.
# 5. Filtrar casos por trabajador.
# 6. Comparar la producción entre períodos.
# 7. Generar gráficos.
# 8. Salir del sistema.
#
# Los datos utilizados son ficticios y tienen
# fines educativos.


# =====================================================
# 1. IMPORTAR LIBRERÍAS Y MÓDULOS
# =====================================================

# Importamos la función que carga y prepara el Excel.
from datos import obtener_datos

# Importamos las funciones del módulo de análisis.
from analisis import (
    calcular_produccion,
    calcular_aht,
    analizar_queues,
    estadisticas_generales,
    filtrar_trabajador,
    filtrar_queue,
    comparar_periodos,
    productividad_mensual
)

# Importamos la función que genera los gráficos.
from graficar import generar_todos_graficos


# =====================================================
# 2. DEFINIR VARIABLES GLOBALES
# =====================================================

# Nombre del sistema.
NOMBRE_SISTEMA = "SISTEMA DE PRODUCTIVIDAD"

# Nombre del departamento.
DEPARTAMENTO = "REGISTROS MÉDICOS"

# Mensaje de bienvenida.
MENSAJE_BIENVENIDA = "Bienvenido al sistema de análisis"

# Mensaje de despedida.
MENSAJE_SALIDA = "Gracias por utilizar el sistema"


# =====================================================
# 3. MOSTRAR EL MENÚ PRINCIPAL
# =====================================================

def mostrar_menu():

    # Esta función muestra las opciones disponibles
    # para que el usuario seleccione qué desea consultar.

    print("\n====================================")
    print(NOMBRE_SISTEMA)
    print(DEPARTAMENTO)
    print("====================================")

    print("1. Producción por trabajador")
    print("2. AHT promedio por trabajador")
    print("3. Producción por Queue")
    print("4. Estadísticas generales")
    print("5. Filtrar casos por trabajador")
    print("6. Comparar producción entre períodos")
    print("7. Generar gráficos")
    print("8. Productividad mensual")
    print("9. Filtrar casos por Queue")
    print("10. Salir")


# =====================================================
# 4. CONSULTAR PRODUCCIÓN POR TRABAJADOR
# =====================================================

def consultar_produccion(datos):

    # Utilizamos la función de analisis.py para
    # calcular cuántos casos procesó cada trabajador.

    produccion = calcular_produccion(datos)

    print("\nPRODUCCIÓN POR TRABAJADOR")
    print(produccion)

    return produccion


# =====================================================
# 5. CONSULTAR AHT PROMEDIO
# =====================================================

def consultar_aht(datos):

    # Calculamos el tiempo promedio utilizado
    # por cada trabajador para procesar sus casos.

    aht = calcular_aht(datos)

    print("\nAHT PROMEDIO POR TRABAJADOR")
    print(aht)

    return aht


# =====================================================
# 6. CONSULTAR PRODUCCIÓN POR QUEUE
# =====================================================

def consultar_queues(datos):

    # Analizamos la cantidad de casos y el tiempo
    # promedio utilizado en cada tipo de Queue.

    queues = analizar_queues(datos)

    print("\nPRODUCCIÓN POR QUEUE")
    print(queues)

    return queues


# =====================================================
# 7. MOSTRAR ESTADÍSTICAS GENERALES
# =====================================================

def consultar_estadisticas(datos):

    # Obtenemos los indicadores generales.
    # Los resultados se almacenan en un diccionario.

    estadisticas = estadisticas_generales(datos)

    print("\nESTADÍSTICAS GENERALES")

    # Recorremos el diccionario mediante un ciclo.
    for indicador, valor in estadisticas.items():

        print(indicador, ":", valor)

    return estadisticas


# =====================================================
# 8. FILTRAR CASOS POR TRABAJADOR
# =====================================================

def consultar_trabajador(datos):

    # Mostramos los nombres disponibles para facilitar
    # la selección del trabajador.

    trabajadores = sorted(
        datos["Nombre usuario"].unique().tolist()
    )

    print("\nTRABAJADORES DISPONIBLES:")

    # Recorremos la lista de trabajadores.
    for trabajador in trabajadores:

        print("-", trabajador)

    # Solicitamos el nombre del trabajador.
    nombre = input(
        "\nIngrese el nombre del trabajador: "
    ).strip()

    # Utilizamos la función de filtrado.
    resultado = filtrar_trabajador(datos, nombre)

    # Verificamos si existen registros.
    if resultado.empty:

        print("\nNo se encontraron casos para ese trabajador.")

    else:

        print("\nCASOS DEL TRABAJADOR")
        print(resultado.to_string(index=False))

        print("\nTotal de casos:", len(resultado))

    return resultado


# =====================================================
# 9. COMPARAR PRODUCCIÓN ENTRE DOS PERÍODOS
# =====================================================

def consultar_periodos(datos):

    # Solicitamos las fechas del primer período.

    print("\nPRIMER PERÍODO")

    inicio1 = input(
        "Fecha inicial (AAAA-MM-DD): "
    )

    fin1 = input(
        "Fecha final (AAAA-MM-DD): "
    )

    # Solicitamos las fechas del segundo período.

    print("\nSEGUNDO PERÍODO")

    inicio2 = input(
        "Fecha inicial (AAAA-MM-DD): "
    )

    fin2 = input(
        "Fecha final (AAAA-MM-DD): "
    )

    # Comparamos los casos procesados en ambos períodos.

    comparacion = comparar_periodos(
        datos,
        inicio1,
        fin1,
        inicio2,
        fin2
    )

    # Verificamos si existen resultados.
    if comparacion.empty:

        print("\nNo hay resultados para mostrar.")

    else:

        print("\nCOMPARACIÓN ENTRE PERÍODOS")
        print(comparacion)

    return comparacion


# =====================================================
# 10. CONSULTAR PRODUCTIVIDAD MENSUAL
# =====================================================

def consultar_productividad_mensual(datos):

    # Agrupamos los registros por trabajador,
    # año y mes para conocer su producción mensual.

    mensual = productividad_mensual(datos)

    print("\nPRODUCTIVIDAD MENSUAL")

    print(mensual.to_string(index=False))

    return mensual


# =====================================================
# 11. FILTRAR CASOS POR QUEUE
# =====================================================

def consultar_queue_especifico(datos):

    # Creamos una lista con los Queue disponibles.
    queues = sorted(
        datos["Queue"].unique().tolist()
    )

    print("\nQUEUES DISPONIBLES:")

    # Mostramos las opciones.
    for queue in queues:

        print("-", queue)

    # Solicitamos el Queue que desea consultar.
    queue_seleccionado = input(
        "\nIngrese el Queue: "
    ).strip()

    # Filtramos los registros.
    resultado = filtrar_queue(
        datos,
        queue_seleccionado
    )

    # Validamos los resultados.
    if resultado.empty:

        print("\nNo se encontraron casos para ese Queue.")

    else:

        print("\nCASOS DEL QUEUE SELECCIONADO")
        print(resultado.to_string(index=False))

        print("\nTotal de casos:", len(resultado))

    return resultado


# =====================================================
# 12. GENERAR GRÁFICOS
# =====================================================

def consultar_graficos(datos):

    # Esta función ejecuta los gráficos definidos
    # en graficar.py.
    #
    # Los gráficos se guardan como imágenes PNG
    # dentro de la carpeta del proyecto.

    print("\nGENERANDO GRÁFICOS...")

    generar_todos_graficos(datos)

    print("\nGráficos generados correctamente.")


# =====================================================
# 13. FUNCIÓN PRINCIPAL DEL PROGRAMA
# =====================================================

def main():

    # Mostramos el mensaje de bienvenida.
    print("\n", MENSAJE_BIENVENIDA)

    # Cargamos, validamos y preparamos los datos.
    datos = obtener_datos()

    # Verificamos que los datos sean válidos.
    if datos is None or datos.empty:

        print("\nNo se pudieron cargar los datos.")
        print("El programa finalizará.")

        return

    # Mostramos la cantidad de registros disponibles.
    print("\nDatos cargados correctamente.")
    print("Total de registros:", len(datos))

    # Utilizamos un ciclo while para mantener
    # el menú activo hasta que el usuario decida salir.

    while True:

        # Mostramos las opciones del sistema.
        mostrar_menu()

        # Solicitamos una opción al usuario.
        opcion = input(
            "\nSeleccione una opción: "
        ).strip()

        # Evaluamos la opción seleccionada.

        if opcion == "1":

            consultar_produccion(datos)

        elif opcion == "2":

            consultar_aht(datos)

        elif opcion == "3":

            consultar_queues(datos)

        elif opcion == "4":

            consultar_estadisticas(datos)

        elif opcion == "5":

            consultar_trabajador(datos)

        elif opcion == "6":

            consultar_periodos(datos)

        elif opcion == "7":

            consultar_graficos(datos)

        elif opcion == "8":

            consultar_productividad_mensual(datos)

        elif opcion == "9":

            consultar_queue_especifico(datos)

        elif opcion == "10":

            print("\n", MENSAJE_SALIDA)

            # Finalizamos el ciclo y el programa.
            break

        else:

            # Controlamos las opciones incorrectas.
            print("\nOpción inválida.")
            print("Seleccione un número del 1 al 10.")


# =====================================================
# 14. EJECUTAR EL PROGRAMA PRINCIPAL
# =====================================================

# Esta condición permite ejecutar el programa
# únicamente cuando app.py se inicia directamente.

if __name__ == "__main__":

    main()