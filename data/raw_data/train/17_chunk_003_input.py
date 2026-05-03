df = df.withColumn('aa_000', col('aa_000').cast(types.IntegerType()))
rolling_window = Window.partitionBy('class').orderBy(F.asc('class')).rowsBetween(Window.unboundedPreceding, Window.currentRow)
df = df.withColumn('aa_00_roling', F.sum('aa_000').over(rolling_window))
df.show(5)

class_order_window = Window.partitionBy('class').orderBy('class')
df = (df
      .withColumn('next_aa', F.lead(col('aa_000'), 1).over(class_order_window))
      .withColumn('before_aa', F.lag(col('aa_000'), 1).over(class_order_window)))
df.show(5)

df = df.withColumn('aa_lead_diff', col('aa_000') - col('next_aa'))
df.show(5)
df = df.withColumn('row_number', F.row_number().over(class_order_window))
df = df.cache()

total_rows = df.count()
df_1 = df.filter(col('row_number') < total_rows // 2)
df_2 = df.filter(col('row_number') >= total_rows // 2)
df_1.show(5)

inner_df = df_1.join(df_2, on='class', how='inner')
crossjoin_df = df_1.crossJoin(df_2)
left_semi = df_1.join(df_2, on='class', how='left_semi')
left_anti = df_1.join(df_2, on='class', how='left_anti')

combined_df = df_1.unionByName(df_2)
combined_df.limit(5).show()

df.select(F.col('ac_000').like('123')).limit(2).show()
df.limit(3).show()

df.createOrReplaceTempView('readings')
spark.sql('select * from readings').show()

# Delta tables are required before Spark SQL DML operations such as UPDATE can be used.
spark.sql('SELECT CAST(AB_000[0] AS INT) AS AB_INT FROM READINGS').show()
df.show(5)
spark.stop()
