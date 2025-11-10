import csv

course_grades = {}

with open('grades.csv', mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    
    for row in reader:
        course = row['course']
        score = int(row['score'])
        
        if course not in course_grades:
            course_grades[course] = {'max': score, 'min': score}
        else:
            if score > course_grades[course]['max']:
                course_grades[course]['max'] = score
            
            if score < course_grades[course]['min']:
                course_grades[course]['min'] = score

output_filename = 'summary.csv'
fieldnames = ['course', 'max', 'min']

with open(output_filename, mode='w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    
    for course, grades in course_grades.items():
        writer.writerow({
            'course': course,
            'max': grades['max'],
            'min': grades['min']
        })

print(f"Proses selesai. Hasilnya disimpan di '{output_filename}'")