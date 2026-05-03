df = df.withColumn('aa_000', col('aa_000').cast(types.IntegerType()))

df = df.withColumn('aa_00_roling', F.sum('aa_000').over(window.partitionBy('class').orderBy(F.asc('class')).rowsBetween(window.unboundedPreceding,window.currentRow)))

df.show(5)

window_spec = window.partitionBy('class').orderBy('class')

df = (df.withColumn('next_aa', F.lead(col('aa_000'),1).over(window_spec)).
      withColumn('before_aa', F.lag(col('aa_000'),1).over(window_spec)))

df.show(5)

df = df.withColumn('aa_lead_diff', col('aa_000') - col('next_aa'))

df = df.withColumn('row_number', F.row_number().over(window_spec))

df = df.cache()

tota_rows = df.count()

df_1 = df.filter(col('row_number')< tota_rows//2)
df_2 = df.filter(col('row_number')>= tota_rows//2)

inner_df = df_1.join(df_2, on ='class',how='inner')

crossjoin_df = df_1.crossJoin(df_2)

left_semi = df_1.join(df_2, on = 'class', how = 'left_semi') # returns rows from left df that have match in right df

left_anti = df_1.join(df_2, on = 'class', how='left_anti') # returns rows from left df that have NO match in right df

combined_df = df_1.unionByName(df_2)

combined_df.limit(5).show()

df.select(F.col('ac_000').like('123')).limit(2).show()

df.limit(3).show()

df.createOrReplaceTempView('readings')

spark.sql('select * from readings').show()

# spark.sql("""
# UPDATE READINGS
# SET CLASS = CASE 
#               WHEN CLASS = 1 THEN 1
#               WHEN CLASS = 0 THEN -1
#               ELSE CLASS
#             END
# """)


# NEED CREATE DELTA TABLE TO DO DML OPERATIONS

spark.sql("SELECT CAST(AB_000[0] AS INT) AS AB_INT FROM READINGS").show()

df.show(5)

spark.stop()
