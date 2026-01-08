def generateTable(n):
    table =" "
    for i in range(1,11):
        table += f"{n}*{i}={n*i}\n"
    with open(f"C:/ALL IN ONE/python_basic/CHAPTER9(FIE)/tables/tableOf{n}.txt","w") as f:
        f.write(table)

for i in range(2,21):
    generateTable(i)