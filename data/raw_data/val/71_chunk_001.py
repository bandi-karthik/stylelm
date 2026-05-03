import os
import re
import boto3
import time
import json, copy, urllib3

# boto3 clients
http = urllib3.PoolManager()
region = 'us-east-1'
s3_client = boto3.client('s3')
glue_client = boto3.client('glue', region_name=region)
athena_client = boto3.client('athena',region_name=region)

# config
default_pii = ["name", "email", "phone_number", "salary","ssn","credit_card"]
s3_bucket = 'de-copilot-s3'
athena_output = f"s3://{s3_bucket}/athena-results/"




# metadeta stats of the tables in the glue
def glue_metadata(database, table, region):
    try:
        resp = glue_client.get_table(DatabaseName=database, Name=table)
        t = resp['Table']
        user_defined_pii = []
        schema = []
        for col in t["StorageDescriptor"]["Columns"]:
            is_pk = False
            if 'pk' in (col.get('Comment','')).lower() or 'primary_key' in (col.get('Comment', '')).lower():
                is_pk = True

            is_fk = False
            if 'fk' in (col.get('Comment', '')).lower() or 'foreign_key' in (col.get('Comment', '')).lower():
                is_fk = True    

            if 'pii_column' in (col.get('Comment', '')).lower():
                user_defined_pii.append(col["Name"])
                

            schema.append({
                "name": col["Name"],
                "type": col["Type"],
                "nullable": False if is_pk else True,
                "partition_key": False,
                "primary_key" : is_pk,
                "foregin_key" : is_fk, 
                "comments" : col.get("Comment", "")
            })
  
        for col in t.get("PartitionKeys", []):
            schema.append({
                "name": col["Name"],
                "type": col["Type"],
                "nullable": True,
                "partition_key": True,
                "primary_key" : False,
                "foreign_key" : False,
                "comments" : col.get("Comment", "")  
            })
 
        return ({
            "table_name": t["Name"],
            "database": t["DatabaseName"],
            "schema": schema
        },user_defined_pii)

    except Exception as e:
        print("error in glue_metadata:", str(e))
        return ({}, [])
