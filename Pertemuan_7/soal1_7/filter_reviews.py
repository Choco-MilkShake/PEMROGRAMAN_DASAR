with open('resto_reviews.txt', 'r', encoding='utf-8') as file_input, \
     open('filtered_reviews.txt', 'w', encoding='utf-8') as file_output:

    for line in file_input:
        if 'enak' in line.lower() or 'murah' in line.lower():
            file_output.write(line)

print("Proses filter selesai. Hasilnya disimpan di 'filtered_reviews.txt'")