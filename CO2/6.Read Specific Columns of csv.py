import csv
details=[
    ['Name', 'Age', 'City', 'Occupation'],
    ['Alice', '30', 'New York', 'Engineer'],
    ['Bob', '24', 'London', 'Designer'],
    ['Charlie', '35', 'Paris', 'Doctor']
    ]
filename='details.csv'
with open(filename,mode='w',newline='') as file:
    writer=csv.writer(file)
    writer.writerows(details)
n=[x for x in input("Enter The Columns You want to print : ").split()]
n1=[i.title() for i in n]
print(n1)
with open(filename,mode='r',newline='') as file:
    reader=csv.DictReader(file)
    header=reader.fieldnames
    for i in n1:
        if i not in header:
            print("Entered Column Does Not Exist")

    else:
        for row in reader:
            s=[row[col] for col in n1]
            print(s)
