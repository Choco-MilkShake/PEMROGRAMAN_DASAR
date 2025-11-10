import csv

#Membuat variabel
input_files = ['store_A.csv', 'store_B.csv']
all_store = []
branch_totals = {}
total_penjualan = 0
jumlah_customer = 0

#Buka File
for filename in input_files:
    with open(filename, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
#Misahin
        for row in reader:
            branchs = row['branch']
            amounts = int(row['amount'])
            total_penjualan += amounts
            jumlah_customer += 1
            branch_totals[branchs] = branch_totals.get(branchs, 0) + amounts

            all_store.append(row)

store_data_up = {}
total_branches = len(branch_totals)

top_branch_name = max(branch_totals, key=branch_totals.get)
top_branch_sales = branch_totals[top_branch_name]
rata2_penjualan = round(total_penjualan/jumlah_customer, 2)

for sale in all_store:
    branch = sale['branch']
    amount = int(sale['amount'])
    nama = sale['customer']

    if amount > 10000:
        store_data_up[nama] = {'branch': (branch), 'amount': (amount)}

output_filename = 'sales_over_10000.csv'
hasil = ['branch', 'customer', 'amount']

report_content = (
    "SALES PERFORMANCE REPORT\n"
    "====================\n"
    f"Total branches: {total_branches}\n"
    f'Total sales : {total_penjualan}\n'
    f'Average sales : {rata2_penjualan}\n'
    f"Top branch: {top_branch_name} ({top_branch_sales})\n"
)

with open(output_filename, mode='w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=hasil)
    writer.writeheader()

    for nama, data in store_data_up.items():
        branch = data['branch']
        amount = data['amount']
        print(nama)
    
        writer.writerow({
            'branch': branch,
            'customer': nama,
            'amount': amount
        })

with open('report.txt', 'w', encoding='utf-8') as f:
    f.write(report_content)

print("Laporan berhasil dibuat dan disimpan di 'report.txt'")
print("--------------------")
print(report_content)