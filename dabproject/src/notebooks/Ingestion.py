# Databricks notebook source
dbutils.widgets.text("catalog_name", "")

# COMMAND ----------

catalog_name = dbutils.widgets.get("catalog_name")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM pyspark.information_schema.columns

# COMMAND ----------

spark.sql(f"SELECT * FROM {catalog_name}.information_schema.columns")

# COMMAND ----------


