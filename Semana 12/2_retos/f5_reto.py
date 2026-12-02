"""FILTRO 5 · RETO — Preguntas sobre la población
Cargue el CSV en datos y cree:

  columna "Razon"   nacimientos divididos entre defunciones
  pocos             filas con Razon menor que 2, solo columnas "Año" y "Razon"
  top5              los 5 años con MÁS nacimientos, solo "Año" y "Nacimientos",
                    del mayor al menor
  anio_menor_saldo  el año donde (nacimientos - defunciones) fue más pequeño

Pista para el último: investigue idxmin.
RESULTADO ESPERADO: pocos tiene 4 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r5
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

datos["Razon"] = datos["Nacimientos"] / datos["Defunciones"]

pocos = datos.loc[datos["Razon"] < 2, ["Año", "Razon"]]

top5 = datos[["Año", "Nacimientos"]].sort_values(
    by="Nacimientos",
    ascending=False
).head(5)

datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]

anio_menor_saldo = datos.loc[datos["Saldo"].idxmin(), "Año"]

print(pocos)
print(top5)
print("Año con menor saldo:", anio_menor_saldo)
