from awsglue.context import GlueContext
from pyspark.context import SparkContext
from pyspark.sql import functions as F
from datetime import date


def build_salary_query():
    return """
    WITH full_data AS (
        SELECT salary_table.*, ROW_NUMBER() OVER(PARTITION BY teamid ORDER BY yearid) AS rno
        FROM salary salary_table
    ),
    team_agg AS (
        SELECT teamid, SUM(salary) AS total_salary
        FROM salary
        GROUP BY teamid
    ),
    agg_sum AS (
        SELECT team_agg.total_salary, full_data.*
        FROM team_agg
        JOIN full_data ON team_agg.teamid = full_data.teamid
    ),
    next_player_salary AS (
        SELECT enriched.*, INT(enriched.salary) - INT(enriched.next_salary) AS salary_diff
        FROM (
            SELECT agg_sum.*,
                   LEAD(salary) OVER(PARTITION BY teamid ORDER BY playerid, rno) AS next_salary,
                   LEAD(playerid) OVER(PARTITION BY teamid ORDER BY playerid, rno) AS next_player
            FROM agg_sum
        ) enriched
    )
    SELECT * FROM next_player_salary
    """


spark_context = SparkContext.getOrCreate()
glue_context = GlueContext(spark_context)
spark = glue_context.spark_session

df = (spark.read
      .option('header', 'true')
      .option('inferSchema', 'true')
      .option('charset', 'utf-8')
      .csv('s3://etl-s3-spot/incoming/Salaries.csv'))
df = df.select([F.col(column_name).alias(column_name.lower()) for column_name in df.columns])
df.createOrReplaceTempView('salary')

salary = spark.sql(build_salary_query())
salary = salary.select([F.col(column_name).alias(column_name.lower()) for column_name in salary.columns])

increased_salary = salary.filter(F.col('salary_diff') < 0)
decreased_salary = salary.filter(F.col('salary_diff') > 0)

matched_salary_changes = (increased_salary.alias('inc')
                          .join(decreased_salary.alias('dec'),
                                on=((F.col('inc.next_player') == F.col('dec.playerid')) &
                                    (F.abs(F.col('inc.rno') - F.col('dec.rno')) % 2 == F.lit(0))),
                                how='inner')
                          .select(increased_salary['*'])
                          .withColumn('run_date', F.lit(date.today().isoformat())))

matched_salary_changes.write.format('parquet').mode('append').partitionBy('run_date').save('s3://etl-s3-spot/processed/')
