    # load and build the rules
        
    s3_client = boto3.client('s3')
    contracts = s3_client.get_object(Bucket = bucket, Key = key)
    contracts = contracts['Body'].read().decode('utf-8')
    contracts = json.loads(contracts)
    
    all_rules = contracts.get('data_quality',{}).get('rules',[])
    if len(all_rules) ==0:
        return f'There are No Data quality rules for the {table}, Please Check!'
    # add the dtype issues to the llm rule 
    all_rules.extend(dtype_rules)
    
    final_rules = []
    
    for cur_rule in all_rules:
        cur_col = cur_rule.get('column','')
        cur_rtype = cur_rule.get('rule_type','')
        cur_spark_exp = cur_rule.get('spark_exp')
        if cur_spark_exp:
            if cur_col.upper() =='__TABLE__' or (cur_rtype in ('pk','fk')) or (cur_spark_exp.lower() == 'true'):
                continue 
            final_rules.append(cur_rule)
    
        
    errors = []
    sev_checks = []
    
    for rule in final_rules:
        sev = rule['severity']
        spark_exp = rule['spark_exp']
        error_msg = rule['description'] 
        
        error_cond = f.when(f.expr(f'NOT ({spark_exp})'), f.lit(error_msg)).otherwise(f.lit(None))
        sev_cond = f.when(f.expr(f'NOT ({spark_exp})'), f.lit(sev)).otherwise(f.lit(None))
        errors.append(error_cond)
        sev_checks.append(sev_cond)
        
    # apply the rules
    
    df = df.withColumn('all_errors', f.array(*(errors))).withColumn('all_sevchecks',f.array(*(sev_checks)))\
         .withColumn('Reason', f.expr("filter(all_errors, x -> x is not null)"))\
         .withColumn('DQ_severity', f.expr("filter(all_sevchecks, x -> x is not null)"))\
         .drop('all_errors', 'all_sevchecks')
         
    df_valid = df.filter(f.size('Reason')==0).drop('Reason','DQ_severity')
    df_invalid = df.filter(f.size('Reason')>0)
    
    df_invalid = df_invalid.withColumn('Reprocess_IND', f.when(f.array_contains(f.col('DQ_severity'), 'ERROR'), f.lit('N')).otherwise(f.lit('Y')))
