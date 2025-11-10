baris = 0
jumlah_bagus = 0
jumlah_mantap = 0
jumlah_filter = 0
with open('comments.txt', 'r', encoding='utf-8') as file_input, \
     open('comments_report.txt', 'w', encoding='utf-8') as file_output:

    for line in file_input:
        baris += 1
        if 'bagus' in line.lower():
            jumlah_bagus +=1
        if 'mantap' in line.lower():
            jumlah_mantap +=1
        if 'bagus' in line.lower() or 'mantap' in line.lower():
            jumlah_filter +=1

    file_output.write(
    f"Total comments: {baris}\n"
    f'Filtered comments : {jumlah_filter}\n'
    f"Count of \"bagus\": {jumlah_bagus}\n"
    f"Count of \"mantap\": {jumlah_mantap}\n"
)


print("Proses filter selesai. Hasilnya disimpan di 'comments_report.txt'")