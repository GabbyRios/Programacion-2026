from datos import preparar_datos

datos = preparar_datos()

datos_2021 = datos[datos["Año"] == 2021]

print("FUENTES")
print(datos_2021.groupby("Fuente")["Energia_Total"].sum())

print("\nPLANTAS")
print(
    datos_2021.groupby("Planta")["Energia_Total"]
    .sum()
    .sort_values(ascending=False)
)

from datos import preparar_datos
from analisis import resumen

datos = preparar_datos()

print(resumen(datos))

from datos import preparar_datos

datos = preparar_datos()

tabla = (
    datos.groupby("Año")["Energia_Total"]
    .sum()
    .sort_values()
    / 1000000
)

print(tabla)

from datos import preparar_datos

datos = preparar_datos()

datos_2024 = datos[datos["Año"] == 2024]

print(
    datos_2024.groupby("Planta")["Energia_Total"]
    .sum()
    .sort_values(ascending=False)
)