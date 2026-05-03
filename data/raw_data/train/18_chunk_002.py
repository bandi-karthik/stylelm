from awsglue.context import GlueContext
from pyspark.context import SparkContext
import pyspark
from pyspark.sql import functions as F
from pyspark.sql.window import Window as window
from datetime import date

initiate = SparkContext.getOrCreate()
gluecontext = GlueContext(initiate)
spark = gluecontext.spark_session


df = spark.read.option('header','true').option('inferSchema','true').option('charset','utf-8').csv('s3://etl-s3-spot/incoming/Salaries.csv')
df = df.select([F.col(x).alias(x.lower()) for x in df.columns])

df.createOrReplaceTempView('salary')
code = """ 
WITH 
FULL_DATA AS
(SELECT A.*, ROW_NUMBER() OVER(PARTITION BY TEAMID ORDER BY YEARID) AS RNO FROM SALARY A
),
TEAM_AGG  AS
(
SELECT TEAMID, SUM(SALARY) TOTAL_SALARY FROM SALARY
GROUP BY TEAMID
ORDER BY TEAMID
),
AGG_SUM  AS
(SELECT A.TOTAL_SALARY, B.* FROM TEAM_AGG A, FULL_DATA B
WHERE A.TEAMID = B.TEAMID
),
NEXT_PLAYER_SALARY AS
(
select B.*, (int(B.SALARY) - int(B.NEXT_SALARY)) AS SALARY_DIFF FROM  
(SELECT A.*, LEAD(A.SALARY) OVER(PARTITION BY TEAMID ORDER BY PLAYERID,RNO) AS NEXT_SALARY,
LEAD(A.PLAYERID) OVER(PARTITION BY TEAMID ORDER BY PLAYERID,RNO) AS NEXT_PLAYER
FROM AGG_SUM A) B
)SELECT * FROM NEXT_PLAYER_SALARY;
"""

salary = spark.sql(code)

salary = salary.select([F.col(x).alias(x.lower()) for x in salary.columns]) 

# noincrement to next playerid
df_noinc = salary.filter(F.col('salary_diff')==0)
# increment
df_inc = salary.filter(F.col('salary_diff') < 0)
# decrement 
df_dec = salary.filter(F.col('salary_diff') > 0 )

df_merged = df_inc.alias('inc').join(df_dec.alias('dec'), on = (
    (F.col('inc.next_player')== F.col('dec.playerid')) &
    ( F.abs(F.col('inc.rno') - F.col('dec.rno')) % 2 == F.lit(0))
     
    ), how='inner').select(df_inc['*'])

current_run = date.today().isoformat()

df_merged = df_merged.withColumn('run_date', F.lit(current_run))

df_merged.write.format("parquet").mode("append").partitionBY('run_date').save('s3://etl-s3-spot/processed/')
