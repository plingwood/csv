import csv

with open('samples\\username.csv', encoding='utf-8', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';', quotechar='|') 
    reader = enumerate(csv.reader(csvfile))
    for i, row in reader:
        if i != 0: 
            # print(i, row)
            try:
                full_name = row[0].split(';')
                name = full_name[2].strip() + ' ' + full_name[3].strip() + ' whose username is ' + full_name[0].strip()
            except IndexError:
                full_name = ""
                name = ""
            print(name)
    
    print('Done')