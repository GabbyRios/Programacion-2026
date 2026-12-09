"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  2. Las imágenes se guardan en la carpeta del proyecto: arme cada nombre con la
     carpeta de ESTE archivo (use __file__ y .parent).

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo                   (pide año inicial y final)
            3. Años con saldo menor que un límite
            4. Año récord de nacimientos y de defunciones
            5. Mi pregunta                      (muestre la pregunta y su respuesta)
            6. Gráfico de tendencia             (guarda grafico.png y lo muestra)
            7. Gráfico de un periodo            (pide los años; guarda grafico_periodo.png)
            8. Barras del saldo de un periodo   (pide los años; guarda grafico_saldo.png)
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if __name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea

from datos import preparar_datos

from analisis import (
    filtrar_periodo,
    resumen,
    anios_saldo_menor,
    anio_mayor,
    mi_pregunta
)

from pathlib import Path

CARPETA = Path(__file__).parent
GRAFICO = CARPETA / "grafico.png"
GRAFICO_PERIODO = CARPETA / "grafico_periodo.png"
GRAFICO_SALDO = CARPETA / "grafico_saldo.png"

df = preparar_datos()

if df is None:
    input("Cerrando el sistema porque no se pudo cargar los datos. Presione Enter para salir...")

else:
    print("Bienvenido al sistema de análisis de nacimientos y defunciones.")

    while True:

        print("\nMenú:")
        print("1. Resumen general")
        print("2. Ver un periodo")
        print("3. Años con saldo menor que un límite")
        print("4. Año récord de nacimientos y de defunciones")
        print("5. Mi pregunta")
        print("6. Gráfico de tendencia")
        print("7. Gráfico de un periodo")
        print("8. Barras del saldo de un periodo")
        print("0. Salir")

        try:
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                reporte = resumen(df)
                print("Resumen general:")
                print(f"Cantidad de registros: {reporte['anios']}")
                print(f"Total de nacimientos: {reporte['total_nacimientos']}")
                print(f"Total de defunciones: {reporte['total_defunciones']}")
                print(f"Promedio de nacimientos: {reporte['promedio_nacimientos']}")

            elif opcion == "2":
                inicio = int(input("Ingrese el año inicial: "))
                fin = int(input("Ingrese el año final: "))
                periodo = filtrar_periodo(df, inicio, fin)
                print(periodo)

            elif opcion == "3":
                limite = int(input("Ingrese el límite: "))
                print(anios_saldo_menor(df, limite))

            elif opcion == "4":
                print("Récord de nacimientos:")
                print(anio_mayor(df, "Nacimientos"))
                print("Récord de defunciones:")
                print(anio_mayor(df, "Defunciones"))

            elif opcion == "5":
                print("¿Cuál fue el año con el mayor saldo poblacional?")
                print(mi_pregunta(df))

            elif opcion == "6":
                print("Función pendiente en graficos.py")

            elif opcion == "7":
                print("Función pendiente en graficos.py")

            elif opcion == "8":
                print("Función pendiente en graficos.py")

            elif opcion == "0":
                print("Saliendo del sistema.")
                break

            else:
                print("Opción no válida. Por favor, intente de nuevo.")

        except ValueError:
            print("Debe ingresar números válidos.")