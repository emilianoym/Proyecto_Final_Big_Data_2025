# Seguridad y mantenimiento habitacional en Nueva York

**Proyecto final · Tópicos de Big Data · Grupo 511 · Ago–Dic 2026**

- Luis David Santoyo Romero
- Leonel Alessandro González Martínez
- Dominik Caleb Moreno Hernández
- Christian Mauricio Navarro Moreno
- Eduardo Emiliano Yépez Márquez

¿Cómo se distribuyeron las violaciones de mantenimiento y las quejas de edificios durante 2025? El análisis usa los cinco distritos de Nueva York. En HPD la fecha corresponde a la inspección y en 311 a la creación. Para vivienda se incluyen las solicitudes dirigidas a HPD.

## Archivos de entrega

| Archivo | Uso |
|---|---|
| `Presentacion_Vivienda_NYC_2025.pdf` | Presentación de 10 diapositivas con las cuatro visualizaciones, conclusiones y arquitectura. |
| `Proyecto_final_Databricks.ipynb` | Notebook importable para ejecutar el flujo en Databricks. |
| `Vivienda_NYC_2025.twbx` | Libro de Tableau con cuatro hojas, filtros y un dashboard. Incluye el corte inicial de referencia. |
| `Dashboard_interactivo.html` | Consulta local con filtros de distrito y periodo. Abre directamente en el navegador. |
| `Descargar_fuentes.py` | Descarga los registros públicos completos del alcance 2025 para la ingesta por archivos. |
| `Preparar_entorno.ps1` | Crea el entorno virtual local de Python dentro de la carpeta del proyecto. |
| `datos/` | Conteos oficiales de referencia, consultas de procedencia y CSV compatibles con el dashboard. |

## Ejecución verificada en Databricks

El notebook se ejecutó completo en Databricks Free Edition mediante el modo `api`. El corte de 2025 reconcilió **917,974 registros HPD** y **774,590 solicitudes 311**. Los conteos del archivo largo coincidieron fila por fila con el corte de referencia. La conexión incluida en el libro Tableau se empaquetó con el CSV exportado de Databricks.

- [Notebook con la ejecución](https://dbc-3d5c32e2-ca83.cloud.databricks.com/editor/notebooks/4376078249084651?o=7474653993485894)
- [Volumen del proyecto](https://dbc-3d5c32e2-ca83.cloud.databricks.com/explore/data/volumes/workspace/proyecto_final/vivienda_2025?o=7474653993485894), carpeta `nyc_2025/tableau`
- `Datos_Databricks_2025.zip` contiene los seis CSV exportados y el resultado de la conciliación.

## Ejecutar en Databricks

1. En Databricks abre **Workspace → Import** e importa el archivo `.ipynb`. Elige cómputo compatible con Unity Catalog.
2. En el selector catálogo, escribe el nombre del catálogo de tu workspace. Ejecuta la primera celda de código para crear el esquema `proyecto_final` y el volumen `vivienda_2025`. Si tu cuenta usa un esquema ya autorizado, cambia el valor del selector `esquema`.
3. Si el workspace permite consultar NYC Open Data directamente, selecciona `entrada = api`. En Free Edition, usa `entrada = archivos` cuando la API esté bloqueada. Desde una terminal con conexión ejecuta `python Descargar_fuentes.py entradas`, luego sube `hpd.csv` y `q311.csv` al directorio `entrada` que imprimió la primera celda. Revisa que sean los resultados del descargador.
4. Ejecuta todas las celdas. Revisa `auditoria_descartes`, las tablas Gold y el mensaje de conciliación. Desde el volumen descarga los CSV de la carpeta `tableau`. Antes de repetir con otro corte, conserva el CSV y las cifras de la ejecución anterior si los necesitas.
5. Abre el `.twbx` en Tableau Desktop. En la pestaña de datos cambia la conexión de texto al nuevo `tableau_vistas.csv`, y vuelve a guardar el libro como `.twbx`. La estructura y los campos coinciden con el CSV de referencia. Comprueba las cuatro vistas y los filtros antes de exponer. Si la edición instalada solicita localizar la conexión, elige el CSV manualmente. El HTML permite revisar los filtros y cifras de referencia sin instalar Tableau.

El corte incluido viene de consultas oficiales de Socrata agrupadas por distrito y mes, y por clase en HPD. Se consultó el 4 de diciembre de 2026. El notebook configura el procesamiento de registros individuales en Databricks. Se requiere un workspace autenticado para producir y registrar ese nuevo corte. Los orígenes son series vivas. Compara el CSV nuevo con el de referencia antes de reutilizar las cifras de la presentación.

## Campos de exportación para Tableau

El archivo `tableau_vistas.csv` guarda `vista`, `distrito`, `mes_grafico`, `categoria`, `serie` y `total`. Siempre usa **SUM(total)** y filtra cada hoja por su valor de `vista`. Los meses llevan un prefijo 01–12 para ordenar el eje.

| Vista | Filas | Columnas | Marca |
|---|---|---|---|
| Mensual | SUM(total) | categoria | Línea |
| Severidad | categoria | SUM(total) | Barras |
| Quejas | categoria | SUM(total) | Barras |
| Comparación | categoria y serie | SUM(total) | Barras por serie |

## Hallazgos del corte de referencia

- HPD registró **917,974** violaciones u órdenes. Junio **130,732** y noviembre **130,689** fueron los máximos mensuales.
- La clase **B** sumó **364,224** registros, el **39.7%**. La clase **C** sumó **278,208**, el **30.3%**. La clase **I**, asociada a órdenes, sumó **68,566**.
- Hubo **774,590** solicitudes 311 dirigidas a HPD. El Bronx encabezó esa fuente con **271,155** solicitudes y HPD con **320,509** registros. Dos solicitudes carecieron de distrito identificado.
- Manhattan tuvo **175,745** solicitudes 311 y **147,165** registros HPD. La diferencia de **28,580** compara volúmenes de sistemas distintos. La integración no establece una relación entre solicitudes e inspecciones individuales.

## Preparación para la exposición

1. **Presentación.** Expliquen la pregunta, por qué se usan dos fuentes y qué representa cada eje. Mencionen que ambos indicadores se cuentan por registro.
2. **Notebook.** Muestren el volumen en Unity Catalog, las tablas Bronze/Silver, los descartes, la unión SQL y los CSV Gold. Argumenten por qué se agrega antes de unir y cómo se reconcilian los totales.
3. **Tableau.** Abran las cuatro vistas del mismo dashboard. Cambien el distrito en la serie mensual y seleccionen un mes en la vista de comparación.
4. **Defensa individual.** Repasen Spark frente a PySpark y Databricks, arquitectura batch, Delta, unidad de análisis, reglas de deduplicación, umbral de Tukey y sesgos de los registros administrativos.

## Fuentes

- [NYC Open Data · Housing Maintenance Code Violations](https://data.cityofnewyork.us/d/wvxf-dwi5)
- [NYC Open Data · 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9)
- [HPD · Clases de severidad y órdenes](https://www.nyc.gov/site/hpd/services-and-information/clear-violations.page)
- [Databricks · Cargar CSV en Unity Catalog y limitaciones de Free Edition](https://docs.databricks.com/gcp/en/getting-started/import-visualize-data)
- [Tableau · Libros empaquetados](https://help.tableau.com/current/pro/desktop/en-us/save_savework_packagedworkbooks.htm)

