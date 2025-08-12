import csv

input_file_path = 'student_grades.csv'
output_file_path = 'student_average_grades.csv'
student_grades = []  

def calculate_average(scores):
    return round(sum(scores) / len(scores),2)

with open(input_file_path, mode='r') as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        names = row['Name']
        maths = int(row['Maths'])
        science = int(row['Science'])
        english = int(row['English'])
        marks=[maths,science,english]
        
        average = calculate_average(marks)
        
        student_grades.append({'Name': names, 'Average': average})

with open(output_file_path, mode='w', newline='') as outfile:
    fieldnames = ['Name', 'Average']
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(student_grades)

print("Roll No: 23BCP242 \nName:Yug Jagdishchandra Patel")
print("student_average_grades.csv has been created successfully using csv concepts.")
