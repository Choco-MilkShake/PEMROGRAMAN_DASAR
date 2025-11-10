import csv

input_files = ['sales_A.csv', 'sales_B.csv']
all_sales = []

for filename in input_files:
    with open(filename, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            all_sales.append(row)

branch_data = {}

for sale in all_sales:
    branch = sale['branch']
    amount = int(sale['amount'])
    
    if branch not in branch_data:
        branch_data[branch] = {'total': 0, 'count': 0}
    
    branch_data[branch]['total'] += amount
    branch_data[branch]['count'] += 1

output_filename = 'summary.csv'
nama_list = ['branch', 'total_sales', 'avg_sales']

with open(output_filename, mode='w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=nama_list)
    writer.writeheader()
    
    for branch, data in branch_data.items():
        total = data['total']
        count = data['count']
        avg = total / count
        
        writer.writerow({
            'branch': branch,
            'total_sales': total,
            'avg_sales': int(avg)
        })

print(f"Proses selesai. Hasilnya disimpan di '{output_filename}'")