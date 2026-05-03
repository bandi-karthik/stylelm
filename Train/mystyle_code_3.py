import csv
import json
import os
from datetime import datetime
from pathlib import Path


def read_csv_files(folder_name):
    folder = Path(folder_name)
    all_files = list(folder.glob('*.csv'))
    all_files.sort()

    total_records = 0
    rejected_rows = []

    for f in all_files:
        with open(f,'r') as file:
            csv_reader = csv.DictReader(file)
            for i,row in enumerate(csv_reader,start=2):
                record = {}
                record['transaction_id'] = str(row['transaction_id']).strip()
                record['account_id'] = str(row['account_id']).strip()
                record['category'] = str(row['category']).strip().lower() if row['category'] else 'uncategorized'
                record['type'] = str(row['type']).strip().lower()
                record['amount'] = float(row['amount']) if row['amount'] else 0.0
                record['date'] = str(row['date']).strip()

                # checking if the record is valid 
                if not record['transaction_id'] or not record['account_id']:
                    rejected_rows.append({
                        "file":str(f),
                        "row_number":i,
                        "row":record
                    })
                    continue
                
                if record['type'] not in ['credit','debit']:
                    rejected_rows.append({
                        "file":str(f),
                        "row_number":i,
                        "row":record
                    })
                    continue

                try:
                    record['amount'] = float(record['amount'])
                except:
                    rejected_rows.append({
                        "file":str(f),
                        "row_number":i,
                        "row":record
                    })
                    continue

                try:
                    record['date'] = datetime.strptime(record['date'], '%Y-%m-%d')
                except:
                    try:
                        record['date'] = datetime.strptime(record['date'],'%m/%d/%Y')
                    except:
                        try:
                            record['date'] = datetime.strptime(record['date'],'%Y-%m-%d %H:%M:%S')
                        except:
                            try:
                                record['date'] = datetime.fromisoformat(record['date'])
                            except:
                                rejected_rows.append({
                                    "file":str(f),
                                    "row_number":i,
                                    "row":record
                                })
                                continue

                if record['date'] is None:
                    rejected_rows.append({
                        "file":str(f),
                        "row_number":i,
                        "row":record
                    })
                    continue

                total_records = total_records + 1
                records.append(record)
    
    return records,rejected_rows,total_records

records = []
rejected_rows = []
total_records = 0

records,rejected_rows,total_records = read_csv_files('transactions')

# getting the account balances 

account_balance = {}
for i in records:
    if i['account_id'] not in account_balance:
        account_balance[i['account_id']] = 0.0
    
    if i['type'] == 'credit':
        account_balance[i['account_id']] = account_balance[i['account_id']] + i['amount']
    else:
        account_balance[i['account_id']] = account_balance[i['account_id']] - i['amount']

print(account_balance)

# getting the category wise credit , debit and count

category_credit_debit = {}
for i in records:
    if i['category'] not in category_credit_debit:
        category_credit_debit[i['category']] = {'credit':0.0,'debit':0.0,'count':0}
    
    category_credit_debit[i['category']]['count'] = category_credit_debit[i['category']]['count'] + 1

    if i['type'] == 'credit':
        category_credit_debit[i['category']]['credit'] = category_credit_debit[i['category']]['credit'] + i['amount']
    else:
        category_credit_debit[i['category']]['debit'] = category_credit_debit[i['category']]['debit'] + i['amount']

print(category_credit_debit)

# finding the large transactions

large_transactions = []
large_transaction_limit = 5000.0

for i in records:
    if i['amount']>=large_transaction_limit:
        large_transactions.append(i)

large_transactions.sort(key=lambda x:x['amount'],reverse=True)

print(large_transactions)

# getting the monthly summary

monthly_summary = {}
for i in records:
    month = str(i['date']).split('-')[0]+'-'+str(i['date']).split('-')[1]

    if month not in monthly_summary:
        monthly_summary[month] = {'credit':0.0,'debit':0.0,'net':0.0,'transactions':0}

    monthly_summary[month]['transactions'] = monthly_summary[month]['transactions'] + 1

    if i['type']=='credit':
        monthly_summary[month]['credit'] = monthly_summary[month]['credit'] + i['amount']
        monthly_summary[month]['net'] = monthly_summary[month]['net'] + i['amount']
    else:
        monthly_summary[month]['debit'] = monthly_summary[month]['debit'] + i['amount']
        monthly_summary[month]['net'] = monthly_summary[month]['net'] - i['amount']

print(monthly_summary)

final_report = {
    "generated_at":datetime.now().isoformat(),
    "total_transactions":total_records,
    "rejected_rows":len(rejected_rows),
    "account_count":len(account_balance),
    "large_transaction_limit":large_transaction_limit,
    "category_totals":category_credit_debit,
    "monthly_summary":monthly_summary
}

output_folder = 'finance_reports'

with open(output_folder+'/summary.json','w') as f:
    json.dump(final_report,f,indent=2)

large_transactions_formatted = []
for i in large_transactions:
    large_transactions_formatted.append({
        "transaction_id":i['transaction_id'],
        "account_id":i['account_id'],
        "category":i['category'],
        "type":i['type'],
        "amount":round(i['amount'],2),
        "date":i['date'].strftime('%Y-%m-%d')
    })

with open(output_folder+'/large_transactions.json','w') as f:
    json.dump(large_transactions_formatted,f,indent=2)

with open(output_folder+'/rejected_rows.json','w') as f:
    json.dump(rejected_rows,f,indent=2)

balance_rows = []
for i,j in account_balance.items():
    balance_rows.append({"account_id":i,"balance":round(j,2)})

balance_rows.sort(key=lambda x:x['account_id'])

with open(output_folder+'/balances.csv','w',newline='') as f:
    csv_writer = csv.DictWriter(f,fieldnames=['account_id','balance'])
    csv_writer.writeheader()
    for i in balance_rows:
        csv_writer.writerow(i)

print('Generated finance report')
print('Total transactions:',final_report['total_transactions'])
print('Rejected rows:',final_report['rejected_rows'])
print('Accounts:',final_report['account_count'])
print('Large transaction limit:',final_report['large_transaction_limit'])
