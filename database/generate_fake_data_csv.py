# optional script to generate CSV fake data
import csv
names = [('Alice','Smith'),('Bob','Jones'),('Carol','Lee'),('Dan','Brown')]
with open('contacts_data.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['name','email','department','salary'])
    for i,(a,b) in enumerate(names, start=1):
        w.writerow([f"{a} {b}", f"{a.lower()}@example.com", 'Dept'+str(i), 40000 + i*10000])
