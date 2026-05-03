sorted_df = df.sort(F.desc('class'))
sorted_df.show(3)

ordered_df = df.orderBy(F.desc('class'))
ordered_df.show(3)

df.schema

df.printSchema()

df.dtypes

df.show(3)

df = df.withColumn('ab_000', F.array(col('ab_000')))

total = F.sum(col('ab_000')[0])
total = df.select(F.sum(F.col('ab_000')[0])).collect()[0][0]


df = df.withColumn('sum_ab000', F.lit(total))

df.show(5)

df = df.withColumn('aa_000', col('aa_000').cast(types.IntegerType()))

# # only a single row value ( if a row value is an array then operations within array)

# df =df.withColumn('ab_000_aggregate', F.aggregate('ab_000', F.lit(100), lambda x,y : x+y))

df.show(5)

df.select(F.max(col('ab_000'))).collect()[0][0]

df = df.withColumn('agg_class', F.count('class').over(window.partitionBy('class').orderBy(F.desc('class'))))

df.show(5)
