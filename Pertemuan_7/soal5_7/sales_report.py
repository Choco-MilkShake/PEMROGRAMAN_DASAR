import csv

branch_totals = {}

with open('sales.csv', mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        branch = row['branch']
        amount = int(row['amount'])
        
        branch_totals[branch] = branch_totals.get(branch, 0) + amount

total_branches = len(branch_totals)

top_branch_name = max(branch_totals, key=branch_totals.get)
top_branch_sales = branch_totals[top_branch_name]

report_content = (
    "SALES REPORT SUMMARY\n"
    "====================\n"
    f"Total branches: {total_branches}\n"
    f"Top branch: {top_branch_name} ({top_branch_sales})\n"
)


with open('report.txt', 'w', encoding='utf-8') as f:
    f.write(report_content)

print("Laporan berhasil dibuat dan disimpan di 'report.txt'")
print("--------------------")
print(report_content)