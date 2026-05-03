import sys, json
import boto3
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
import pyspark
import pyspark.sql.functions as f
from awsglue.utils import getResolvedOptions


## @params: [JOB_NAME]
args = getResolvedOptions(sys.argv, ['JOB_NAME','table'])

database = 'copilot_demo'
table = args['table']
input_path = f's3://de-copilot-s3/data/incoming/{table}.csv'

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)
bucket = 'de-copilot-s3'
key = f'contracts/{table}.json'


valid_records_output = f's3://de-copilot-s3/data/processed/{table}/'
invalid_records_output = f's3://de-copilot-s3/data/error/{table}_error/'

def dq_rules(bucket,table,key):
    # Read the incoming file 
        
    df = spark.read.option('header','true').option('inferschema','false').csv(input_path)
    
    # data type checks 
    
    dtypes_check = {}
    dtype_rules = []
    
    glue_client = boto3.client('glue')
    cur_tab = glue_client.get_table(DatabaseName=database,Name=table)
    for col in cur_tab['Table']['StorageDescriptor']['Columns']:
        dtypes_check[col['Name']] = col['Type']
    for col in cur_tab['Table'].get("PartitionKeys", []):
        dtypes_check[col['Name']] = col['Type']
    
    for col,target_type in dtypes_check.items():
        if not target_type:
            continue
    
        t = target_type.strip()
        t_lower = t.lower()
        base = t_lower.split('(')[0]
    
        if base in ['string','varchar','char']:
            continue
    
        if base == 'date':
            spark_exp = f"{col} IS NULL OR to_date({col}, 'yyyy-MM-dd') IS NOT NULL"
        else:
            
            spark_exp = f"{col} IS NULL OR CAST({col} AS {target_type}) IS NOT NULL"
    
        dtype_rules.append({
            "column": col,
            "rule_type": "dtype",
            "condition": target_type,
            "severity": "ERROR",
            "action": "FAIL_JOB",
            "description": f"value in {col} must be a valid {target_type}",
            "spark_exp": spark_exp
        })
