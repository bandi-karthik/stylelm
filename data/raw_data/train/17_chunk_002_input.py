sorted_df = df.sort(F.desc('class'))
sorted_df.show(3)

ordered_df = df.orderBy(F.desc('class'))
ordered_df.show(3)

df.schema
df.printSchema()
df.dtypes
df.show(3)

# Store ab_000 as an array so individual elements can be selected in later examples.
df = df.withColumn('ab_000', F.array(col('ab_000')))
total_ab000 = df.select(F.sum(F.col('ab_000')[0])).collect()[0][0]
df = df.withColumn('sum_ab000', F.lit(total_ab000))
df.show(5)

df = df.withColumn('aa_000', col('aa_000').cast(types.IntegerType()))
df.show(5)

df.select(F.max(col('ab_000'))).collect()[0][0]
class_window = Window.partitionBy('class').orderBy(F.desc('class'))
df = df.withColumn('agg_class', F.count('class').over(class_window))
df.show(5)
