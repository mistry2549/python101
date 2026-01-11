import csv as c
worker=[
    ["Preecha",32,"preecha@gmail.com","0894257777","male"],
    ["Dara",28,"dara_dara@gmail.com","0866442277","female"],
    ["Busara",29,"b_sara@yahoo.com","0991112229","female"],
    ["Suradej",41,"dej_2020@gmail.com","0959595111","male"]
]

with open("worker.csv","w",newline="") as f:
    writer = c.writer(f)
    writer.writerows(worker)