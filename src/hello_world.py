# Databricks notebook source

# COMMAND ----------
name = dbutils.widgets.getAll().get("name", "No One")


# COMMAND ----------
print(f"Hello World, I am {name} !")