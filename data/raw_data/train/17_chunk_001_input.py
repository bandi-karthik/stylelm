import pyspark
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when
from pyspark.sql import functions as F
import pyspark.sql.types as types
from pyspark.sql.window import Window


def create_spark_session():
    return SparkSession.builder.appName('ETL').master('local[*]').getOrCreate()


def read_csv_after_metadata_rows(spark, path, skipped_rows=20):
    raw_data = spark.read.text(path)
    data_without_metadata = raw_data.rdd.zipWithIndex().filter(lambda row: row[1] > skipped_rows - 1).keys()
    header = data_without_metadata.first().value
    columns = header.split(',')
    body = data_without_metadata.filter(lambda row: row.value != header)
    rows = body.map(lambda row: row.value.split(','))
    return spark.createDataFrame(rows, columns)


def replace_na_strings(dataframe):
    for column_name in dataframe.columns:
        dataframe = dataframe.withColumn(column_name, when(col(column_name) == 'na', None).otherwise(col(column_name)))
    return dataframe


spark = create_spark_session()
df = read_csv_after_metadata_rows(spark, 'test.csv')
df.show(5)
df = replace_na_strings(df)
df = df.withColumn('class', when(col('class') == 'neg', 0).otherwise(1))
df.show(10)
df = df.dropna()
df.show(5)
