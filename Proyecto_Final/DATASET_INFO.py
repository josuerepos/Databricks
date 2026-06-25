# Databricks notebook source
# DBTITLE 1,Dataset del Proyecto Final
# MAGIC %md
# MAGIC # Dataset del Proyecto Final
# MAGIC
# MAGIC ## Descripción General
# MAGIC
# MAGIC Para este proyecto utilizamos el **dataset TPC-DS** (Transaction Processing Performance Council - Decision Support), un benchmark estándar de la industria diseñado para evaluar sistemas de data warehousing y análisis de datos a gran escala.
# MAGIC
# MAGIC ## ¿Qué es TPC-DS?
# MAGIC
# MAGIC TPC-DS simula un entorno de **ventas al por menor** (retail) que incluye múltiples canales de venta:
# MAGIC * Tiendas físicas (store sales)
# MAGIC * Catálogo/correo
# MAGIC * Ventas en línea (web)
# MAGIC
# MAGIC El dataset replica un escenario empresarial realista con datos de ventas, inventario, clientes, promociones y análisis de productos.

# COMMAND ----------

# DBTITLE 1,Datos Utilizados
# MAGIC %md
# MAGIC ## Datos Utilizados en Este Proyecto
# MAGIC
# MAGIC ### Tabla Principal: `store_sales`
# MAGIC Contiene **~57.6 millones de transacciones** de ventas en tiendas físicas con información como:
# MAGIC * Fechas y horarios de venta
# MAGIC * Productos vendidos (items)
# MAGIC * Clientes
# MAGIC * Cantidades, precios y descuentos
# MAGIC * Costos mayoristas y precios netos
# MAGIC * Tickets de venta
# MAGIC
# MAGIC ### Tablas Dimensionales
# MAGIC * **`date_dim`**: ~73,000 registros con información de fechas (año, mes, trimestre, día de la semana, etc.)
# MAGIC * **`item`**: ~300,000 productos con categorías, marcas y características
# MAGIC * Otras dimensiones: clientes, tiendas, promociones, tiempo

# COMMAND ----------

# DBTITLE 1,Arquitectura Medallion
# MAGIC %md
# MAGIC ## Arquitectura del Proyecto
# MAGIC
# MAGIC Implementamos una **arquitectura medallion** de tres capas:
# MAGIC
# MAGIC ### 🥉 Bronze (Datos Crudos)
# MAGIC * Datos originales sin transformar del TPC-DS
# MAGIC * Carga directa desde la fuente
# MAGIC * Schema: `workspace.bronze`
# MAGIC
# MAGIC ### 🥈 Silver (Datos Limpios)
# MAGIC * Limpieza y estandarización de datos
# MAGIC * Eliminación de valores nulos y duplicados
# MAGIC * Enriquecimiento con dimensiones (fechas, productos)
# MAGIC * Creación de métricas calculadas (márgenes, categorías de venta, descuentos)
# MAGIC * Tabla: `workspace.silver.Fallas_pf_silver`
# MAGIC
# MAGIC ### 🥇 Gold (Análisis y Reportes)
# MAGIC * Agregaciones y métricas de negocio
# MAGIC * Datos optimizados para reportes y dashboards
# MAGIC * Proyecciones y análisis avanzados

# COMMAND ----------

# DBTITLE 1,Diagrama de Flujo del Proyecto
# MAGIC %md
# MAGIC <h2 style="text-align:center;">Diagrama de Flujo del Proyecto</h2>
# MAGIC
# MAGIC <table style="width:100%;">
# MAGIC   <tr>
# MAGIC     <td align="center">
# MAGIC       <img src="./Flujo.png" width="450">
# MAGIC     </td>
# MAGIC   </tr>
# MAGIC </table>

# COMMAND ----------

# DBTITLE 1,Flujo de Ejecución y Componentes
# MAGIC %md
# MAGIC ## Componentes del Proyecto
# MAGIC
# MAGIC | Componente | Tipo | Propósito |
# MAGIC |------------|------|--------|
# MAGIC | `01-silver` | Notebook | Transformación Bronze → Silver (limpieza y enriquecimiento) |
# MAGIC | `02-gold` | Notebook | Agregaciones y métricas de negocio |
# MAGIC | `03_gold_proyecciones` | Notebook | Proyecciones predictivas basadas en tendencias |
# MAGIC | `Proyecto_final_M2` | Dashboard | Visualización de métricas históricas y análisis |
# MAGIC | `Proyecto_M2_proyecciones` | Dashboard | Visualización de proyecciones y escenarios futuros |

# COMMAND ----------

# DBTITLE 1,Casos de Uso y Volumen de Datos
# MAGIC %md
# MAGIC ## Casos de Uso
# MAGIC
# MAGIC Con este dataset podemos responder preguntas como:
# MAGIC * ¿Cuáles son las tendencias de ventas por año/mes?
# MAGIC * ¿Qué productos tienen mayor margen de ganancia?
# MAGIC * ¿Cómo impactan las promociones en las ventas?
# MAGIC * ¿Cuál es el comportamiento de compra de los clientes?
# MAGIC * ¿Qué tiendas tienen mejor desempeño?
# MAGIC * ¿Cuáles son las proyecciones de ventas para los próximos 6 meses?
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Fuente**: [TPC-DS Benchmark](http://www.tpc.org/tpcds/)  
# MAGIC **Escala**: SF10 (Scale Factor 10)  
# MAGIC **Objetivo**: Proyecto final de análisis de datos con Databricks
