import csv
cars=[
    {"Brand":"Toyota","Model":"Corolla","Year":2018},
    {"Brand":"Honda","Model":"Civic","Year":2020},
    {"Brand":"Suzuki","Model":"Swift","Year":2017},
    {"Brand":"KIA","Model":"Sonet","Year":2022},
    {"Brand":"Ford","Model":"Eco-Sport","Year":2020}
    ]
fieldnames=["Brand","Model","Year"]
filename="cars.csv"
with open(filename,'w',newline='')as file:
    writer=csv.DictWriter(file,fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cars)

with open(filename,'r',newline='')as file:
    reader=csv.DictReader(file)
    print("Contents of CSV File")
    for rows in reader:
        print(rows)
