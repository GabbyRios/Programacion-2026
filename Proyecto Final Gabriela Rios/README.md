# Sistema de Productividad de Registros Médicos

## Autora
Gabriela Rios

## Descripción del proyecto
Este proyecto consiste en desarrollar una aplicación en Python
para analizar la productividad de los trabajadores del
departamento de Registros Médicos.

El sistema permite conocer la cantidad de casos procesados,
calcular el AHT promedio, comparar resultados entre períodos
y generar gráficos estadísticos.

## Objetivo
Desarrollar una aplicación que permita analizar la producción
de los trabajadores mediante indicadores estadísticos que
faciliten la evaluación de los procesos y la identificación
de oportunidades de mejora.

## Fuente de datos
Se utiliza un archivo Excel con datos ficticios de
7 trabajadores y 155 casos procesados.

Las variables principales son:
- Nombre del trabajador.
- Correo del usuario.
- Queue.
- AHT en minutos.
- Fecha de procesamiento.

## Herramientas utilizadas
- Python
- Pandas
- Matplotlib
- Openpyxl
- Visual Studio Code

## Estructura del proyecto

- datos.py: Carga, validación y limpieza de datos.
- analisis.py: Cálculos estadísticos e indicadores.
- graficar.py: Generación de gráficos.
- app.py: Menú principal del sistema.

## Instrucciones de ejecución

1. Descargar los archivos del proyecto.
2. Instalar las librerías necesarias:

   python -m pip install pandas matplotlib openpyxl

3. Mantener el Excel y los cuatro módulos Python
   dentro de la misma carpeta.

4. Ejecutar el archivo principal:

   python app.py

5. Seleccionar una opción del menú para consultar
   los resultados.

## Resultados esperados
- Identificar la cantidad de casos por trabajador.
- Calcular el AHT promedio.
- Comparar la producción entre períodos.
- Analizar la cantidad de casos por Queue.
- Generar gráficos de productividad.

## Limitaciones
Los datos utilizados son ficticios y tienen fines educativos.

La cantidad de casos procesados no representa por sí sola
una evaluación completa del desempeño, debido a las
diferencias de complejidad entre los tipos de Queue.