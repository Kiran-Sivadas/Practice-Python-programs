import csv
students=[
    ['Name','Roll No','Python'],
    ['Alice','101',85],
    ['Bob','102',90],
    ['Charlie','103',78],
    ['Diana','104',92],
    ['Ethan','105',88]
    ]
filename='students.csv'
with open(filename,mode='w',newline='')as file:
    writer=csv.writer(file)
    writer.writerows(students)

with open(filename,mode='r') as file:
    reader=csv.DictReader(file)
    print("Contents of CSV File")
    for rows in reader:
        print(rows)

print()
with open(filename,mode='r',newline='') as file:
    reader=csv.reader(file)
    print("Contents of CSV File")
    for rows in reader:
        print(rows)
