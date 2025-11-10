baris = 0
jumlah_ai = 0
jumlah_robot = 0
with open('tech_news.txt', 'r', encoding='utf-8') as file_input, \
     open('report.txt', 'w', encoding='utf-8') as file_output:

    for line in file_input:
        baris += 1
        if 'AI' in line.upper():
            jumlah_ai +=1
        if 'robot' in line.lower():
            jumlah_robot +=1

    file_output.write(
    f"Total lines: {baris}\n"
    f"Count of \"AI\": {jumlah_ai}\n"
    f"Count of \"robot\": {jumlah_robot}\n"
)


print("Proses filter selesai. Hasilnya disimpan di 'report.txt'")