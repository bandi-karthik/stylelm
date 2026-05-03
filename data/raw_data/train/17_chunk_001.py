import pyspark
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when
from pyspark.sql import functions as F 
import pyspark.sql.types as types

from pyspark.sql.window import Window as window

spark = SparkSession.builder.appName('ETL').master('local[*]').getOrCreate()

raw_data = spark.read.text('test.csv')

df_index = raw_data.rdd.zipWithIndex().filter(lambda x: x[1]>19).keys()

columns = df_index.first().value.split(',')

header = df_index.first().value
data = df_index.filter(lambda x:x.value != header)

rows = data.map(lambda x:x.value.split(','))
df = spark.createDataFrame(rows,columns)

df.show(5)

for i in df.columns:
    df = df.withColumn(i, when(col(i)=='na',None).otherwise(col(i)))

df = df.withColumn('class',when(col('class')=='neg',0).otherwise(1))

df.show(10)

df = df.dropna()

df.show(5)
