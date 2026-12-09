"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE su respuesta con return.
Dentro de las funciones: no use print ni input, y no lea el CSV.
La tabla que reciben ya trae la columna "Saldo".

FUNCIÓN GUIADA
  1. filtrar_periodo(datos, inicio, fin)
       Devuelva solo las filas cuyo Año esté entre inicio y fin, ambos incluidos.

RETOS
  2. anios_saldo_menor(datos, limite)
       Devuelva las filas con Saldo menor que limite, mostrando solo las columnas
       "Año" y "Saldo".

  3. resumen(datos)
       Devuelva un diccionario con estas claves exactas:
         "anios"                → cantidad de registros
         "total_nacimientos"    → suma de los nacimientos
         "total_defunciones"    → suma de las defunciones
         "promedio_nacimientos" → promedio de los nacimientos

  4. anio_mayor(datos, columna)
       Busque la fila con el valor más alto en esa columna y devuelva una tupla
       (año, valor). Los dos deben ser números enteros.

  5. mi_pregunta(datos)                      ← LA INVENTA USTED
       Invente UNA pregunta propia sobre estos datos y respóndala con código.
       - Escriba la pregunta, en una oración, como docstring de la función.
       - Devuelva algo (tabla, número, diccionario o tupla); no use print.
       - No modifique la tabla recibida.
       - Debe funcionar con cualquier tabla de este formato.
       - No puede repetir una función que ya existe en el proyecto.

PRUEBAS
  6. Al final, dentro de  if __name__ == "__main__":
       - Pida la tabla a datos.py (importe preparar_datos). Si es None, no siga.
       - Llame a cada función y muestre lo que devuelve.

Ejecute:  python proyecto/analisis.py
Compruebe: python verificar.py analisis

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea

def filtrar_periodo(df, inicio, fin):
     filtro = (df["Año"] >= inicio) & (df["Año"] <= fin)
     return df[filtro]

def anios_saldo_menor(df, limite):
     filtro = df["Saldo"] < limite
     return df.loc[filtro, ["Año", "Saldo"]]

def resumen(df):
     return {
          "anios" : len(df),
          "total_nacimientos" : int(df["Nacimientos"].sum()),
          "total_defunciones" : int(df["Defunciones"].sum()),
          "promedio_nacimientos" : float(df["Nacimientos"].mean())
     }

def anio_mayor(df, columna):
     fila = df.loc[df[columna].idxmax()]
     return (int(fila["Año"]), int(fila[columna]))

def mi_pregunta(df):
     """
     ¿Cuál fue el año con el mayor saldo poblacional?
     """
     fila = df.loc[df["Saldo"].idxmax()]
     return (int(fila["Año"]), int(fila["Saldo"]))

if __name__ == "__main__":  # Importar la función preparar_datos() de datos.py y usarla para obtener la tabla
     from datos import preparar_datos

     tabla = preparar_datos()  # Invoco a la función preparar_datos() de datos.py

     if tabla is not None:
          print(filtrar_periodo(tabla, 1950, 1955))  # Muestro el resultado de filtrar_periodo
          print(filtrar_periodo(tabla, 2000, 2010))  # Muestro el resultado de filtrar_periodo
          print(resumen(tabla))  # Muestro el resultado de resumen
          print(anios_saldo_menor(tabla, 50000))
          print(anio_mayor(tabla, "Nacimientos"))
          print(anio_mayor(tabla, "Defunciones"))
          print(mi_pregunta(tabla))

     #print(tabla.tail())