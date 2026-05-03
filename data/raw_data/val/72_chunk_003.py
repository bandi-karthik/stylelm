    # date convertion
    
    for col,d_type in dtypes_check.items():
        if d_type.strip().lower() == 'date':
            df_valid = df_valid.withColumn(col, f.to_date(col,'yyyy-MM-dd'))
    
    # typecast to the orgininal table sttructure 
    
    for col_name, target_type in dtypes_check.items():
        if col_name not in df_valid.columns:
            continue
        if not target_type:
            continue
        t = target_type.strip()
        t_lower = t.lower()
        base = t_lower.split('(')[0]

        cast_type = t  

        if base in ['varchar','char']:
            cast_type = 'string'

        if cast_type.lower() != 'string':
            df_valid = df_valid.withColumn(col_name, f.col(col_name).cast(cast_type))
                
    df_valid = df_valid.select(list(dtypes_check.keys()))
    
    #df_valid.write.format('parquet').option('path',valid_records_output).mode('overwrite').saveAsTable(f'{database}.{table}')
    df_valid.write.format('parquet').mode('append').option('path',valid_records_output).insertInto(f'{database}.{table}')
    df_invalid.write.format('parquet').option('path',invalid_records_output).mode('append').saveAsTable(f'{database}.{table}_error')
        
    job.commit()
    
dq_rules(bucket,table,key)
